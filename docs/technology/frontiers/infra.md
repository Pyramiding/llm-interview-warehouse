# LLM Infra 的 KV 分页与预取

[大厂面经 · LLM Infra](../../interviews/frontier-cases.md#infra) · [前沿实战目录](../frontiers-2026-12.md#labs) · [本方向的论文选读](../frontiers-2026-12.md#infra) · [网页版查练习](https://pyramiding.github.io/llm-interview-warehouse/?view=resources&q=%E5%89%8D%E6%B2%BF%E5%AE%9E%E6%88%98#library)

**共享 30 个 token，究竟能省多少显存？**

假设一个解码器有 32 层，每层 32 个查询头、8 个 KV 头，头维度 128，K 和 V 都用每元素 2 字节的精度。单卡，每层都缓存全部历史。三个请求共享同一段开头，后面的内容各不相同，长度分别为 3、13、19 个 token。

## 先算单个 token，再算实际占页

每个 token 的缓存量为 **2 × 32 × 8 × 128 × 2 = 131072 字节，即 128 KiB**。第一个 2 分别代表 K 和 V，最后一个 2 是每个元素占用的字节数。GQA 中有多个查询头会读同一个 KV 头，所以这里取 8。每页放 16 个 token，一页跨全部层合计 2 MiB。

实验只共享开头已经填满的页，尾部不足一页的相同内容由各请求独占。忽略页表、量化参数、临时张量和分配器预留。

```python
from math import ceil

page_size = 16
per_token = 2 * 32 * 8 * 128 * 2
tails = [3, 13, 19]
for prefix in (30, 32):
    pages = [ceil((prefix + n) / page_size) for n in tails]
    shared = prefix // page_size
    physical = sum(pages) - (len(tails) - 1) * shared
    mib = physical * page_size * per_token / 2**20
    print(prefix, pages, physical, "pages", mib, "MiB")
```

运行结果如下。

```text
30 [3, 3, 4] 8 pages 16.0 MiB
32 [3, 3, 4] 6 pages 12.0 MiB
```

| 共用前缀 | 每条请求占页 | 能共享的整页 | 物理页数 | KV 占用 |
| ---: | --- | ---: | ---: | ---: |
| 30 | 3、3、4 | 1 | 10 − 2 × 1 = 8 | 16 MiB |
| 32 | 3、3、4 | 2 | 10 − 2 × 2 = 6 | 12 MiB |

未共享时两组都是 20 MiB。共享后，同一页只保留一份，三个请求省掉两份。增加两个公共 token 正好填满第二页，又没让任何请求多占一页。如果第二个请求的私有长度从 13 增到 17，公共前缀为 32 时它会多用一页。真实服务还要看模型、位置、适配器、缓存隔离范围和逐 token 前缀是否一致，语义相似的请求不能按本例直接合并。

## 容量够了，为什么首个 token 还是慢

假设下一层需要的冷页读完要 3 ms，可独立执行的计算有 2 ms。串行要 5 ms，提前知道页号并能完全重叠时，两项合计最短 3 ms，仍有 1 ms 读取暴露在计算之后。这个估计忽略排队、选页和解包，实测前别把它写成加速比。

| 保持相同 | 改动 | 重点记录 |
| --- | --- | --- |
| 请求到达顺序和长度 | 冷缓存、预热、关闭共享 | 首 token 延迟、物理页峰值、实际命中 token 数 |
| 选中的块和精度 | 按需读取、提前读取 | 读放大、等待时间、无用预取量 |
| 总字节数 | 连续块与离散块，是否先打包 | 搬运时间、打包时间、算子执行时间 |

把首 token 延迟与逐 token 延迟分开画分位数。若预取让平均值变好却挤占短请求的带宽，先看短请求的 P95，再决定并发预取上限。第二篇论文的场景是视频生成，适合对照访问布局，不能用它推算本例文本解码器的速度。

## 面试追问

- [I20 · 每个请求读的 KV 块更少了，为什么 P95 逐 token 延迟反而变长？](../../topics/08-inference-and-serving.md#i20)
- [I21 · 相同数量的 KV 块，为什么先打包再做注意力有时更快？](../../topics/08-inference-and-serving.md#i21)

## 延伸阅读

- [MFlashKV](https://arxiv.org/abs/2612.09588) · 2026-12-06。让稀疏注意力提前给出所需 KV 块，在显存与固态存储之间留出搬运窗口，研究选块和读取的重叠。
- [MiniMax-H3 on Ascend NPUs](https://arxiv.org/abs/2612.09934) · 2026-12-06（12 月 12 日修订）。面向视频生成中的稀疏注意力，将选中的碎片化 KV 块分组并打包，改善昇腾 NPU 上的计算利用率。

以上日期为 arXiv 首次提交日，论文介绍依据公开摘要。代码只用 Python 3.10 及以上版本的标准库，数据为独立构造的教学示例，未复现论文实验。
