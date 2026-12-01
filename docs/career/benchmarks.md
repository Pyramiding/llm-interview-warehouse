# 技术选型与实测

[打开网页版](https://pyramiding.github.io/llm-interview-warehouse/career.html?module=benchmarks) · [返回首页](../../README.md)

[模拟面试与评分](mock-interviews.md) · [技术选型与实测](benchmarks.md) · [27 届校招与招聘趋势](campus-2027.md) · [项目作品集与面试复盘](portfolio.md) · [算法竞赛清单](competitions.md)

固定随机种子生成全部输入，在相同口径下对比检索和 CPU 批处理方案。计时结果对应表中记录的设备与实现。用附带命令可以重跑。

[运行脚本](../../tools/benchmarks/career.py)

<a id="lexical-retrieval"></a>

## BM25、字符向量与混合检索

完整货号、类目属性和拼写错误这三种查询，哪种检索策略更适合各自的误差类型？

- **环境** · macOS 27.2.1（arm64，Apple Silicon CPU），Python 3.12.11，测于 2026-12-01。 计时方法用 Python 标准库。
- **数据** · 固定种子生成 432 条虚构英文商品和 72 条查询，每种查询 24 条。按虚构货号或类别、颜色和尺寸确定相关文档。拼写扰动通过交换类别词中两个相邻异字字符生成。
- **方法** · 三种方法共用索引文本和相关性标签。BM25 使用英文词元，参数 k1=1.2、b=0.75。字符 3-gram TF-IDF 向量计算余弦相似度。RRF 融合两路各前 30 条结果，排名常数取 60。每组宏平均 Recall@5 与二元 nDCG@5。索引建好后先预热，每个查询每种方法跑 5 次并交错执行，每组每法计时 120 次，计到返回前 5 条。

| 查询类型 | 方法 | Recall@5 | nDCG@5 | P50（μs） | P95（μs） |
| --- | --- | --- | --- | --- | --- |
| 完整货号 | BM25 | 1.000 | 1.000 | 1.5 | 1.9 |
| 完整货号 | 字符 3-gram TF-IDF | 1.000 | 1.000 | 88.2 | 104.9 |
| 完整货号 | BM25 + TF-IDF（RRF） | 1.000 | 1.000 | 112.5 | 125.2 |
| 类别与属性 | BM25 | 0.917 | 0.897 | 47.7 | 54.9 |
| 类别与属性 | 字符 3-gram TF-IDF | 0.653 | 0.709 | 111.1 | 134.6 |
| 类别与属性 | BM25 + TF-IDF（RRF） | 0.764 | 0.786 | 182.5 | 208.1 |
| 类别拼写扰动 | BM25 | 0.139 | 0.100 | 42.8 | 48.8 |
| 类别拼写扰动 | 字符 3-gram TF-IDF | 0.861 | 0.879 | 105.1 | 135.0 |
| 类别拼写扰动 | BM25 + TF-IDF（RRF） | 0.694 | 0.709 | 177.2 | 213.3 |

完整货号中三种方法都是满召回，BM25 最省时。类别和属性都拼对时 BM25 的 Recall@5 为 0.917，字符向量为 0.653。类别词拼错时字符向量的 Recall@5 升到 0.861，BM25 为 0.139。这里的 RRF 取得了两者之间的折中，也承担了两路检索的耗时。

**适用范围** · 语料是小规模英文模板，拼写扰动只覆盖一种相邻字符交换。字符 TF-IDF 主要验证字面容错。延迟只反映 Python 进程内实现，包含查询向量化和排序，也会受本机负载影响。

~~~sh
python3 tools/benchmarks/career.py --only lexical
~~~

[Elastic BM25 相似度说明](https://www.elastic.co/docs/reference/elasticsearch/mapping-reference/similarity) · [scikit-learn 文本特征与 TF-IDF](https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction) · [Elastic RRF 说明](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion)

<a id="coarse-vector-neighbors"></a>

## 精确近邻与聚类分桶检索

丢弃多数候选能节省多少查询时间？遗漏近邻的风险集中在哪类查询？

- **环境** · macOS 27.2.1（arm64，Apple Silicon CPU），Python 3.12.11，测于 2026-12-01。 NumPy 2.5.2，设置 VECLIB_MAXIMUM_THREADS=1 和 OPENBLAS_NUM_THREADS=1。
- **数据** · 固定种子独立生成 24,000 条 64 维单位向量、4,096 条聚类训练向量和 120 条测试查询。前 60 条靠近一个生成中心，后 60 条混合两个生成中心。
- **方法** · 精确基线用全库内积得到前 10 个近邻。以 48 个聚类中心组织向量，通过自写的 NumPy 分桶比较查询探测 1、4、12 个桶。对入选候选用同一种内积重排，Recall@10 以精确近邻为标准。预热后每条查询每种配置交错运行 5 次，共 600 个计时样本。延迟包含选桶、候选读取和排序。

| 方法 | 总 Recall@10 | 单中心查询 | 混合中心查询 | 平均候选数 | P50（μs） | P95（μs） |
| --- | --- | --- | --- | --- | --- | --- |
| 全库精确点积 | 1.000 | 1.000 | 1.000 | 24000.0 | 180.4 | 239.7 |
| 聚类分桶 nprobe=1 | 0.855 | 0.965 | 0.745 | 601.4 | 18.6 | 29.8 |
| 聚类分桶 nprobe=4 | 0.982 | 1.000 | 0.963 | 2071.5 | 46.0 | 63.4 |
| 聚类分桶 nprobe=12 | 0.997 | 1.000 | 0.993 | 6057.2 | 107.8 | 137.4 |

探测 1 个桶时 P95 为 29.8 μs，混合中心查询召回只有 0.745。探测 4 个桶把总体召回提高到 0.982、混合中心召回提高到 0.963，P95 为 63.4 μs。在这组数据上，探测范围越宽，越接近全库搜索的召回，也需要更长的查询时间。

**适用范围** · 这是 IVF 风格的合成向量实验，自写实现的计时仅供对照。真实向量的分布、索引实现、候选读取成本和并发都可能改变折中。该指标衡量近邻一致性。

~~~sh
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 tools/benchmarks/career.py --only neighbors
~~~

[Faiss 倒排索引和 nprobe](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes) · [NumPy 矩阵乘法](https://numpy.org/doc/stable/reference/generated/numpy.matmul.html)

<a id="cpu-inference-batching"></a>

## CPU 前向的逐条计算与固定批处理

固定输入和权重时，怎样验证批处理节省的计算开销和引入的数值差异？

- **环境** · macOS 27.2.1（arm64，Apple Silicon CPU），Python 3.12.11，测于 2026-12-01。 NumPy 2.5.2，设置 VECLIB_MAXIMUM_THREADS=1 和 OPENBLAS_NUM_THREADS=1。
- **数据** · 固定种子生成 1,024 条 128 维 float32 输入和两层随机权重。模型结构为 128→256→32，中间使用 ReLU。
- **方法** · 同一个 NumPy 实现依次比较批大小 1、4、16 和 64。每次都处理同样的 1,024 条输入，预热后各跑 30 次并交错执行。吞吐用样本数除以整组耗时 P50，逐元素最大误差与分类变化以批大小 1 为基线。

| 批大小 | 整组 P50（ms） | 整组 P95（ms） | 样本/秒（按 P50） | 最大绝对误差 | 分类变化数 |
| --- | --- | --- | --- | --- | --- |
| 1 | 3.862 | 3.929 | 265129 | 0.00e+00 | 0 |
| 4 | 1.186 | 1.218 | 863588 | 1.67e-06 | 0 |
| 16 | 0.394 | 0.407 | 2598985 | 1.67e-06 | 0 |
| 64 | 0.217 | 0.225 | 4712564 | 1.67e-06 | 0 |

整组 P50 从逐条的 3.862 ms 降到批大小 64 的 0.217 ms。观测到的最大绝对误差为 1.67 × 10⁻⁶，1,024 条输入的最高分标签一致。

**适用范围** · 前向输入已在内存就绪，计时覆盖分批、矩阵运算和输出分配。在线到达、等待凑批、序列长度、模型加载和网络所占时间需要单独验证。

~~~sh
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 tools/benchmarks/career.py --only inference
~~~

[NumPy 矩阵乘法](https://numpy.org/doc/stable/reference/generated/numpy.matmul.html) · [NumPy 逐元素最大值](https://numpy.org/doc/stable/reference/generated/numpy.maximum.html)
