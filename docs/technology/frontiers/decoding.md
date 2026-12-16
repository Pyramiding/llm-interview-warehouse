# 测试时搜索与验证器选优

[前沿实战目录](../frontiers-2026-12.md#labs) · [本方向的论文选读](../frontiers-2026-12.md#decoding) · [网页版查练习](https://pyramiding.github.io/llm-interview-warehouse/?view=resources&q=%E5%89%8D%E6%B2%BF%E5%AE%9E%E6%88%98#library)

**一次采四个候选，答案是谁选对的？**

每道题采样四次，验证器也能独立答题。把三种做法放在同一批题上比一比。验证器做选择时只允许返回候选中的一个。平票时多数投票取最先出现的选项。

## 四个分数，四个不同的问题

```python
from collections import Counter

# 正解、四次采样、验证器选择、验证器独答
rows = [("A", "AAAB", "A", "A"), ("B", "AAAB", "B", "A"),
        ("C", "BBAA", "B", "C"), ("D", "DDDA", "A", "B"),
        ("A", "BBBA", "A", "A")]
scores = [0] * 4
for truth, pool, pick, solo in rows:
    assert pick in pool
    vote = Counter(pool).most_common(1)[0][0]
    checks = [truth in pool, vote == truth, pick == truth, solo == truth]
    scores = [s + int(ok) for s, ok in zip(scores, checks)]
print("覆盖、投票、选优、独答", scores)
print("选优相对独答净增", scores[2] - scores[3])
```

运行结果如下。

```text
覆盖、投票、选优、独答 [4, 2, 3, 3]
选优相对独答净增 0
```

- **有正确候选**。五题里有四题能靠选优做对。第 3 题答案 C 完全没出现，换排序器也救不回来。
- **多数票**。只有第 1、4 题答对。重复采到同一种错误会放大它的票数。
- **看候选后选择**。做对第 1、2、5 题，漏了第 4 题。相对投票多对一题。
- **验证器独答**。也做对三题，但做对的是第 1、3、5 题。看候选净增零题，仍有一次救回和一次回退。

## 面试里常漏的对照

要判断继续花算力值不值，按相同总时延或费用再比一次。第一组增加采样，第二组保留四个候选但升级验证器，第三组让验证器直接作答。把“候选含正确答案的比例”和“在含正确答案的题中最终选对的比例”分开报。这里后者为 3/4，分母与总正确率不同。

若扩散语言模型在去噪中途分支，先给每条候选记下共同祖先和分叉步。四条路径可能只包含两种答案。固定总前向计算量，对比早分支、晚分支和独立重启，再看覆盖率。把中间还会被改写的 token 当作最终答案，会高估提前停止的收益。

## 面试追问

- [T20 · Best-of-N 比投票多对一题，怎样知道验证器有没有借到候选的力？](../../topics/11-reasoning-and-test-time-compute.md#t20)
- [T21 · 候选越采越多，验证器的最高分越来越高，能据此提前停吗？](../../topics/11-reasoning-and-test-time-compute.md#t21)

## 延伸阅读

- [Selecting or Solving?](https://arxiv.org/abs/2611.00507) · 2026-10-31。在视频推理中，把看过候选再选择的验证器和直接独立解题的同一模型比较，分离两种能力。
- [Multi-Sequence Verifiers](https://arxiv.org/abs/2603.03417) · 2026-03-03（6 月 12 日修订）。让验证器在整组候选的上下文中估计每个答案的正确性，并用校准后的分数研究提前停止。

以上日期为 arXiv 首次提交日，论文介绍依据公开摘要。代码只用 Python 3.10 及以上版本的标准库，数据为独立构造的教学示例，未复现论文实验。
