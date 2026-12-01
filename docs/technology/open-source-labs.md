# 开源实战与复现

[打开网页版](https://pyramiding.github.io/llm-interview-warehouse/technology.html?module=labs) · [返回仓库首页](../../README.md)

[公司与团队技术地图](team-map.md) · [工业技术案例库](industrial-cases.md) · [JD 技能图谱](jd-skills.md) · [开源实战与复现](open-source-labs.md) · [复现记录](reproduction.md)

共 109 个实验。按公开仓库或官方教程跑最小实验，记录依赖、版本及可检查的输出。

## 按方向

[搜索与检索（14）](#direction-search) · [广告（2）](#direction-ads) · [推荐（9）](#direction-recsys) · [RAG 与知识库（4）](#direction-rag) · [智能体与客服（5）](#direction-agents) · [AI Infra（30）](#direction-infra) · [机器学习（3）](#direction-ml) · [风控（4）](#direction-risk) · [视觉与多模态（11）](#direction-vision) · [语音与音频（9）](#direction-speech) · [基础模型（10）](#direction-foundation) · [机器人与自动驾驶（4）](#direction-robotics) · [增长与营销（4）](#direction-growth)

<a id="direction-search"></a>

## 搜索与检索

<a id="commerce-lab-rocketqa"></a>

### RocketQA 小语料召回对照

[百度 · 百度 RocketQA 密集检索](team-map.md#commerce-baidu-rocketqa)

用公开预训练编码器，比较语义召回与 BM25 对同义替换和长尾问题的覆盖。

**环境** · 安装官方 README 支持的 Python 与 PaddlePaddle 2.x，在独立环境运行 RocketQA。CPU 模式用 use_cuda=False，首次运行需要下载模型。

1. 准备包含明确答案的 30 段英文文本、10 个问题及人工标注的相关段落，保存固定语料和标注。
2. 按官方 README 安装 RocketQA。使用公开的英文检索模型分别调用 encode_query 和 encode_para，计算内积并生成前五个候选。
3. 用同一语料运行 BM25。逐题记录两种方法前五条的排序与正文，将同义改写问题单独汇总。

**验收** · 两个方法都输出每个问题的前五条和 Recall@5。保留至少两题失败例和语言模型选择，以便复查。

**技术取舍** · 小语料精确打分适合检查基础正确性。大语料上线还要评估 ANN 索引、内存、更新频率和高并发时延。

[RocketQA 官方安装、模型与 API](https://github.com/PaddlePaddle/RocketQA) · [RocketQA 训练方法原论文](https://arxiv.org/abs/2010.08191)

<a id="commerce-lab-jdsearch"></a>

### JDsearch 个性化商品搜索对照

[京东 · JDsearch 个性化商品搜索数据集](team-map.md#commerce-jd-query)

对比一个文本召回基线和利用历史交互的简单重排，观察同词不同用户的候选变化。

**环境** · Python 虚拟环境与论文作者发布的数据。按 README 下载可用文件，完整训练以外可以选择固定小样本。

1. 按作者 README 检查商品、搜索查询和用户历史关联字段，并选取一个固定的查询样本。
2. 用商品文本建立 BM25 基线。对同一候选列表，用查询前已存在的用户行为构造重排分数，并保留拆分规则以复核泄漏。
3. 在同一测试查询上比较 Recall@10 与 NDCG@10，给出至少一个同样查询词因历史不同而返回不同排序的例子。

**验收** · 保留固定查询 ID、相关性标签口径、两种排序的结果和失败例。用户行为仅来自对应曝光之前。

**技术取舍** · 点击、购买等信号的可靠性和稀疏度不同。公开数据离线表现适合对照模型，不代表任何在线业务的转化变化。

[作者维护的数据和说明](https://github.com/rucliujn/JDsearch) · [SIGIR JDsearch 论文](https://arxiv.org/abs/2305.14810)

<a id="repro-wemm-retrieval"></a>

### 用 WeMM-Embedding-2B 跑图文相似度检索

[腾讯 · WeMM-Embedding 多模态检索](team-map.md#tencent-wemm)

使用微信视觉的公开图文例子，编码一张图像和两段字幕，再比较相似度。

**环境** · Python、支持 BF16 的 NVIDIA GPU 与 PyTorch CUDA 环境。模型依赖使用官方示例的 transformers==5.2.0 和 qwen-vl-utils==0.0.14。

1. 克隆 https://github.com/Tencent/WeMM-Embedding 。按 README 安装依赖：pip install torch transformers==5.2.0 "qwen-vl-utils==0.0.14" 。
2. 按 README Quick Start 加载 tencent/WeMM-Embedding-2B，用官方公开的图像和文本示例运行 encode。记下所用模型版本。
3. 对图片向量和文本向量执行 L2 归一化并做向量点积。用同样流程换一个公开图片和两段自编描述复测。

**验收** · 官方例的图片向量形状为 (1, 2048)。检查每个向量有限且范数接近 1，输出两条相似度分数及排序。用自建带标签的小样本记录 Recall@K。

**技术取舍** · 高分仅表示向量相似。评测结果依赖题材、图片尺寸与预处理版本，替换模型尺寸时要重新计时再比较。

[WeMM-Embedding 官方运行与依赖说明](https://github.com/Tencent/WeMM-Embedding) · [WeMM-Embedding-2B 权重](https://huggingface.co/tencent/WeMM-Embedding-2B)

<a id="lab-build-faiss-hnsw"></a>

### 对比 Flat 精确检索与 HNSW 的召回和延迟

[Meta · Faiss](team-map.md#source-labs-faiss)

用同一随机数据集建立近邻真值，改变搜索参数画出折中。

**环境** · Python、NumPy、faiss-cpu，CPU。固定种子生成 20,000 个 64 维 float32 向量及 300 个查询。

1. 用 IndexFlatL2 计算每个查询的前 10 个近邻。再构造 IndexHNSWFlat(64, 16)，保持向量与插入次序一致。
2. 改变 hnsw.efSearch 为 16、32、64、128，在相同线程设置下分批检索。
3. 比较 recall@10、平均时延、构建时间和索引文件大小。

**验收** · 每点可复查查询批大小和线程数，记录 HNSW 的 recall@10 与 Flat 精确检索基线。

**技术取舍** · 合成均匀数据不能代表真实 embedding 聚类。选定参数后用生产近似分布重新评测。

[Faiss 索引类型](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes) · [Faiss Getting Started](https://github.com/facebookresearch/faiss/wiki/Getting-started)

<a id="lab-build-faiss-id-map"></a>

### 给向量索引绑定业务 ID 并检查重载一致性

[Meta · Faiss](team-map.md#source-labs-faiss)

避免把向量内部行号误拿去查文档，复现一轮删除与恢复。

**环境** · Python、NumPy、faiss-cpu，CPU。本地临时目录运行。

1. 用 IndexIDMap2(IndexFlatIP(4)) 建索引，向量对应非连续 ID，例如 10、42、97，使用 add_with_ids。
2. 以某个已知向量查询，确认返回对应业务 ID。用 remove_ids 删除 42，确认查询不再返回它。
3. write_index 保存后再 read_index，比较重载前后 ntotal、ID 顺序和距离；单独保存并重载业务元数据映射。

**验收** · 索引重载前后的预期查询一致，已删除文档不会被检索到。

**技术取舍** · 模型索引应和业务映射用版本绑定。只读取本实验生成的索引文件，校验外部文件来源。

[Faiss 特殊操作](https://github.com/facebookresearch/faiss/wiki/Special-operations-on-indexes) · [Faiss 索引 I/O](https://github.com/facebookresearch/faiss/wiki/Index-IO,-cloning-and-hyper-parameter-tuning)

<a id="lab-build-fts-bm25-snippets"></a>

### 用 SQLite FTS5 生成 BM25 与原文引证基线

[SQLite 项目 · SQLite FTS5](team-map.md#source-labs-sqlite-fts)

本机建词法索引，返回文档 id、排序和命中句附近的证据片段。

**环境** · Python 3，自带 sqlite3 需包含 FTS5。用几条英文文档避免通用 tokenizer 的中文分词差异。

1. 打开 :memory: 数据库，用 CREATE VIRTUAL TABLE docs USING fts5(title, body) 建索引，并插入有重词、同义改写和明确无关的样例。
2. 参数绑定 MATCH 查询，按 bm25(docs, 2.0, 1.0) 从小到大排序，同时调用 snippet(docs, -1, "[", "]", "…", 12) 输出片段。
3. 交换字段权重比较变化，并对无结果的同义或词形变化增加单独对照。

**验收** · 命中条目保留证据文本与文档 id，报告未召回的同义词和改变字段权重后的名次。

**技术取舍** · 词法基线便于排查证据遗漏。业务中文检索需制定分词、同义词和专有名词规约。

[SQLite FTS5 文档](https://www.sqlite.org/fts5.html)

[查看运行记录](reproduction.md#lab-build-fts-bm25-snippets)

<a id="lab-applied-fts5-weighted-bm25"></a>

### SQLite FTS5 的标题权重怎样影响排序

[SQLite 项目 · SQLite FTS5](team-map.md#source-labs-sqlite-fts)

用同一组英文商品文档，对比默认 BM25 与标题加权对查询排序的影响。

**环境** · CPU。SQLite 3 启用了 FTS5，可直接用 sqlite3 命令行。

1. 执行 CREATE VIRTUAL TABLE docs USING fts5(title, body);。写入至少 8 条文本，其中一条标题含 usb charger，另一条只在正文出现相同词。
2. 执行 SELECT title, bm25(docs) AS score FROM docs WHERE docs MATCH 'usb charger' ORDER BY score, rowid;，记录前 3 个结果。
3. 只把排序函数改成 bm25(docs, 5.0, 1.0)，对至少 5 个查询比较变动，并把初始排名与改动后排名保存为 CSV。

**验收** · 每个查询的结果集合一致，能解释至少一条排序或打分变化。用手工相关性标注比较 Hit@3，并保留并列项处理规则。

**技术取舍** · 加大标题权重会偏向短而相关的标题。中文需要额外的切分方案，并用真实查询复测。

[SQLite FTS5 的 bm25 与列权重](https://sqlite.org/fts5.html#the_bm25_function)

[查看运行记录](reproduction.md#lab-applied-fts5-weighted-bm25)

<a id="lab-applied-faiss-ivf-nprobe"></a>

### Faiss IVF Flat 检查分桶数与搜索预算

[Meta · Faiss](team-map.md#source-labs-faiss)

把向量按粗量化中心分桶，以精确 L2 为基准，比较分桶数和探测桶数对搜索的影响。

**环境** · CPU。NumPy 和 faiss-cpu，约 2 万条 32 维索引向量，无需外部数据。

1. 固定种子，生成 12,000 条训练向量、20,000 条索引向量和 200 条查询，三个集合互不重叠且使用相同生成分布，并转成 float32。
2. 先用 IndexFlatL2(32) 在索引向量上计算 top-10 真值。以 IndexFlatL2 为量化器，构建 IndexIVFFlat(quantizer, 32, nlist, faiss.METRIC_L2)，分别使用 nlist=32 和 128；用独立训练集调用 train 后再 add 索引集合。
3. 每个索引固定线程，改变 nprobe 为 1、8 和试验对应的 nlist。先预热，记录吞吐、平均每条查询的 top-10 交集比例与建索引耗时。

**验收** · nprobe 等于 nlist 时，IVF Flat 的 top-10 与精确搜索一致，距离并列项可互换。两组报告都能定位 nlist、nprobe、耗时和召回口径。

**技术取舍** · 索引分桶依赖训练向量的代表性。训练集分布变动时，应重新量化并做留出对照。

[Faiss 索引类型和 IVF 配置](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes) · [Faiss 训练并搜索 IVF 索引](https://github.com/facebookresearch/faiss/wiki/Getting-started)

<a id="lab-applied-faiss-metric"></a>

### 在 Faiss 检查归一化内积与余弦排序

[Meta · Faiss](team-map.md#source-labs-faiss)

用一组范数差异明显的向量，检验原始内积与余弦筛选对结果的影响。

**环境** · CPU。NumPy 和 faiss-cpu。

1. 准备 float32 向量 [3, 0]、[1, 1]、[0.9, 0.1] 和查询 [1, 1]，在 IndexFlatIP(2) 上记录原始内积 top-3。
2. 复制两组矩阵后，对查询和语料分别调用 faiss.normalize_L2；新建 IndexFlatIP(2) 重复检索。用 NumPy 手算两种顺序。
3. 把例子扩展到几条合成向量，过滤零向量，记录对模型输出进行何种归一化。

**验收** · Faiss 的排序与各自 NumPy 基准一致。归一化后 [1, 1] 对查询排名第一，原始内积中 [3, 0] 排在前面。

**技术取舍** · 归一化会去掉范数信号，业务是否保留它取决于训练目标和检索评价。

[Faiss 内积、L2 与余弦距离](https://github.com/facebookresearch/faiss/wiki/MetricType-and-distances)

[查看运行记录](reproduction.md#lab-applied-faiss-metric)

<a id="lab-applied-pyterrier-bm25-pl2"></a>

### 用 PyTerrier 在同一索引比较 BM25 与 PL2

[Terrier 项目 · PyTerrier](team-map.md#applied-project-pyterrier)

把词项多、词项少、无关词多的文档混在固定语料中，观察两个权重模型的排序差异。

**环境** · CPU。Python、Java 和 PyTerrier，采用自建文本、小规模 queries 和 qrels。

1. 按官方示例用 IterDictIndexer 为带 docno 和 text 的字典建索引。准备 6 个查询，每个至少标注一个相关文档。
2. 用同一 index 创建 pt.terrier.Retriever 的 BM25 和 PL2 两个配置，将查询分别传入。
3. 调用 pt.Experiment 比较 nDCG@5 与 MAP，另保存两个模型的每查询排名，在错例中对照文本长度。

**验收** · 两条流水线用完全相同的索引和 qrels，逐条报告至少两个有排序差异的查询，并能从结果表找到对应文档。

**技术取舍** · 小样本用来调试指标和配置；判断哪种排序更有效需要更广的标注与不同查询类型。

[PyTerrier 官方文档](https://pyterrier.readthedocs.io/) · [Terrier 信息检索库](https://github.com/terrier-org/pyterrier)

<a id="lab-applied-tfidf-char-typo"></a>

### 字符 n-gram 与词 TF-IDF 对拼写误差的敏感度

[scikit-learn 项目 · scikit-learn 稀疏文本特征](team-map.md#applied-project-sklearn-text)

构造商品型号与品牌拼写的原始查询与扰动查询对，比较检索指标和索引大小。

**环境** · CPU。Python 与 scikit-learn，使用自建英文商品标题。

1. 用约 50 条标题拟合两套 TfidfVectorizer。一套使用 analyzer=word 和 ngram_range=(1, 2)，一套使用 analyzer=char_wb 和 ngram_range=(2, 4)。
2. 先选 20 条有目标商品的查询，再只在查询中制造大小写、连字符或漏字符变化。用各自矩阵与查询计算 cosine_similarity。
3. 分别统计原查询和扰动查询的 Recall@5，并记录稀疏矩阵的特征数、非零数与检索耗时。

**验收** · 四组结果都有固定分母，至少对一个拼写变体解释两套分词表示如何影响 top-5。

**技术取舍** · 字符特征能覆盖部分拼写误差，也会把相似型号混在一起。可另设品牌与型号字段约束。

[scikit-learn 文本特征提取](https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction)

[查看运行记录](reproduction.md#lab-applied-tfidf-char-typo)

<a id="lab-applied-beir-nfcorpus-baseline"></a>

### 用 BEIR 检查密集检索在跨领域语料的表现

[BEIR 项目 · BEIR 检索评测](team-map.md#applied-project-beir)

用同一个开源编码器处理两类语料，追查领域词与问法对召回率的影响。

**环境** · CPU 可使用小型编码器与固定查询子集。需要下载数据和模型，先查看数据许可。

1. 通过 BEIR 示例的下载脚本取得 nfcorpus 和 scifact。用 GenericDataLoader 加载 test split，固定抽取的查询 ID。
2. 采用 README 中的 SentenceBERT 与 DenseRetrievalExactSearch 双塔示例，在两套语料用相同模型、批大小和相似度。
3. 调用 EvaluateRetrieval.evaluate 报告 nDCG@10、Recall@100。随机选相同数量漏召回查询，把问题、正例文本与实际命中结果并排读。

**验收** · 每套语料写下查询子集、模型 revision 和指标。漏召回表至少有两个可归类错例，例如术语匹配弱或相关证据跨句。

**技术取舍** · 两套数据的标注密度和任务目标不同；分数受样本难度和语料大小影响，适合定位具体失败场景。

[BEIR 数据集和密集检索示例](https://github.com/beir-cellar/beir)

<a id="lab-applied-ir-mrr-ndcg"></a>

### 用三组手工标注检查 MRR 与 nDCG 的差异

[ir-measures 项目 · ir-measures](team-map.md#applied-project-ir-measures)

构造首个命中位置相同、次要文档顺序不同的两个排序，核对指标含义。

**环境** · CPU。Python 与 ir-measures。用两份手写 TREC run 文件即可。

1. 为 3 个查询编写 qrels，为每个查询设 2 和 1 两级相关性，并写出两个排名 run。两者首个强相关位置相同，后面的弱相关文档换位。
2. 执行 ir_measures qrels.txt run-a.txt RR@10 nDCG@10 R@10，再对 run-b.txt 重复，需要逐查询明细时使用 python API 的 iter_calc。
3. 手工算一个查询的 RR 和折损累计增益，检查工具的小数结果。补一个全无相关结果的查询，用同样口径比较宏平均。

**验收** · RR@10 对首个相关命中一致，nDCG 能反映后续等级与顺序变化；纳入零命中查询后均值使用预先定义的查询集合。

**技术取舍** · 指标对 qrels 等级阈值和缺失标注敏感。切换阈值或标注集时应明确记录。

[ir-measures CLI 与 API](https://ir-measur.es/en/latest/)

[查看运行记录](reproduction.md#lab-applied-ir-mrr-ndcg)

<a id="lab-applied-ranx-paired-significance"></a>

### 用 ranx 比较检索改动的逐查询收益

[ranx 项目 · ranx 排序评测](team-map.md#applied-project-ranx)

先定位改动受益的查询，再检验汇总指标是否由少数查询驱动。

**环境** · CPU。Python 与 ranx。可自建 qrels 和两份各含 30 个查询的 run。

1. 用 Qrels 和 Run 分别装入相关性表与排名得分。对同一查询集合同时计算 ndcg@10 和 recall@10。
2. 把查询分成品牌、型号和自然语言三组。用 compare 的配对随机化检验对比两组 run，同时保存每条查询的差值。
3. 删除收益最大的一个查询后重跑固定流程，记录汇总变化，检查结论对极端查询的敏感度。

**验收** · 给出每组均值、差值最大的三条查询及随机化检验结果。两个 run 的查询集合和相关性标注完全相同。

**技术取舍** · 小样本的显著性受查询分布与重复试验影响。研究性切片适合发现问题，最终判断需要预先约定测试集。

[ranx 官方文档和用法](https://amenra.github.io/ranx/)

<a id="direction-ads"></a>

## 广告

<a id="lab-applied-paddlerec-din-history-mask"></a>

### 用 PaddleRec DIN 样例检查历史序列掩码

[阿里巴巴 · 阿里展示广告 DIN 兴趣建模](team-map.md#commerce-ali-din)

跑通 CTR 训练后构造有相同历史的不同候选，检查点击概率如何受历史次序和补齐影响。

**环境** · CPU。PaddleRec 兼容的 PaddlePaddle 2.x 与 Python 环境，使用 DIN 目录自带样例。

1. 进入 models/rank/din。按官方说明执行 python -u ../../../tools/trainer.py -m config.yaml，再执行 python -u ../../../tools/infer.py -m config.yaml。
2. 只复制推理样例，按用户历史商品、历史类目、候选商品、候选类目和标记的格式构造样本。保持真实历史相同，观察批内长度变化导致的补齐。
3. 记录同一真实序列与同一候选的推理分数，再换同类及异类候选并比较。抽查读入的 padding mask。

**验收** · 训练与推理能产生有限 loss 和 AUC，同一有效历史和同一候选在相同权重下输出相近。候选与补齐分别控制。

**技术取舍** · 小样例用来验证链路和输入掩码；业务 CTR 需要按用户与时间拆分的留出数据。

[PaddleRec DIN 快速开始](https://paddlerec.readthedocs.io/en/latest/models/rank/din.html)

<a id="lab-applied-paddlerec-esmm-probability"></a>

### 从 PaddleRec ESMM 检查点击与转化概率约束

[阿里巴巴 · ESMM 点击后转化率建模](team-map.md#commerce-ali-esmm)

跑通两头训练后，检查预测联合概率是否等于点击率乘以点击后转化率。

**环境** · CPU。用 PaddleRec ESMM 自带样例与对应 PaddlePaddle 环境。

1. 从官方 ESMM 快速开始配置读取点击与转化标签含义，按文档从模型目录运行 trainer 与 infer。
2. 在同一批曝光记录导出 pCTR、pCVR 和 pCTCVR，检查 pCTR 与 pCVR 均位于 0 到 1，pCTCVR 与两者乘积在浮点误差内一致。
3. 分别对全曝光的点击率、全曝光的联合转化和点击子集的转化计算日志损失，写明每项的分母。

**验收** · 重跑得到一致记录数量，逐行校验联合概率约束，区分全空间和点击子集两种评测口径。

**技术取舍** · 上线归因窗口或标签延迟会改变不同阶段的样本定义；需要将概率统计与标签成熟时间放在一起看。

[PaddleRec ESMM 模型文档](https://paddlerec.readthedocs.io/en/latest/models/multitask/esmm.html)

<a id="direction-recsys"></a>

## 推荐

<a id="repro-kuairec-offline"></a>

### 用 KuaiRec 比较热门基线与随机召回

[快手 · KuaiRec 高覆盖推荐数据](team-map.md#kuaishou-kuairec)

在高覆盖用户—短视频测试数据上离线比较两个简单推荐基线。

**环境** · Python 3.11、pandas、NumPy，普通 CPU 即可。先读取部分 CSV 确认列和体积，完整实验建议使用 8 GB 或以上内存。

1. 从项目 README 下载 KuaiRec 2.0，解压后确认 data/big_matrix.csv 与 data/small_matrix.csv。保留数据版本并记录采样种子。
2. 读取 user_id、video_id、watch_ratio，以 big_matrix 统计视频交互次数，生成热门排序。用固定随机种子生成随机对照。
3. 在 small_matrix 中按用户评测。剔除与训练集重复的用户—视频对，固定候选范围。以 watch_ratio >= 1 为自定义观看阈值，计算 Recall@10 和 NDCG@10，并报告有效用户数及样本覆盖率。
4. 再次运行时固定随机种子，换一个观看阈值做敏感性对照。

**验收** · 输出两条基线的同口径 Recall@10、NDCG@10 和有效用户数。每个指标在 [0, 1] 内，重复运行得到相同结果。

**技术取舍** · 观看比例可大于 1，自定义阈值衡量的是播放比例。高覆盖矩阵便于对照，结果受候选范围和筛选规则影响。

[KuaiRec 下载入口、字段字典与基线说明](https://github.com/chongminggao/KuaiRec) · [KuaiRec 原论文](https://arxiv.org/abs/2202.10842)

<a id="lab-applied-tfrs-dual-tower"></a>

### 用 MovieLens 训练双塔召回并检查冷启动

[Google · TensorFlow Recommenders](team-map.md#applied-project-tensorflow-recommenders)

训练用户 ID 和影片 ID 两塔，检查同一模型对已知用户与未见用户的召回表现。

**环境** · CPU 足以运行小批量。TensorFlow、TensorFlow Datasets 与匹配的 TensorFlow Recommenders，使用官方 MovieLens 教程的版本组合。

1. 运行官方检索 notebook，依次构建 user_model、movie_model、FactorizedTopK 与 BruteForce。
2. 先留出训练用户的部分交互作为已知用户组，再按 user_id 另留整组未见用户。整个分组仅基于用户和交互时间，词表仅使用训练数据。
3. 用同一影片候选池比较两组 Recall@10，并加入按训练期全局流行度排序的基线。

**验收** · 能用 BruteForce 输出固定用户的 10 个候选。两组分别写清用户数、交互数和流行度基线结果。

**技术取舍** · 纯 ID 双塔对新用户的区分能力有限；分组测试能为加入注册画像或上下文特征提供依据。

[TFRS 双塔检索教程](https://www.tensorflow.org/recommenders/examples/basic_retrieval)

<a id="lab-applied-tfrs-ranking-split"></a>

### 评分排序的随机切分和时间切分对照

[Google · TensorFlow Recommenders](team-map.md#applied-project-tensorflow-recommenders)

对同一评分模型比较随机切分与按时间向未来推断，检查离线分数的评测口径。

**环境** · CPU。TensorFlow Recommenders、官方 MovieLens 100K 排序 notebook。

1. 按官方教程用 user_id、movie_title 预测 user_rating，记录默认切分上的 RMSE。
2. 保留 timestamp 字段，把交互按时间排序并用早期 80% 作训练，后 20% 作测试。重建词表和模型，保持网络、批大小与训练轮次不变。
3. 把未来测试集按影片是否在训练数据出现分开报告，并计算全局训练均值预测的 RMSE。

**验收** · 输出随机划分与时间划分各自的日期范围、样本数与 RMSE。全局均值只由训练集计算。

**技术取舍** · 时间切分暴露真实的流行趋势变化，也可能含更多冷启动样本。两类样本分别报分便于定位。

[TFRS 评分排序教程](https://www.tensorflow.org/recommenders/examples/basic_ranking)

<a id="lab-applied-tfrs-multitask-balance"></a>

### 联合训练召回与评分，比较任务权重

[Google · TensorFlow Recommenders](team-map.md#applied-project-tensorflow-recommenders)

检查共享表示对两种目标的影响，观察把损失权重向某一头倾斜时的变化。

**环境** · CPU 或单卡。TensorFlow Recommenders 与官方 MovieLens 多任务 notebook。

1. 设置 retrieval_weight 和 rating_weight 为 1.0 与 0.0 运行一次，再用 0.0 与 1.0 运行评分基线。
2. 将两项权重都设为 1.0，从同一随机种子初始化并重跑，保留训练和测试分割。
3. 比较三个模型的 top-k 检索准确率、RMSE、训练损失曲线和各自的计算时长。

**验收** · 记录各权重组合的两项评测结果，说明哪个目标受益以及是否出现另一目标回退。

**技术取舍** · 损失量纲变化会改变实际权重。调权前应考虑损失归一化和每个任务的样本量。

[TFRS 多任务教程](https://www.tensorflow.org/recommenders/examples/multitask)

<a id="lab-applied-tfrs-listwise-vs-pointwise"></a>

### 从单条回归到列表排序损失

[Google · TensorFlow Recommenders](team-map.md#applied-project-tensorflow-recommenders)

对评分预测与列表损失两套训练方式，使用同一候选列表衡量顺序。

**环境** · CPU 或单卡。TensorFlow Ranking、TensorFlow Recommenders 和官方 listwise notebook。

1. 运行官方 Pointwise MSE 和 Listwise Softmax 两个模型，用相同的 MovieLens 用户与候选列表。
2. 输出每个候选列表的预测排序及真实评分。并排记录 RMSE 与 NDCG，挑出两个 NDCG 变化显著的列表。
3. 改变候选列表长度或固定随机种子重复采样，再验证结论是否稳定。

**验收** · 两个模型使用同一评估候选池，能解释一个列表中较低 RMSE 和较高 NDCG 为什么可能分别出现在不同模型。

**技术取舍** · NDCG 随列表候选分布变化。线上候选来自召回器时，应使用该召回器的候选复测。

[TFRS 排序损失对照](https://www.tensorflow.org/recommenders/examples/listwise_ranking)

<a id="lab-applied-recbole-bpr-vs-pop"></a>

### 用 RecBole 对比 BPR 与热门榜单

[中国人民大学 · RecBole 推荐算法库](team-map.md#applied-project-recbole)

将隐式反馈推荐放入全量候选评估，追踪个性化模型是否仅对热门物品提升。

**环境** · CPU。Python、PyTorch 与 RecBole，使用 ml-100k。

1. 按 RecBole quick start 准备 ml-100k，写 YAML 固定 seed、时间排序或 leave-one-out 策略、评估候选模式、topk 与 metrics。
2. 执行 python run_recbole.py --model=BPR --dataset=ml-100k --config_files=local.yaml。改为 --model=Pop 跑同一配置。
3. 从训练集统计物品热度，分别对长尾正样本与热门正样本评估召回；至少三种不同 seed 复查 BPR。

**验收** · 模型共享数据切分和过滤已交互物品规则。保存 Recall@10、NDCG@10 与长尾样本规模。

**技术取舍** · 全候选评估和采样负例评估的数值口径不同。练习报告中固定并注明候选模式。

[RecBole 官方 quick start](https://recbole.io/docs/get_started/quick_start.html) · [RecBole CLI](https://github.com/RUCAIBox/RecBole)

<a id="lab-applied-recbole-session-gru"></a>

### 用 GRU4Rec 检查近期行为对下一项推荐的影响

[中国人民大学 · RecBole 推荐算法库](team-map.md#applied-project-recbole)

改变最大历史长度，比较短历史用户和长历史用户在同一测试协议下的预测。

**环境** · CPU 可用小样本。Python、PyTorch、RecBole、ml-100k。

1. 按 quick start 使用 GRU4Rec，建立按时间顺序的逐用户隐式行为序列，再按留最后一项配置评估。
2. 保持训练条件一致，将 MAX_ITEM_LIST_LENGTH 分别设为 5 和 20。对不足 5 个交互的用户和长序列用户分开报分。
3. 将同一用户历史内的时间顺序反转作为诊断，在测试副本上重算 NDCG@10，查看输出差异。

**验收** · 记录两份配置、总体与两个人群的 Hit@10 和 NDCG@10。原序列和诊断副本的目标项一致。

**技术取舍** · 最大长度会影响显存和线上特征新鲜度；诊断中的逆序输入用于解释模型的序列敏感性。

[RecBole Quick Start](https://recbole.io/docs/get_started/quick_start.html) · [RecBole GRU4Rec 文档](https://recbole.io/docs/user_guide/model/sequential/gru4rec.html)

<a id="lab-applied-recommenders-sar-cold"></a>

### SAR 物品相似度在稀疏交互下的表现

[Recommenders 项目 · Recommenders](team-map.md#applied-project-recommenders)

在相同 MovieLens 切分上运行两个相似度配置，观察加入历史时间权重前的表现。

**环境** · CPU。按 Recommenders 官方环境文件建环境，使用 MovieLens 小切分。

1. 在仓库 examples/00_quick_start 查找 SAR 的 MovieLens notebook，运行其中的 SARSingleNode fit 和 recommend_k_items。
2. 保持测试集、用户行为筛选与 top-k 固定，分别用 cooccurrence 与 jaccard 计算物品相似关系。比较热度头部和尾部物品命中。
3. 抽查两个用户的相似物品和训练交互，检查是否推荐了训练中已看过的物品，并按设置过滤。

**验收** · 交付两个配置的 precision_at_k、ndcg_at_k 与覆盖率，加上至少一个可从共现记录解释的推荐样例。

**技术取舍** · 共现取值受物品曝光量影响；长尾切片帮助区分个性化收益与头部偏好。

[Recommenders 官方样例仓库](https://github.com/recommenders-team/recommenders)

<a id="lab-applied-paddlerec-deepfm-fields"></a>

### DeepFM 检查稀疏字段对广告 CTR 建模的贡献

[百度 · 百度飞桨 PaddleRec](team-map.md#commerce-baidu-paddlerec)

运行一个广告点击率模型，屏蔽一个高频稀疏字段后比较误差。

**环境** · CPU。使用 PaddleRec 官方 DeepFM 的兼容环境和随仓小样本，完整数据另行下载。

1. 按官方 DeepFM 快速开始运行动态图 trainer 和 infer，以模型目录自带 config.yaml 做基线。
2. 复制训练与测试样例，将某个稀疏字段统一到同一个合法默认 ID。保留标签、其余字段和数据切分。
3. 用相同配置重训并评价。记录 AUC、交叉熵和各字段的非空覆盖率，确定实验中仅一个字段受影响。

**验收** · 两次训练都能加载数据、产生有效预测；报告字段处理前后差值和样本大小。

**技术取舍** · 字段可能和其他特征共线；单字段消融有助于定位依赖，仍需核对线上缺失率与稳定性。

[PaddleRec DeepFM 示例](https://paddlerec.readthedocs.io/en/latest/models/rank/deepfm.html)

<a id="direction-rag"></a>

## RAG 与知识库

<a id="lab-build-qdrant-scope"></a>

### 在本地 Qdrant 给检索结果加业务范围过滤

[Qdrant · Qdrant](team-map.md#source-labs-qdrant)

模拟两个部门存储内容完全相同的文档，验证检索层的权限字段。

**环境** · Python、qdrant-client，使用 QdrantClient(":memory:") 和合成向量。

1. 创建四维余弦集合，插入两个部门各三条 PointStruct，payload 包含 owner 与 doc_id。
2. 用 query_points 的 query_filter，添加 models.FieldCondition(key="owner", match=models.MatchValue(value=...)) 作为强制条件。
3. 增补第三个无权访问的 owner 查询，检查响应为空。比较无遮蔽和显式过滤的检索输出。

**验收** · 授权请求仅返回匹配的 owner，无匹配范围的请求返回空列表。

**技术取舍** · 这是在检索层验证过滤语义。实用系统的 owner 必须由服务端可信会话推导。

[Qdrant Filtering](https://qdrant.tech/documentation/search/filtering/) · [Python Qdrant Client](https://github.com/qdrant/qdrant-client)

<a id="lab-build-qdrant-rrf"></a>

### 对照稀疏、稠密召回与 RRF 混合结果

[Qdrant · Qdrant](team-map.md#source-labs-qdrant)

使用构造向量让关键词索引与语义向量分别命中不同文档，检查排序融合。

**环境** · Python、qdrant-client，内存模式。使用手工定义的稀疏词项与简单稠密向量。

1. 创建 named dense 与 sparse 向量。为包含实体名的文档赋更高稀疏分，为同义改写赋更高余弦相似度。
2. 用两次 query_points 分别查看 dense 和 sparse 结果，再用两路 models.Prefetch 和 models.FusionQuery(fusion=models.Fusion.RRF) 做融合。
3. 变更每一路候选的 limit 并重新排序，比较双方 Top 3 和融合 Top 3。

**验收** · 返回三张名次表，指出限制单路候选时融合排序遗漏的文档。

**技术取舍** · RRF 使用名次，省去各路分数尺度对齐。候选池不完整仍会限制最终召回。

[Qdrant 混合查询](https://qdrant.tech/documentation/search/hybrid-queries/)

<a id="lab-build-rerank-stage"></a>

### 用 Sentence Transformers 搭一套召回再重排的管线

[Sentence Transformers 社区 · Sentence Transformers](team-map.md#source-labs-sentence-transformers)

检查双塔候选和 cross-encoder 排序的差异以及候选池漏召回。

**环境** · Python、PyTorch CPU 与 sentence-transformers，下载 all-MiniLM-L6-v2 和 cross-encoder/ms-marco-MiniLM-L6-v2。

1. 手工建立 40 条英文文本、8 条查询和人工标注。用 SentenceTransformer.encode_query / encode_document 获取向量，按余弦取 Top 10。
2. 对每个查询与候选文本组成的 pair 使用 CrossEncoder.predict 批量打分，按得分重排。
3. 同时记录首阶段 recall@10 和重排前后 MRR@5，专门人工检查未进入候选的正确文档。

**验收** · 展示至少一个重排让相关文档上升的样例，以及第一阶段漏召回时重排无从弥补的约束。

**技术取舍** · 两阶段可把较重模型用在小候选集上。候选总数、批量大小和语料语言都影响速度与效果。

[Sentence Transformers Retrieve & Re-Rank](https://sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html)

<a id="lab-build-graphrag-global"></a>

### 用 GraphRAG 比较局部事实与跨文档汇总

[Microsoft · GraphRAG](team-map.md#microsoft-graphrag)

给同一小语料建立一次索引，按问题类型比较 local 与 global 查询。

**环境** · Python、GraphRAG、配置兼容聊天和嵌入的模型端点；CPU 可跑索引编排，模型服务可能收费。使用自造的小文档。

1. graphrag init 初始化项目，将 5 个虚构公开样式的文档放入 input。按官方快速上手配置所需模型。
2. 运行 graphrag index，记录图实体、关系和社区摘要的数量及调用开销。
3. 用 CLI 分别尝试 --method local 与 --method global，测试精确事实、跨文件主题和语料外问题。

**验收** · 每个回答能映射到现有文本或报告无证据，按问题类型记录错误和 Token 时耗。

**技术取舍** · 图索引的构建和更新涉及模型调用。用提供相同文档的普通召回作为参照。

[GraphRAG 快速上手](https://microsoft.github.io/graphrag/get_started/) · [GraphRAG CLI](https://microsoft.github.io/graphrag/cli/)

<a id="direction-agents"></a>

## 智能体与客服

<a id="lab-build-mcp-tools"></a>

### 用 MCP stdio 校验本地计算工具的输入契约

[Agentic AI Foundation · Model Context Protocol](team-map.md#global-mcp)

在没有大模型和凭证的环境里，跑完初始化、工具列表和参数验证。

**环境** · Python、MCP Python SDK 1.x。仅使用本机 stdio，不发布外部服务。

1. 构造 FastMCP 本地服务，使用 @mcp.tool() 暴露 add(a: int, b: int) -> int，服务通过 stdio 启动。
2. 在客户端用 StdioServerParameters、stdio_client 与 ClientSession 建立会话，await session.initialize() 并 list_tools()。
3. 调用 add 传入 {"a":2,"b":3}。再分别传缺参和不合法值，记录结构化错误，避免向协议标准输出打印调试内容。

**验收** · 合法参数得到 5，工具的输入 schema 描述 a/b，缺失参数被拒绝或报告工具错误。

**技术取舍** · 协议校验覆盖接口合同。真实工具还需身份、作用域和高风险调用确认。

[MCP SDK 1.x](https://py.sdk.modelcontextprotocol.io/v1/) · [MCP 初次连接](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/)

<a id="lab-build-mcp-resources"></a>

### 用 MCP 资源模板读取可引用的本地文档

[Agentic AI Foundation · Model Context Protocol](team-map.md#global-mcp)

区分资源读取和工具调用，让客户端在读取响应里定位来源 URI。

**环境** · Python、MCP Python SDK 1.x。用内存字典提供两篇合成文档。

1. 用 FastMCP @mcp.resource("docs://article/{slug}") 暴露文档，字典只允许明确登记的 slug。
2. 运行 stdio 客户端，list_resource_templates 后 read_resource 读取现有 slug。再尝试缺失条目，记录异常行为。
3. 实现客户端把资源 URI 连同内容传入后续步骤，在测试里验证两个文档的内容和 URI 不串。

**验收** · 可以正确返回文档内容及其 URI。未知条目没有泄露本机文件或返回其他文档。

**技术取舍** · URI 是资源定位符。对文件系统的实际访问还要服务端授权和边界检查。

[MCP SDK 1.x](https://py.sdk.modelcontextprotocol.io/v1/) · [MCP Resources](https://modelcontextprotocol.io/specification/2025-06-18/server/resources)

<a id="lab-build-langgraph-approval"></a>

### 用 LangGraph 中断模拟审批后恢复

[LangChain · LangGraph](team-map.md#source-labs-langgraph)

让带状态的工作流在写操作前等待明确的人工决策，并验证拒绝路径。

**环境** · Python、langgraph，使用 InMemorySaver 与内存日志，不调用任何真实外部工具。

1. 实现 prepare、review、complete 三个节点。在 review 内调用 interrupt 暴露待确认内容，给 complete 增加 approval 检查。
2. 以指定 thread_id 调用图，先验证中断返回和日志没有写入，再用 Command(resume=True) 恢复。
3. 用另一个 thread_id 重新运行，Command(resume=False) 后验证没有执行 complete 的写入。

**验收** · 两条流程都可追查审批状态；确认路径新增一条日志，拒绝路径零写入。

**技术取舍** · 从 interrupt 恢复时节点会从头执行。审批前不能放不可重复执行的副作用。

[LangGraph Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)

<a id="lab-build-langgraph-reopen"></a>

### 检查 LangGraph 能否在进程重启后恢复两个会话

[LangChain · LangGraph](team-map.md#source-labs-langgraph)

把简化工作流的节点状态写入 SQLite，验证 checkpoint 的恢复与 thread 隔离。

**环境** · Python、langgraph、langgraph-checkpoint-sqlite，使用新建临时数据库。无外部模型。

1. 使用 SqliteSaver.from_conn_string("checkpoints.sqlite") 构造图，先在 thread A 和 B 各写不同状态；其中 A 遇到 interrupt 暂停。
2. 关闭当前 checkpoint 连接并重启 Python 进程。用相同 SQLite 文件、图和 thread_id 恢复 A。
3. 调用 get_state 或 get_state_history 检查两个 thread 的历史，开放一个新 thread 验证空状态。

**验收** · A 从暂停点恢复，B 原值保持，新 thread 没有读取其他 thread 的状态。

**技术取舍** · checkpoint 持久化和业务事务要分别判断。生产服务还需并发锁和跨版本状态迁移。

[LangGraph Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) · [LangGraph Checkpoints](https://reference.langchain.com/python/langgraph/checkpoints/)

<a id="lab-build-pydantic-test-agent"></a>

### 用 Pydantic AI 的模型替身测试工具选用

[Pydantic · Pydantic AI](team-map.md#source-labs-pydantic-ai)

不调用真实模型，验证工具参数、结构化输出和工具调用次数。

**环境** · Python、pydantic-ai、pytest。测试时关闭真实模型请求。

1. 编写一个价格查询 Agent，工具从内存字典取数据，输出使用 Pydantic 结构而非自由文本。
2. 按测试指南用 agent.override(model=TestModel(...)) 和 FunctionModel 构造固定返回，覆盖正常工具结果和缺参数触发验证错误。
3. 通过 capture_run_messages 查看调用过程，断言工具次数、参数和最终字段。

**验收** · 单测可离线执行，对已知工具结果、拒绝输入和结构化输出有明确断言。

**技术取舍** · 替身测试适合检查工作流合同。真实模型的工具选择稳定性要用独立评测集。

[Pydantic AI 单测](https://pydantic.dev/docs/ai/guides/testing/)

<a id="direction-infra"></a>

## AI Infra

<a id="commerce-lab-easyrec"></a>

### EasyRec 本地点击率样例

[阿里巴巴 · 阿里云 PAI EasyRec 推荐框架](team-map.md#commerce-ali-easyrec)

用官方本地教程的数据和模型配置完成一次从 CSV 到模型评估的闭环。

**环境** · 使用 Linux 容器隔离依赖。EasyRec 0.8.8 本地文档的演示组合为 Python 3.6.8 和 TensorFlow 1.12.0，分支、样例和配置按同一版本使用。

1. 从本地教程获取 Avazu CTR 示例的训练、测试 CSV 和配置，检查标签字段及各列顺序。
2. 把配置中的训练、测试和模型输出路径指向本地目录。按教程执行 python -m easy_rec.python.train_eval，并传入 --pipeline_config_path 指向该配置。
3. 记录固定测试集的 AUC、训练耗时和模型产物。固定划分和随机种子后，修改一项模型配置，再对照重跑一次。

**验收** · 评估日志包含测试集 AUC，输出目录有检查点，两次对照读取同一测试集。保留命令、依赖版本与运行日志。

**技术取舍** · 官方示例使用较早的 TensorFlow。较新环境可以采用其他受支持的实现，但比较时需保持同一数据和指标。

[EasyRec 本地教程](https://easyrec.readthedocs.io/en/latest/quick_start/local_tutorial.html) · [训练配置与入口](https://easyrec.readthedocs.io/en/latest/train.html)

<a id="commerce-lab-scql"></a>

### SCQL 多方 SQL 小样例

[蚂蚁集团 · 隐语 SCQL 多方协作查询](team-map.md#commerce-ant-scql)

用两方合成数据验证聚合查询的结果与允许披露的范围。

**环境** · Docker 与 Docker Compose。选择同一 SCQL 发行标签的容器和开源演示，先运行教程中的示例数据。

1. 从官方发布页选择带 opencore-demo 的版本，按同一标签的教程启动演示并确认参与方与服务正常。
2. 在两方分别准备包含连接键的合成数据。使用教程的权限配置方法允许必要的连接和汇总，按配置的聚合阈值准备足够样本。
3. 执行双方连接后的计数与金额分组汇总。用同一批合成数据在本地执行等价 SQL，将允许返回的聚合结果逐组对照。

**验收** · 允许返回的聚合与明文基准一致。保留权限配置、查询文本和执行日志，并用一个未授权输出验证拒绝行为。

**技术取舍** · 多方执行需要通信并依赖策略配置，运行开销与各方数据规模和连接命中率相关。实验使用合成数据便于逐项核对。

[SCQL 官方项目和指南入口](https://github.com/secretflow/scql) · [SCQL 官方版本和开源演示](https://github.com/secretflow/scql/releases)

<a id="lab-mindspore-mnist-cpu"></a>

### 用 MindSpore 在 CPU 训练 MNIST

[华为 · 昇思 MindSpore](team-map.md#huawei-mindspore)

走完数据读取、梯度计算、训练日志、模型保存和重载预测。

**环境** · Linux x86-64 CPU。采用 MindSpore 官方安装页为本机选择兼容的 Python 和 CPU 版本。首次需下载 MNIST。

1. 新建 Python 虚拟环境。按官方安装选择器安装 CPU 环境，再运行 pip install download。
2. 按官方 Quick Start 顺序运行数据下载和 MnistDataset、datapipe、网络、损失函数和优化器示例。
3. 运行示例训练及测试循环，记录训练损失、测试准确率和运行时间。
4. 运行 save_checkpoint 与 load_checkpoint 示例，确认生成 model.ckpt。用同一测试样本对比存盘前后的预测。

**验收** · 训练打印 loss 和 test accuracy，模型文件能加载，在同一输入上再次输出预测标签。

**技术取舍** · 这是框架基本流程实验。评估硬件或框架性能时需要固定网络、种子和批量大小，再区分首轮编译和稳定运行时间。

[MindSpore 训练、测试与重载官方教程](https://www.mindspore.cn/tutorials/en/stable/beginner/quick_start.html) · [MindSpore 安装选择器](https://www.mindspore.cn/install)

<a id="lab-vllm-serving-latency"></a>

### 用 vLLM 比较两档并发下的延迟与吞吐

[vLLM 社区 · vLLM](team-map.md#global-vllm)

固定模型和请求长度，用合成请求测首 Token 延迟、请求吞吐和输出 Token 吞吐。

**环境** · Linux，单张受所选 vLLM 版本支持的 CUDA GPU。固定 vLLM 与模型版本。下载 Qwen/Qwen2.5-0.5B-Instruct 权重。

1. 按官方 Quickstart 安装 vLLM，运行 vllm serve Qwen/Qwen2.5-0.5B-Instruct --host 127.0.0.1，确认本机服务启动。
2. 运行 vllm bench serve --model Qwen/Qwen2.5-0.5B-Instruct --dataset-name random --random-input-len 256 --random-output-len 128 --num-prompts 100 --max-concurrency 1 --ignore-eos --seed 42。
3. 将 --max-concurrency 改为 16，其余参数保持一致。先预热，再将两档各重复三次。

**验收** · 确认整批无失败请求。记录吞吐、首 Token 延迟 P50/P99 和输出 Token 吞吐，检查并发上升时尾延迟如何变化。

**技术取舍** · 合成请求适合控制长度和负载。换成实际流量前，补长短请求混合、突发到达以及相同前缀重用三类测试。

[vLLM Quickstart](https://docs.vllm.ai/en/latest/getting_started/quickstart/) · [vllm bench serve 参数](https://docs.vllm.ai/en/latest/cli/bench/serve/)

<a id="lab-build-gradient-accumulation"></a>

### CPU 验证梯度累积与等效大批量

[PyTorch Foundation · PyTorch](team-map.md#source-labs-pytorch)

比较整批更新和多个微批累积，检查 loss 取平均后梯度缩放是否正确。

**环境** · Python、PyTorch CPU。使用固定种子生成 64 条回归样本。

1. 创建只含 Linear 的回归模型，保存初始 state_dict，记录 64 样本一次反传得到的参数梯度。
2. 重新载入同一初始权重，依次对四个 16 样本微批计算均值损失，将每个 loss 除以 4 后 backward，最后一步再更新。
3. 另外构造 16、16、16、15 的微批，按微批样本数占总样本数缩放损失。

**验收** · 比较梯度和更新后的权重，验证 torch.allclose；记录未缩放时偏差。

**技术取舍** · Dropout、BatchNorm 或可变长度掩码会改变可比条件，先关闭随机层再讨论等效批量。

[PyTorch 优化流程](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html)

[查看运行记录](reproduction.md#lab-build-gradient-accumulation)

<a id="lab-build-gloo-allreduce"></a>

### 用两进程 Gloo 检查 all_reduce 和 all_gather

[PyTorch Foundation · PyTorch](team-map.md#source-labs-pytorch)

在 CPU 上验证进程 rank、规约结果和张量形状，建立分布式通信的最小直觉。

**环境** · Python、PyTorch CPU，支持 torchrun 的电脑。

1. 写脚本读 LOCAL_RANK，通过 torch.distributed.init_process_group("gloo") 建组。每个 rank 生成一个数值为 rank+1 的张量。
2. 运行 torchrun --standalone --nproc-per-node=2 demo.py，分别调用 all_reduce 和 all_gather，再调用 destroy_process_group。
3. 将第 1 个 rank 的一维张量改成错误长度，在调用集合通信前主动用固定形状的标志张量汇报错误。

**验收** · 两个 rank 的求和都得到 3，gather 恢复 [1, 2]；错误路径通过统一分支安全退出。

**技术取舍** · 集合通信要求参与顺序和形状协商一致。先验证 CPU 语义，GPU 带宽和 NCCL 启动成本需另测。

[PyTorch 分布式参考](https://docs.pytorch.org/docs/stable/distributed.html) · [torchrun 参数](https://docs.pytorch.org/docs/stable/elastic/run.html)

<a id="lab-build-ddp-uneven"></a>

### 重现 DistributedSampler 对无法整除样本的补齐与丢弃

[PyTorch Foundation · PyTorch](team-map.md#source-labs-pytorch)

观察数据规模无法被 world size 整除时的补齐、丢弃与逐轮 shuffle。

**环境** · Python、PyTorch CPU。使用 id 为 0–8 的假数据。

1. 先直接实例化两个 DistributedSampler，对每个设置 num_replicas=2、不同 rank 和相同 seed，记录各自迭代的样本 id。
2. 分别打开和关闭 sampler 的 drop_last。比较一轮的总数、去重数和重复项。
3. 调用 set_epoch(1)，确认新一轮顺序变化；把两个 rank 设成不同 epoch，观察错误的覆盖。

**验收** · 原始样本数为 9，补齐时发放 10 次、丢尾时发放 8 次，并解释 DataLoader 自己的 drop_last 还会影响批次。

**技术取舍** · 训练中的重复补齐可能可接受，评测统计需按唯一样本计分。

[DistributedSampler 文档](https://docs.pytorch.org/docs/stable/data.html#torch.utils.data.distributed.DistributedSampler)

[查看运行记录](reproduction.md#lab-build-ddp-uneven)

<a id="lab-build-cpu-threads"></a>

### 用 torch.utils.benchmark 找到小矩阵的线程开销

[PyTorch Foundation · PyTorch](team-map.md#source-labs-pytorch)

控制 CPU 线程数，对比矩阵乘法或前馈层的单请求耗时。

**环境** · Python、PyTorch CPU。记录 CPU 型号、PyTorch 版本和线程数。

1. 固定种子构造两组矩阵尺寸，在 torch.utils.benchmark.Timer 中把张量放进 globals。
2. 分别将 num_threads 设为 1、2、4，用 blocked_autorange 取得中位数和四分位距。
3. 重复三轮且交换测量顺序，记录峰值线程数和测量时长。

**验收** · 输出每个形状和线程配置的耗时对照，说明至少一组配置的测量噪声。

**技术取舍** · 多线程有同步与资源争用成本，分别给延迟敏感小批和吞吐导向大批选配置。

[PyTorch benchmark.Timer](https://docs.pytorch.org/docs/stable/benchmark_utils.html)

<a id="lab-build-onnx-dynamic-batch"></a>

### 导出支持动态批大小的 ONNX 模型

[Microsoft · ONNX Runtime](team-map.md#global-onnx-runtime)

比较同一个小网络的 PyTorch 与 ONNX Runtime 输出，验证模型导出的形状约束。

**环境** · Python、PyTorch、ONNX、ONNX Script、ONNX Runtime CPU。使用当前支持 dynamo 导出的 PyTorch。

1. 定义含 Linear、GELU 和残差的网络，准备 batch=2 样例。用 torch.onnx.export 的 dynamo=True 和 dynamic_shapes 指定输入张量第 0 轴为 torch.export.Dim("batch")。
2. 创建 CPUExecutionProvider 的 InferenceSession，对 batch=1、4、8 的输入分别推理。
3. 再导出一份固定轴模型，比较 batch=1 失败时的输入约束。

**验收** · 三档 batch 的输出形状符合预期，NumPy 与 PyTorch 数值在 FP32 容差内一致。

**技术取舍** · 动态维利于服务批处理，部署后端可能需要额外的 shape profile 和算子验证。

[PyTorch ONNX 导出](https://docs.pytorch.org/docs/stable/onnx_export.html) · [ONNX Runtime Python API](https://onnxruntime.ai/docs/api/python/api_summary.html)

<a id="lab-build-onnx-int8"></a>

### 对 ONNX 全连接模型做动态 INT8 量化

[Microsoft · ONNX Runtime](team-map.md#global-onnx-runtime)

在 CPU 上同时看权重体积、输出误差和推理耗时。

**环境** · Python、ONNX Runtime、NumPy、ONNX、PyTorch CPU。用本地生成的 4 层 Linear 模型。

1. 将网络导出为 FP32 ONNX，在同一固定问题规模下保存 100 组 NumPy 测试输入。
2. 调用 onnxruntime.quantization.quantize_dynamic，将 weight_type 设为 QuantType.QInt8，并加载量化模型。
3. 两种模型均先预热，再在相同线程配置下记录输出绝对误差、P50 延迟和文件大小。

**验收** · 量化图包含整数相关算子；输出数值可解释，误差与时延均按固定测试集留档。

**技术取舍** · 权重压缩效果与矩阵尺寸和后端有关，小模型常被量化与反量化所占的运行时成本限制。

[ONNX Runtime 量化文档](https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html)

<a id="lab-build-tensor-slice"></a>

### 不加载整张权重矩阵，读取 Safetensors 的指定切片

[Hugging Face · Safetensors](team-map.md#source-labs-safetensors)

验证切片接口和多权重文件中的键索引。

**环境** · Python、PyTorch CPU、safetensors，使用随机生成的权重。

1. 用 safetensors.torch.save_file 保存 embedding、projection 两个张量。
2. 通过 safe_open("model.safetensors", framework="pt", device="cpu") 查看 keys，用 get_slice("embedding")[:4, :8] 只取一段。
3. 用 get_tensor("embedding") 取全量后切同一区域，比较形状、数值与两次读取的进程峰值内存。

**验收** · 两个切片确定一致，记录局部读取和全量读取各自触及的数据规模。

**技术取舍** · 切片有助于分片加载。操作系统页面缓存让单次内存和磁盘读数不可直接横向比较。

[Safetensors 快速上手](https://huggingface.co/docs/safetensors/index)

<a id="lab-build-zero-memory"></a>

### 比较 ZeRO-3 模型状态的显存估算

[DeepSpeed 项目 · DeepSpeed](team-map.md#source-labs-deepspeed)

无需训练大模型，测算参数、梯度和优化器状态在不同放置策略下的开销。

**环境** · Python、PyTorch 与 DeepSpeed。使用小模型建立估计，实际训练另需匹配平台。

1. 按内存估算文档构造小 Torch 模型，找到最大层的参数量。调用 live 估算接口，输入两个模拟 GPU 的配置。
2. 用 cold 估算接口输入同一总参数量和最大层参数量，检查两种估算表是否对齐。
3. 把参数总量、GPU 数量和节点数独立改变一项，对比参数卸载及优化器卸载设定的估算变化。

**验收** · 保留 CPU 与单卡内存两列，并解释最大层参数量导致的显存下限。

**技术取舍** · 估算针对模型状态。激活、临时缓冲、通信显存以及序列长度需要单独预算。

[DeepSpeed 内存估算](https://deepspeed.readthedocs.io/en/latest/memory.html)

<a id="lab-build-gguf-quantize"></a>

### 在 CPU 比较同一模型的 Q4_K_M 和 Q8_0

[ggml.org · llama.cpp](team-map.md#source-labs-llama-cpp)

由同一份 FP16 GGUF 生成两份量化权重，验证大小、质量代理和生成速度。

**环境** · CMake/C++、llama.cpp 发布版或本地构建、可下载的小型 FP16 GGUF。记录 CPU 架构。

1. 按官方构建文档得到 llama-quantize 与 llama-cli，把同一份 F16 GGUF 分别量化为 Q4_K_M 和 Q8_0。类似 llama-quantize model-f16.gguf model-q4.gguf Q4_K_M。
2. 保持提示、上下文上限和生成长度一致，在 CPU 上用两种权重进行确定性生成并记录性能日志。
3. 对合法的几条固定算术问答做人工核对，报告模型文件大小与首 token 生成耗时。

**验收** · 两份模型均能加载，可比较权重体积和生成 token/s。保存固定提示与答案，有时两份文本输出会相同。

**技术取舍** · 小题集适合比较流程和版本差异，量化带来的质量变化需要更大、更贴近业务的评测。

[llama-quantize 指南](https://github.com/ggml-org/llama.cpp/tree/master/tools/quantize)

<a id="lab-build-llama-resource"></a>

### 分开测量 prompt 处理和续写生成的 CPU 吞吐

[ggml.org · llama.cpp](team-map.md#source-labs-llama-cpp)

用 llama-bench 区分两阶段的计算行为，并量化线程数的影响。

**环境** · llama.cpp、1 个小 GGUF 本地权重。无需独立 GPU。

1. 运行 llama-bench -m model.gguf -p 128,512 -n 32,128 -t 1,4 -ngl 0 -r 3，保持量化权重和机器一致。
2. 记录 prompt processing 和 token generation 两类结果。交换运行顺序再做一轮，关注热状态与后台负载。
3. 生成一张按输入长度或输出长度拆开的表，同时保留标准差。

**验收** · 分别给出处理输入和生成输出的 token/s；报告最长输入和最高线程配置是否受益。

**技术取舍** · Prompt 测试衡量批量计算，续写常受内存带宽影响。在线服务还需要加入排队与请求长度分布。

[llama-bench 参数](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

<a id="lab-build-llama-schema"></a>

### 让 llama.cpp 只生成满足 Schema 的 JSON

[ggml.org · llama.cpp](team-map.md#source-labs-llama-cpp)

把开源本地模型的自然语言结果接到有类型校验的固定字段。

**环境** · llama.cpp、Python，下载能生成 JSON 的小型 GGUF。

1. 从三个合成文本抽取 city、date、confidence，使用 llama-cli -m model.gguf --json-schema-file schema.json --single-turn -p "..." -n 128 生成输出。
2. 保存生成的 JSON 内容，去掉控制台日志与提示，再用 Python json 和 jsonschema 校验字段类型和值域。另跑一组不加约束的同样输入。
3. 加入一个原文缺失的字段，要求允许 null，比较格式通过率与事实正确率。

**验收** · 结构有效性、抽取正确性、缺失字段行为三项分别记录。

**技术取舍** · 语法约束保障格式。字段含义仍要由程序和人工用例校验。

[GBNF 与 JSON Schema 支持](https://github.com/ggml-org/llama.cpp/tree/master/grammars)

<a id="lab-build-ollama-keepalive"></a>

### 在本地测 Ollama 冷加载与模型驻留

[Ollama · Ollama](team-map.md#source-labs-ollama)

把服务启动模型的时间从提示处理和生成耗时里拆出来。

**环境** · Ollama 本机服务、curl 或 Python urllib、一个小模型如 qwen2.5:0.5b。

1. 运行 ollama pull qwen2.5:0.5b，关闭其它重模型。向 localhost:11434/api/generate 发送 {"model":"qwen2.5:0.5b","prompt":"...","stream":false,"keep_alive":0}。
2. 同一个请求把 keep_alive 改为 "5m"，连续运行三次，留存 load_duration、prompt_eval_duration、eval_duration、eval_count。
3. 再次请求 keep_alive:0 解除驻留，等待后验证冷加载时延。

**验收** · 输出冷启动和热启动的加载时间及生成 token/s，并注明总时长统计单位。

**技术取舍** · 驻留减少延迟，也会持续占内存。模型切换实验需分离最长上下文和权重体积。

[Ollama Generate API](https://docs.ollama.com/api/generate)

<a id="lab-build-ollama-embed"></a>

### 用 Ollama 本地嵌入验证批查询的语义相近性

[Ollama · Ollama](team-map.md#source-labs-ollama)

给本地 RAG 准备可重复的嵌入基线，检查一组同义句与无关句。

**环境** · 本机 Ollama、下载 embeddinggemma 或官方文档列出的本地嵌入模型，Python 标准库。

1. 通过 ollama pull embeddinggemma 安装模型，在 /api/embed 发送数组形式的 input。输入含查询、同义文案、共享一两个词的假相关条目和无关条目。
2. 检查返回维度与范数，用点积和余弦相似度分别排列。
3. 改小请求批量，分批运行后按输入位置合并，比较结果差异。

**验收** · 向量数量与输入一致，记录 Top K 顺序、相关性反例和每批耗时。

**技术取舍** · 短句的局部效果会随语言分布变化。跨语言、数字和专有名词应分组看。

[Ollama Embeddings](https://docs.ollama.com/capabilities/embeddings)

<a id="lab-build-radix-cache"></a>

### 验证 SGLang Radix 缓存对共享长前缀的作用

[SGLang 社区 · SGLang](team-map.md#source-labs-sglang)

用取消缓存的对照进程隔离共享提示对首包的影响。

**环境** · Linux、CUDA GPU、一份 SGLang 支持的 0.5B–1.5B 模型。固定引擎和模型版本。

1. 用 python -m sglang.launch_server --model-path Qwen/Qwen2.5-0.5B-Instruct --host 127.0.0.1 --port 30000 启动。生成两组长度匹配请求，一组共享长前缀，另一组从开头就不同。
2. 首个请求完成后逐个发送，记录第一个带正文的流式消息到达时间。
3. 重启服务加入 --disable-radix-cache，完整重复，报告四种条件的 P50 首包时间。

**验收** · 所有请求正确返回，在同一条件内区分预热与正式样本。用禁缓存组解释首包时延差别。

**技术取舍** · 缓存命中还受前缀分词位置、显存压力和调度策略影响。真实流量要留一组低命中率负载。

[SGLang 启动参数](https://docs.sglang.io/docs/advanced_features/server_arguments)

<a id="lab-build-sglang-choice"></a>

### 用 SGLang 跑一组受限枚举的客服路由

[SGLang 社区 · SGLang](team-map.md#source-labs-sglang)

检查简单分类在约束式输出中的流式完整性和不可见类别处理。

**环境** · Linux、受支持的 CUDA GPU、SGLang 与一份小型指令模型。

1. 从本机启动 SGLang，按结构化输出文档向 /generate 传入 sampling_params.regex，约束为 (billing
2. refund
3. unknown)，检查是否产生额外字符。
4. 准备相同输入的开放生成组，使用固定种子与温度，混入两条不应路由到业务类的样例。
5. 对客户端可见的最后生成结果做枚举校验，记录每组类别准确率、格式率和 unknown 命中。

**验收** · 每个受限结果属于三个可选项；人工确认格式有效和类别正确分别计分。

**技术取舍** · 约束解码能减少无效路由输出。未知意图还依赖提示、标签设计与下游拒绝策略。

[SGLang 结构化输出](https://docs.sglang.io/docs/advanced_features/structured_outputs)

<a id="lab-build-vllm-logprobs"></a>

### 读取 vLLM 提示概率与新 token 候选

[vLLM 社区 · vLLM](team-map.md#global-vllm)

用同一个 prompt 把 prompt_logprobs 和 continuation logprobs 分开记录。

**环境** · Linux、vLLM 支持的 GPU，下载 0.5B–1.5B 小模型与 tokenizer。

1. 用 vllm.LLM 加载小模型，构造 SamplingParams(temperature=0, max_tokens=4, logprobs=5, prompt_logprobs=5)，对两个相近的字符串分别推理。
2. 打印 prompt_token_ids、prompt_logprobs 和 outputs[0].logprobs，标记首个提示 token 没有前文概率的位置。
3. 用 tokenizer 解码每个候选，并记录续写处第一个新 token 的对数概率与候选名次。

**验收** · 提示和续写两类数组长度各自对应 token 长度，首 token 特殊情况有记录。

**技术取舍** · 不同 tokenizer、聊天模板和参数会改变概率定义。截取前 K 不代表完整分布。

[vLLM SamplingParams](https://docs.vllm.ai/en/latest/api/vllm/sampling_params/)

<a id="lab-build-vllm-shared-prefix"></a>

### 在 vLLM 离线引擎中验证自动前缀复用

[vLLM 社区 · vLLM](team-map.md#global-vllm)

检查重复系统提示的连续请求如何命中 KV 缓存，观察首段成本。

**环境** · Linux、vLLM 支持的 GPU。选 0.5B 级模型，系统提示长度控制在上下文限制内。

1. 先构造 LLM(..., enable_prefix_caching=True)。使用相同长文档和不同尾部问题逐条 generate，固定 SamplingParams(temperature=0, max_tokens=1)。
2. 生成长度相近、开头不同的一组对照提示。先预热再计时，避免首个加载时间混入测量。
3. 单独重启进程设 enable_prefix_caching=False，重复两个条件，记录输入长度、耗时与首 token。

**验收** · 四组数据都可回放，比较共享前缀的 P50 耗时，同时核对启用和禁用时输入及限制一致。

**技术取舍** · 缓存命中主要减轻预填充，与长续写总体吞吐不是同一量。回归时加入缓存淘汰场景。

[自动前缀缓存示例](https://docs.vllm.ai/en/latest/examples/features/automatic_prefix_caching/)

<a id="lab-build-vllm-lora-routing"></a>

### 在 vLLM 中按请求切换两份 LoRA 适配器

[vLLM 社区 · vLLM](team-map.md#global-vllm)

验证一个基座模型在两个不同适配器请求间互不串扰。

**环境** · Linux、vLLM 支持的 GPU、一个小基座与两个匹配同一基座的 PEFT 适配器。可用本库 LoRA 实验产出两份快照。

1. 把 base revision、匹配目标层、rank 写入环境记录，使用 LLM(..., enable_lora=True) 创建引擎。
2. 分别给 generate 传入 LoRARequest("a", 1, 路径A) 与 LoRARequest("b", 2, 路径B)，准备不带适配器的基座对照。
3. 对相同样例反复以 A、B、A 的顺序生成，使用固定解码，并记录每类结果与适配器 ID。

**验收** · 两次 A 的固定样例可重播，并能解释基座与两个适配器的输出差异。

**技术取舍** · 多适配器节约基座副本，适配器名、权重加载容量、版本和隔离需要纳入治理。

[vLLM LoRA Adapters](https://docs.vllm.ai/en/latest/features/lora/)

<a id="lab-build-otel-trace"></a>

### 用 OpenTelemetry 追踪一次本地 RAG 的关键路径

[CNCF · OpenTelemetry](team-map.md#source-labs-opentelemetry)

给检索、重排、生成三个阶段分别记 span，定位最长阶段。

**环境** · Python、opentelemetry-api、opentelemetry-sdk，使用内存数据和延迟模拟器。无需外部 collector。

1. 配置 TracerProvider、SimpleSpanProcessor 与 ConsoleSpanExporter。建 qa.request 父 span，下面按调用次序建 retrieve、rerank、generate 子 span。
2. 为每阶段记录输入条数、候选条数和结果状态，不把提示文本写入属性。
3. 故意触发一次空检索和一次生成异常，读取输出 JSON 检查 parent_id、异常记录和状态。

**验收** · 输出可按 trace_id 关联一条请求，三个阶段的持续时间和失败位置可见。

**技术取舍** · 观测属性要低基数且可脱敏。模拟耗时用于验证埋点，真实瓶颈需以当前服务负载判断。

[OpenTelemetry Python 手动埋点](https://opentelemetry.io/docs/languages/python/instrumentation/)

[查看运行记录](reproduction.md#lab-build-otel-trace)

<a id="lab-build-otel-metrics"></a>

### 用 OpenTelemetry 区分请求量、故障率与耗时分布

[CNCF · OpenTelemetry](team-map.md#source-labs-opentelemetry)

通过同一入口指标区分吞吐和尾延迟，并检查聚合维度。

**环境** · Python、opentelemetry-sdk，使用 InMemoryMetricReader 和模拟请求。

1. 通过 MeterProvider 创建请求 Counter 和延迟 Histogram，attributes 只放 endpoint 与 status。
2. 使用带固定统计值的 200 次请求模拟器，在两类 endpoint 注入确定的超时比例。
3. 读 InMemoryMetricReader.get_metrics_data()，核对 count、sum 和直方图区间，比较总量与失败率是否一致。

**验收** · 请求分组总和为 200，按状态统计的超时数符合注入设定，聚合标签没有每请求的唯一标识。

**技术取舍** · 不同直方图区间影响尾延迟精度。先明确计量单位和目标 SLO，再调聚合视图。

[OpenTelemetry Python Metrics](https://opentelemetry.io/docs/languages/python/instrumentation/#metrics)

[查看运行记录](reproduction.md#lab-build-otel-metrics)

<a id="lab-build-ray-map-batches"></a>

### 用 Ray Data 处理带稳定 ID 的离线预测批次

[Ray 项目 · Ray Data](team-map.md#source-labs-ray-data)

对同一合成数据分别用按行与按批计算，验证数据完整与批量开销。

**环境** · Python、ray[data]、NumPy，本机 CPU。

1. 使用 ray.data.range(10000) 生成唯一 id，为每条记录构造确定性假预测。
2. 分别用 map 写按行版本，用 map_batches(..., batch_format="numpy", batch_size=128) 写向量化版本，结果附原始 id。
3. materialize 触发两组计算，按 id 比较输出与计时，再尝试 batch_size=512。

**验收** · 总条数、唯一 id 数和预测值均一致，分别报告执行时间及小大批内存预估。

**技术取舍** · 结果对齐靠业务 ID。分布式分批之间不要依赖隐含行顺序。

[Ray Data map_batches](https://docs.ray.io/en/latest/data/api/doc/ray.data.Dataset.map_batches.html)

<a id="lab-build-ray-actor-reuse"></a>

### 检查 Ray Data worker 是否复用模型初始化

[Ray 项目 · Ray Data](team-map.md#source-labs-ray-data)

用伪模型替代权重下载，观察 batch 调用与每个 actor 的初始化次数。

**环境** · Python、ray[data]、NumPy，本机至少两核 CPU。

1. 实现可调用 Predictor 类，在 __init__ 创建一个随机实例 ID，__call__ 读 batch 并附上实例 ID 与预测。
2. 在 ray.data.range(4096) 上按当前版本 map_batches 的 actor 并发参数使用类方式运行，设置 batch_size=64，保证资源足够。
3. 统计每个实例处理的批次，再把伪模型初始化改成每批创建一次，记录开销与资源占用。

**验收** · 至少一个实例服务多个 batch，输出行保持输入 id。初始化次数随配置改变可说明原因。

**技术取舍** · 真实模型应在 worker 初始化时加载，仍需考虑 worker 重启、权重缓存和显存能容纳的副本数。

[Ray Data 离线批推理](https://docs.ray.io/en/latest/data/batch-inference.html) · [Ray Data map_batches](https://docs.ray.io/en/latest/data/api/doc/ray.data.Dataset.map_batches.html)

<a id="lab-build-ort-profile"></a>

### 用 ONNX Runtime profiling 找到 CPU 推理开销

[Microsoft · ONNX Runtime](team-map.md#global-onnx-runtime)

把算子、线程和模型加载时间从一次累计延迟里拆开。

**环境** · Python、ONNX Runtime CPU、一个已导出的本地 ONNX 小模型。

1. 准备输入，用 SessionOptions.enable_profiling=True 启动 InferenceSession，运行预热和若干正式批次。
2. 调用 end_profiling 得到 JSON。读取每个事件中的 name、cat、dur，用 Python 汇总 Node 类别中耗时最高的算子。
3. 调整 intra_op_num_threads 或 graph_optimization_level，只改一项后重新运行并比较算子数量。

**验收** · 保留原始 JSON 和算子耗时表，各轮输入相同，说明加载时间与重复推理统计分开。

**技术取舍** · profiling 会产生额外成本。用关闭 profiling 的独立压测确定真实 P50/P95。

[ONNX Runtime profiling](https://onnxruntime.ai/docs/performance/tune-performance/profiling-tools.html)

<a id="lab-build-checkpoint-resume"></a>

### 保存训练 checkpoint 后精确对齐续训

[PyTorch Foundation · PyTorch](team-map.md#source-labs-pytorch)

用全程运行和中途恢复两组验证权重、优化器、学习率和随机数状态。

**环境** · Python、PyTorch CPU。小 MLP 和固定预先生成的回归样本。

1. 固定种子，记录连续训练 12 步的 loss、权重和 scheduler 学习率。
2. 另一组在第 6 步保存模型、优化器、scheduler、CPU 随机数状态、全局步与样本指针；重建对象后恢复这些状态再跑 6 步。
3. 做一次漏保存优化器的对照，比较逐步轨迹，确认用的是这个实验自己生成的 checkpoint。

**验收** · 完整恢复的逐步损失、学习率和终点权重吻合；故意漏项时能从轨迹定位变化。

**技术取舍** · 分布式版本还需总步数、各 rank RNG 与数据流位置。保存后及时验证可恢复性。

[PyTorch 保存与加载](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html)

[查看运行记录](reproduction.md#lab-build-checkpoint-resume)

<a id="lab-build-parquet-pruning"></a>

### 用 DuckDB 观察语料 Parquet 的列投影与行组裁剪

[DuckDB Foundation · DuckDB](team-map.md#source-labs-duckdb)

比较按时间或来源排序与不排序的文件，检查训练采样前的 I/O 成本。

**环境** · Python、DuckDB，临时本地目录；使用合成语料。

1. 在 DuckDB 建立 200,000 行假语料，带 day、source 和 body。用 COPY 导出两份 Parquet，一份按 day 排序，一份固定随机次序，并设置相同行组大小。
2. 用 parquet_metadata 看行组的 day 最小与最大值。针对同一 day 过滤并只取 day、source 两列，查看 EXPLAIN ANALYZE。
3. 比较两份结果行数等价，同时记录扫描和查询耗时，检查裁剪候选行组的数目。

**验收** · 两个文件查询结果一致，可解释排序后某些行组通过 min/max 被跳过。

**技术取舍** · 排序会增加构建成本。训练如果依赖随机混合，还要在下游单独控制采样次序。

[DuckDB Parquet 支持](https://duckdb.org/docs/stable/data/parquet/overview) · [Parquet 元数据](https://duckdb.org/docs/stable/data/parquet/metadata)

[查看运行记录](reproduction.md#lab-build-parquet-pruning)

<a id="lab-build-gguf-perplexity"></a>

### 对照 GGUF 量化档位在固定自建语料上的困惑度

[ggml.org · llama.cpp](team-map.md#source-labs-llama-cpp)

从生成个例扩展到逐 token 统计，区分量化带来的质量代理和资源节省。

**环境** · llama.cpp 的 llama-perplexity、同一基座的两份 GGUF 权重、固定 UTF-8 语料。

1. 生成或收集一份可再分发的小语料，按相同顺序保存为文本。记录模型 tokenizer 与 llama.cpp 版本。
2. 分别用 llama-perplexity -m model.gguf -f corpus.txt -c 512 对两份权重运行，保持上下文长度与语料一致。
3. 在不同内容主题的等量分段上复测，报告逐段困惑度与文件大小。

**验收** · 两次输出记录了相同 token 统计口径，结果区分某一分段内的相对差异与全局平均。

**技术取舍** · 困惑度表示模型对该语料的预测困难程度。下游问答与结构化输出仍需单独验证。

[llama-perplexity 官方工具](https://github.com/ggml-org/llama.cpp/blob/master/tools/perplexity/README.md)

<a id="direction-ml"></a>

## 机器学习

<a id="lab-build-stream-shards"></a>

### 验证流式数据集的顺序、缓冲 shuffle 与重播

[Hugging Face · Datasets](team-map.md#source-labs-datasets)

比较带固定 seed 和不同缓冲区大小的数据流首批分布。

**环境** · Python、datasets。自建 3 份 JSONL，每份 40 行，含唯一 id 和来源字段。

1. 用 load_dataset("json", data_files=[...], split="train", streaming=True) 构造可迭代数据集。记录 take(10) 的 id。
2. 从原始流分别执行 shuffle(seed=7, buffer_size=8) 和 shuffle(seed=7, buffer_size=40)，记录各自前 30 条及来源分布。
3. 对同一配置重复读取，再用 set_epoch(1) 检查逐轮顺序。

**验收** · 同 seed 和同 epoch 的首批结果可重播。缓冲区扩大后的混合程度有记录。

**技术取舍** · 流式 shuffle 需要在取连续片段之前设置。评测抽样应防止文件顺序造成来源偏差。

[Datasets 流式加载](https://huggingface.co/docs/datasets/en/stream)

<a id="lab-build-mix-exhaustion"></a>

### 比较语料混合在来源耗尽时的采样策略

[Hugging Face · Datasets](team-map.md#source-labs-datasets)

用两个长度不等的数据集理解 interleave_datasets 的分布和重复样本。

**环境** · Python、datasets。构造 5 条 A 源样本与 30 条 B 源样本，无需下载。

1. 将两组数据包装为 Dataset.from_list，设定 probabilities=[0.4, 0.6] 和固定 seed。
2. 比较 first_exhausted 与 all_exhausted 的来源计数、唯一 id 数及重复项。
3. 换三个种子重复试验，同时统计实际词数占比，保留短样本与长样本的差异。

**验收** · 报告两种 stopping_strategy 的总条数、重复率和 token 份额，说明名义概率与实际份额差别。

**技术取舍** · 小语料重复可提高特定能力的曝光，也会加剧过拟合。实际配方要把文件切分与安全合规一起验证。

[interleave_datasets API](https://huggingface.co/docs/datasets/en/package_reference/main_classes#datasets.interleave_datasets)

<a id="lab-applied-shap-risk-drift"></a>

### 用 TreeExplainer 核对两批样本的风险特征变化

[SHAP 项目 · SHAP TreeExplainer](team-map.md#applied-project-shap)

比较两个时间窗口的树模型特征贡献，区分样本分布变化与模型参数变化。

**环境** · CPU。SHAP、scikit-learn 或 XGBoost，使用带日期的合成记录。

1. 先用前段训练一个树分类器，固定模型不再更新。构建 shap.TreeExplainer，按该模型文档固定 output 口径。
2. 用同一个解释器处理两个同量的留出时间窗口。输出每列平均绝对 SHAP、出现频率和缺失率，同时保存几行错例。
3. 对一个样本核对基线值加各特征贡献与配置对应的模型输出，记录浮点误差是否合理。

**验收** · 两个窗口的比较来自同模型同解释口径，并有可定位样本和特征频次。贡献汇总与样本预测可互相核对。

**技术取舍** · SHAP 值描述模型行为。高度相关的特征可能分摊贡献，解释不能直接当作因果关系。

[SHAP TreeExplainer 官方文档](https://shap.readthedocs.io/en/latest/generated/shap.TreeExplainer.html)

<a id="direction-risk"></a>

## 风控

<a id="lab-applied-smote-train-fold"></a>

### 风控样本的 SMOTE 放在训练折内

[imbalanced-learn 项目 · imbalanced-learn](team-map.md#applied-project-imbalanced-learn)

用罕见异常二分类数据，比较按折过采样和不采样的 PR 表现，并验证测试集无数据污染。

**环境** · CPU。scikit-learn、imbalanced-learn。用 make_classification 生成 1% 到 3% 正样本。

1. 固定随机种子分出训练和测试。在训练集交叉验证 LogisticRegression，并构建 imblearn.pipeline.Pipeline 将 SMOTE 和分类器串联。
2. 保持每折切分一致，只让 SMOTE 处理各训练折。对原始比例的测试集输出 PR-AUC 和选定阈值下的误报数。
3. 记录测试集的索引、大小和正样本数，在各次评估确认完全相同。对至少三种随机种子报告结果区间。

**验收** · 测试样本数与类别比例保持不变。按上面做法可以在训练折内复查合成数量，并报告测试 PR-AUC 与误报数。

**技术取舍** · SMOTE 适合连续特征，稀有类别和大量高维字段会改变邻域假设。试验应与加权损失基线并列分析。

[imbalanced-learn SMOTE 文档](https://imbalanced-learn.org/stable/references/generated/imblearn.over_sampling.SMOTE.html)

<a id="lab-applied-risk-calibration"></a>

### 用概率校准曲线核对风控分数的可靠性

[scikit-learn 项目 · scikit-learn 概率评估](team-map.md#applied-project-sklearn-eval)

分开训练、校准、测试，实测模型分数与实际异常率是否一致。

**环境** · CPU。scikit-learn，选择合成小概率事件数据和 RandomForestClassifier。

1. 使用分层三分，先用训练集拟合随机森林。保存原始测试概率，按同一分箱规则绘制 calibration_curve。
2. 按官方校准文档在独立校准集拟合 sigmoid 与 isotonic 校准器。对三种概率使用同一测试集比较 Brier、LogLoss、PR-AUC。
3. 输出每个概率区间的预测均值、实际发生率与样本数。额外比较 top-1% 人工复核队列的异常命中。

**验收** · 测试样本全程固定；各校准器的评估表带分箱计数。能指出至少一个原概率与测试事件率偏离明显的区间。

**技术取舍** · 正样本很少时，分箱与 isotonic 可能极不稳定。改变数据基准率时应单独复测。

[scikit-learn 概率校准指南](https://scikit-learn.org/stable/modules/calibration.html)

<a id="lab-applied-risk-precision-budget"></a>

### 按审核容量选风控阈值并做留出验证

[scikit-learn 项目 · scikit-learn 概率评估](team-map.md#applied-project-sklearn-eval)

把离线打分转化为可核对的审核队列，避免在测试集直接选阈值。

**环境** · CPU。scikit-learn；合成包含时间字段、风险概率与标签的事件记录。

1. 把合成事件按时间切成阈值选择集和留出集，用 precision_recall_curve 计算选择集的候选阈值和 PR 点。
2. 在选择集找到满足日均 100 笔容量且召回最高的阈值，固定后到留出集复算每日条数、命中数和漏报数。
3. 模拟一天事件量翻倍，分别运行固定阈值与每天按分数取 100 的容量策略，记录两种预算下的差异。

**验收** · 两组策略都保持测试标签只用于评价，结果包含绝对复核量、Precision、Recall 与超额天数。

**技术取舍** · 固定阈值和固定容量依赖不同的运营约束；做风险决策还需纳入漏报成本与审核时间。

[Precision-Recall 阈值 API](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_curve.html)

[查看运行记录](reproduction.md#lab-applied-risk-precision-budget)

<a id="lab-applied-catboost-categorical-time"></a>

### CatBoost 检查类别编码与时间泄漏

[Yandex · CatBoost](team-map.md#applied-project-catboost)

用含渠道和活动 ID 的合成数据测试模型遇到未见类别时的误差，核对编码口径。

**环境** · CPU。CatBoost 与 scikit-learn，使用 pandas 表格。

1. 构造按时间变化的活动与渠道 ID，后两周设置只在测试出现的新活动。按时间划分，冻结训练数据之后再读取测试。
2. 用 CatBoostClassifier 的 cat_features 原生处理类别，并以 OneHotEncoder(handle_unknown="ignore") 加逻辑回归作基线。词表只在训练拟合。
3. 分别对已见与未见活动计算 LogLoss 和 PR-AUC，另报每组正样本数和缺失类别。

**验收** · 重跑能得到两份可比较预测，未见活动状态由训练词表明确决定。所有编码依赖均在训练阶段生成。

**技术取舍** · 两模型差别也包含树深度与交互建模；要专门判断编码影响，可补相同模型骨架的控制实验。

[CatBoost Python Quick Start](https://catboost.ai/docs/en/concepts/python-quickstart)

<a id="direction-vision"></a>

## 视觉与多模态

<a id="commerce-lab-paddleocr"></a>

### PaddleOCR 文档预处理对照

[百度 · 百度飞桨 PaddleOCR](team-map.md#commerce-baidu-ocr)

用同一批普通、旋转和不平整的中文页验证预处理模块及端到端精度。

**环境** · PaddleOCR 3.x 与该版本文档指定的 PaddlePaddle。CPU 可以用于小样本，两组实验使用同一运行设备及模型。

1. 准备 12 张自己生成的页面截图，混入横竖版、旋转和轻微透视变形，转录参考文本。
2. 按官方快速开始运行 OCR 流水线，保存识别文本、检测框、模型配置与耗时。
3. 在相同图片上只变更文档方向分类或矫正开关中的一项，逐页比较字符错误率、空结果和端到端耗时。

**验收** · 普通页和变形页均有可对照结果，保存最差的三张图片和配置。分别报告每类页面的字符错误率。

**技术取舍** · 预处理往往能改善异常页面，但会增加每页开销，也可能误改正常输入。是否启用取决于输入分布。

[PaddleOCR 3.x 快速开始](https://www.paddleocr.ai/main/en/quick_start.html) · [PaddleOCR 官方仓库](https://github.com/PaddlePaddle/PaddleOCR)

<a id="repro-hunyuan-ocr-doc"></a>

### 运行 HunyuanOCR-1.5 单页文档解析

[腾讯 · HunyuanOCR](team-map.md#tencent-hunyuan-ocr)

用统一推理文档的 vLLM 本地路径，解析自制的标题、表格与数值小票。

**环境** · Linux、Python 3.12、支持官方统一推理环境的 CUDA 13 GPU、uv 与项目文档指定 vLLM 版本。设备环境不同可按官方页面选择独立配置。

1. 克隆 https://github.com/Tencent-Hunyuan/HunyuanOCR，使用 docs/inference/inference.md 安装统一推理依赖。
2. 下载权重：hf download tencent/HunyuanOCR --local-dir ./HunyuanOCR --exclude "v1.0/*"。运行 MODEL_PATH=./HunyuanOCR GPU=0 PORT=8000 bash inference/vLLM/serve.sh，并访问本地 127.0.0.1:8000/v1/models 检查模型就绪。
3. 自制 document.png 含中文标题和 2×2 表格。运行 python inference/vLLM/infer_vllm_client.py --image ./document.png --task-type doc_parse --model tencent/HunyuanOCR --port 8000 --max-tokens 4096。

**验收** · 保存模型输出、图片与人工参考文本。核对标题、数字和四个表格单元格是否齐全，并记录首轮耗时和输出长度。

**技术取舍** · 解析任务的输出长度和图像分辨率影响延时与显存。比较推理后端或加速方案时固定权重版本、输入和解码参数。

[HunyuanOCR 官方代码与本地运行示例](https://github.com/Tencent-Hunyuan/HunyuanOCR) · [官方统一推理指南](https://github.com/Tencent-Hunyuan/HunyuanOCR/blob/main/docs/inference/inference.md)

<a id="lab-mmdet-rtmdet-cpu"></a>

### 在 CPU 跑一次 RTMDet-tiny 目标检测

[OpenMMLab · MMDetection](team-map.md#openmmlab-mmdetection)

用固定配置、权重和图片做检测推理，观察可视化结果。

**环境** · Linux x86-64、Python 虚拟环境、CPU 版 PyTorch。使用 MMDetection 3.3.0 及官方兼容表中的 MMEngine 与 MMCV。

1. 按 MMDetection 官方 Get Started 安装 CPU 版 PyTorch、MMEngine 和带算子的兼容 MMCV。克隆 MMDetection 3.3.0 并在仓库根目录完成可编辑安装。
2. 运行 mim download mmdet --config rtmdet_tiny_8xb32-300e_coco --dest .，取得配置脚本和 checkpoint。
3. 从仓库根目录执行 python demo/image_demo.py demo/demo.jpg rtmdet_tiny_8xb32-300e_coco.py --weights rtmdet_tiny_8xb32-300e_coco_20220902_112414-78e30dcc.pth --device cpu。
4. 打开程序输出目录，检查示例图片上的类别、置信度和框的位置。

**验收** · 运行结束后应生成可视化和预测结果。改变分数阈值时记录检测框数量和置信度变化。

**技术取舍** · 一次示例只能验证推理接口。测精度需按固定 COCO 切分评估，测性能需固定尺寸、预热和线程数。

[MMDetection 3.3.0 官方安装及 CPU 示例](https://mmdetection.readthedocs.io/en/stable/get_started.html) · [MMDetection 推理输出说明](https://mmdetection.readthedocs.io/en/stable/user_guides/inference.html)

<a id="lab-applied-sam2-point-box"></a>

### SAM 2 单图比较点提示与框提示

[Meta · Segment Anything Model 2](team-map.md#global-meta-sam2)

用同一图片和真值轮廓检查交互式提示的效果，记录容易粘连的邻近物体。

**环境** · 建议 CUDA GPU。按 SAM 2 README 安装，使用小型官方权重和自带预测 notebook。

1. 用官方单图 predictor 对同一高清图像调用 set_image 一次。手工为目标画真值掩码。
2. 各运行一次单正点、正点加背景负点和包围框提示。统一 multimask_output 策略，保存预测掩码及分数。
3. 计算三套预测相对真值的 IoU。并排显示目标相邻、遮挡和细长边缘处的错误。

**验收** · 导出每套提示坐标、掩码与 IoU，保证同一图像坐标系和同一评估真值。

**技术取舍** · 交互提示质量依赖操作人员，评估时可分别约定每种方法的点击或绘制预算。

[SAM 2 官方图像预测示例](https://github.com/facebookresearch/sam2)

<a id="lab-applied-sam2-video-occlusion"></a>

### SAM 2 视频传播中断与重新提示

[Meta · Segment Anything Model 2](team-map.md#global-meta-sam2)

给短视频的第一帧加提示，检查物体遮挡、出画再回来时分割是否漂移。

**环境** · 建议 CUDA GPU。SAM 2 小型权重与短视频，按官方示例准备顺序编号 JPEG 帧。

1. 按视频 notebook 初始化 predictor 状态，在第一帧为一个物体添加正点，调用 propagate_in_video 生成掩码。
2. 任选至少 8 帧画真值，覆盖遮挡前、遮挡中与重新进入画面。保存每帧 IoU 与前景像素数。
3. 在首次漂移附近加一条修正提示，重新传播并报告修正前后每帧差异。

**验收** · 两个传播结果共享相同真值与帧顺序。能定位首次漂移、修正位置和重新稳定的帧号。

**技术取舍** · 额外提示会改善部分错帧，也会增加运营标注成本。用每段视频的纠错次数记录这一差别。

[SAM 2 官方视频示例](https://github.com/facebookresearch/sam2)

<a id="lab-applied-aruco-transform"></a>

### 用 ArUco 合成图测试标记检测稳定性

[OpenCV 项目 · OpenCV 标记与几何校准](team-map.md#applied-project-opencv-vision)

将带已知角点的人工标记旋转、透视和模糊，测 ID 检出与角点误差。

**环境** · CPU。带 aruco 模块的 OpenCV 4.x 和 NumPy，无需相机。

1. 用预定义字典生成标记，放在带白色边距的图像中央。记录原始 ID 和四角坐标。
2. 使用 getPerspectiveTransform 和 warpPerspective 构造不同倾斜度与缩放；在部分副本施加 GaussianBlur，用 ArucoDetector 检测。
3. 把真实四角按同一变换映射，与检测四角按相同顺序比较。按变换强度统计检测率和平均角点误差。

**验收** · 无变换时找回正确 ID。任何未检测、错 ID 和已检测但角点偏差大的样例分别记录。

**技术取舍** · 合成图控制几何与模糊，实际场景还需覆盖纸张反光、运动和相机压缩。

[OpenCV ArUco 检测文档](https://docs.opencv.org/4.x/d5/dae/tutorial_aruco_detection.html)

<a id="lab-applied-opencv-reprojection"></a>

### 用留出的棋盘格图像检查相机校准误差

[OpenCV 项目 · OpenCV 标记与几何校准](team-map.md#applied-project-opencv-vision)

对同一相机比较训练棋盘的覆盖范围，检查中心与边缘的重投影误差。

**环境** · CPU。OpenCV 与 NumPy；使用自摄棋盘图，或 OpenCV 校准教程所用样例。

1. 收集不同姿态的至少 15 张棋盘图，用同一内角点规格运行 findChessboardCorners 和 cornerSubPix，留出靠近边缘的图像。
2. 按教程用中央图组和视野分布更均匀的图组分别 calibrateCamera。对留出的图固定内参，使用 solvePnP 求位姿再 projectPoints。
3. 比较留出图的平均和最大点误差，检查失效图片并展示去畸变前后的直线。

**验收** · 两种设置的训练样本和校验样本完全分开。报告内参、畸变系数、有效图片数与像素误差。

**技术取舍** · 变焦、缩放和分辨率变化会影响校准参数。边缘质量需要独立留出验证。

[OpenCV 相机校准教程](https://docs.opencv.org/4.x/dc/dbb/tutorial_py_calibration.html)

<a id="lab-applied-tesseract-page-segmentation"></a>

### Tesseract 的版面模式如何影响票据识别

[Tesseract OCR 项目 · Tesseract OCR](team-map.md#applied-project-tesseract)

在单块正文、双栏和稀疏票据上比较版面模式，保留文本顺序和字符差异。

**环境** · CPU。Tesseract 5 和对应语言包，使用自建图片避免暴露个人数据。

1. 制作正文块、双栏和稀疏编号各三张图，记录阅读顺序、原始文本及字段键值。执行 tesseract image.png stdout -l eng --psm 3 tsv 保存初始结果。
2. 使用 --psm 6 和 --psm 11 重复同一批样本，测试中固定图片与语言模型。按 TSV 的行列框还原行文本。
3. 比较字符错误率与字段匹配率，抽查语序错误和低置信词。

**验收** · 每种版式各有三套输出、评测分母与可复查错误截图。可说明至少一个版面误排。

**技术取舍** · 页面模式依赖文档结构。可先分类文档，再为不同类别设置识别配置。

[Tesseract 命令行与 TSV 输出](https://github.com/tesseract-ocr/tessdoc/blob/main/Command-Line-Usage.md)

<a id="lab-applied-easyocr-bilingual"></a>

### EasyOCR 对照中英混排标牌的字号变化

[Jaided AI · EasyOCR](team-map.md#applied-project-easyocr)

用自制中英双语标牌控制字号，拆开检测遗漏与文字识别错误。

**环境** · CPU。EasyOCR、PyTorch、带中文与拉丁字符的字体，首次运行需下载模型。

1. 用同一文字制作三种字号与两个不同背景的图片，另外保存每行文字框和准确文本。
2. 创建 easyocr.Reader(["ch_sim", "en"], gpu=False)，用 readtext(detail=1) 保存框、文本和置信度。每组只改变字号或背景一项。
3. 按框重叠匹配行，分别统计检测召回、匹配到行上的 CER，以及漏检行数量。

**验收** · 报告二维对照表和典型错例。匹配阈值、文本规范和失败样本的计算口径一致。

**技术取舍** · 小字既可能在检测阶段丢失，也可能在识别阶段出错。拆成两类有助于选择是否放大图像。

[EasyOCR 安装与使用](https://github.com/JaidedAI/EasyOCR)

<a id="lab-applied-coco-ap-iou"></a>

### 用手工框重算 COCO AP50 与 AP75

[COCO 项目 · COCO API 与评价](team-map.md#applied-project-coco-eval)

构造可手算的真实框和预测框，确认框偏差、置信度排序和重复框怎样影响指标。

**环境** · CPU。pycocotools 与 NumPy；自建单类别最小 JSON，含 info、images、categories 和 annotations。

1. 制作 3 张人工样例，每张一个非 crowd 标注。按 COCO 格式填写 xywh、area、image_id 和 category_id，并手算几种预测框 IoU。
2. 用 COCO.loadRes 读入预测列表，再依次运行 COCOeval.evaluate、accumulate、summarize。先测精确框，随后移位或增加高分重复框。
3. 比较 AP50、AP75 与总 AP，并为每种预测改动记录置信度顺序和命中情况。

**验收** · 精确框控制组指标接近满分。IoU 落在 0.50 到 0.75 之间时，能定位 AP50 与 AP75 的差异来源。

**技术取舍** · 极小样本可用于验证格式和实现。模型评测要保留尺寸组、完整标注和类别分布。

[COCO 官方 API 与评价代码](https://github.com/cocodataset/cocoapi)

<a id="lab-applied-torchvision-box-augmentation"></a>

### 用 TorchVision 验证增强后边界框坐标

[PyTorch 基金会 · TorchVision v2 联动变换](team-map.md#applied-project-torchvision-transforms)

对带框自制图同时翻转和缩放，检查几何增强前后框能否正确对齐图像。

**环境** · CPU。相互兼容的 PyTorch、TorchVision；用 100×200 的自制纯色图。

1. 创建 xyxy 格式 BoundingBoxes，画出所有框并记录原始 canvas_size。按 v2 教程把图片与框交给同一个 Compose。
2. 用 RandomHorizontalFlip(p=1) 及 Resize 执行确定性变化，另用裁剪版本观察越界框的处理和 SanitizeBoundingBoxes。
3. 手算一个框的翻转与缩放坐标，与输出逐元素比较并重新绘制；记录裁剪后图像和框数量。

**验收** · 至少一个框的预测坐标与手算一致。移除无效框时，框、标签与掩码保留相同索引。

**技术取舍** · 数据增强要保证语义仍然合理。带文字、朝向或驾驶规则的图片可能不适合直接翻转。

[TorchVision v2 入门](https://pytorch.org/vision/stable/auto_examples/transforms/plot_transforms_getting_started.html)

<a id="direction-speech"></a>

## 语音与音频

<a id="repro-indextts2-demo"></a>

### 运行 IndexTTS2 官方语音合成示例

[哔哩哔哩 · IndexTTS 语音合成](team-map.md#bilibili-indextts)

使用项目自带参考音频与自编中文短句，检查语音输出和情绪条件。

**环境** · 按官方仓库使用 Git LFS、uv 与 NVIDIA GPU 环境，保留充足磁盘下载公开模型权重。先通过 tools/gpu_check.py 确认运行条件。

1. 克隆 https://github.com/index-tts/index-tts.git，进入仓库后运行 git lfs pull 和 uv sync --all-extras。
2. 使用官方建议的 Hugging Face CLI 下载：hf download IndexTeam/IndexTTS-2 --local-dir=checkpoints_2。
3. 运行 uv run tools/gpu_check.py，再运行 uv run webui.py --version 2 --model_dir ./checkpoints_2。用官方示例参考音频合成两次同一句短文本，一次启用情绪条件。

**验收** · 导出两份可正常解码的 WAV，记录采样率、时长和输出文件大小。听检文本是否完整，并记录有无明显截断或杂音。

**技术取舍** · FP16 或 CUDA 优化会改变延时、显存和数值输出。比较不同推理设置时固定参考音频和文本。

[IndexTTS 官方安装、权重下载与启动命令](https://github.com/index-tts/index-tts) · [IndexTTS2 模型权重](https://huggingface.co/IndexTeam/IndexTTS-2)

<a id="lab-zipformer-cpu-asr"></a>

### 用 Zipformer 在 CPU 转写配套示例音频

[小米 · Zipformer](team-map.md#xiaomi-zipformer)

从公开的 ONNX 权重和测试音频出发，跑一遍离线转写。

**环境** · Linux 或 macOS，按 Sherpa-ONNX 文档选择 CPU 版 CLI 或源码构建。准备 small-en 公开模型包。

1. 按官方安装说明构建 sherpa-onnx，确认生成 build/bin/sherpa-onnx-offline。
2. 从 Zipformer 模型页下载并解压 sherpa-onnx-zipformer-small-en-2023-06-26 模型包，保留 tokens.txt、三份模型文件和 test_wavs。
3. 执行 ./build/bin/sherpa-onnx-offline --tokens=./sherpa-onnx-zipformer-small-en-2023-06-26/tokens.txt --encoder=./sherpa-onnx-zipformer-small-en-2023-06-26/encoder-epoch-99-avg-1.int8.onnx --decoder=./sherpa-onnx-zipformer-small-en-2023-06-26/decoder-epoch-99-avg-1.onnx --joiner=./sherpa-onnx-zipformer-small-en-2023-06-26/joiner-epoch-99-avg-1.int8.onnx ./sherpa-onnx-zipformer-small-en-2023-06-26/test_wavs/0.wav。
4. 先与公开示例转写核对，再比较模型包内其他音频的结果、耗时和音频时长。

**验收** · CLI 应输出对应音频的英文转写。用耗时除以音频时长报告实时率，并记下线程数。

**技术取舍** · 模型包对应英语离线识别。对比量化影响时固定音频、解码方法和线程设置。

[Sherpa-ONNX 小型 Zipformer 文件与 CLI 示例](https://k2-fsa.github.io/sherpa/onnx/pretrained_models/offline-transducer/zipformer-transducer-models.html) · [Sherpa-ONNX 开源代码](https://github.com/k2-fsa/sherpa-onnx)

<a id="lab-applied-whisper-chunk-context"></a>

### Whisper 比较整段转写与分段拼接

[OpenAI · Whisper](team-map.md#global-openai-whisper)

自录含长停顿和术语重复的音频，查看分段方式如何影响关键词、时间戳和重复文本。

**环境** · CPU 或单卡。openai-whisper、FFmpeg，使用同一 tiny 或 base 权重和同一自录样本。

1. 准备一段 2 到 3 分钟的授权录音与人工参考。执行 whisper full.wav --model tiny --language English --fp16 False --output_format json，先保存整段结果。
2. 在预先标记的停顿和连续句中间导出等长 WAV 片段。保持模型、语言与解码选项一致，再逐段转写并加回起始时间。
3. 按同一规则生成 WER 和术语命中率，另外抽查边界 5 秒内的漏词、重复词与时间戳重叠。

**验收** · 整段与分段使用相同参考文本。切段起点、拼接规则和至少两个有差异的边界样例可复查。

**技术取舍** · 自由分段可能切断词语或上下文。可在同样文本上追加带重叠区域和去重逻辑的版本。

[Whisper 官方 CLI](https://github.com/openai/whisper)

<a id="lab-applied-vosk-streaming-latency"></a>

### Vosk 流式识别的输入块与结果延迟

[Alpha Cephei · Vosk 离线语音识别](team-map.md#applied-project-vosk)

用同一 WAV 按不同块大小喂给识别器，分别记录部分结果和最终句段。

**环境** · CPU。Vosk Python 包、官方小型同语言模型、16 kHz 单声道 PCM WAV。

1. 运行 Vosk 官方安装页链接的 Python WAV 示例，确认 Model 和 KaldiRecognizer 可读完整录音。
2. 调整读取帧大小为 1600、4000 和 8000，固定采样率。依次用 AcceptWaveform、PartialResult、Result 与 FinalResult 保存输出。
3. 在模拟实时送入的测试中记录相对于开始送入的首次非空部分结果和最终结果时间，同时比较最终文本。

**验收** · 每档至少保留三次记录，包括首个部分结果、中间结果、最后文本和耗时。比较时块大小是唯一变化项。

**技术取舍** · 真实设备还受麦克风缓冲、设备负载与静音判断影响；离线加速运行只能作为吞吐检查。

[Vosk 安装和 Python 样例入口](https://alphacephei.com/vosk/install) · [Vosk 源码](https://github.com/alphacep/vosk-api)

<a id="lab-applied-silero-vad-threshold"></a>

### Silero VAD 对比语音阈值和边界误差

[Silero 项目 · Silero VAD](team-map.md#applied-project-silero-vad)

为语音前置检测标注语音区间，让召回、误报和端点偏差可复算。

**环境** · CPU。silero-vad；按 README 选择 PyTorch 或 ONNX，使用 16 kHz 自录音频。

1. 按官方最小例子调用 load_silero_vad、read_audio 与 get_speech_timestamps。录取或合成含停顿、讲话和背景声的短样本。
2. 把时间戳输出成秒，对 threshold=0.3、0.5、0.7 三档重复推理。预先人工标注至少 10 个语音起止点。
3. 用 20ms 帧比较无语音误报和语音漏报率，再计算起点和终点的绝对时间偏差中位数。

**验收** · 所有阈值共享一套参考时间戳和帧规则。报告至少一条安静和一条背景噪声中的差异。

**技术取舍** · VAD 为端点控制提供信息。阈值升高通常更少保留背景声，也可能切掉低音量讲话。

[Silero VAD 官方样例](https://github.com/snakers4/silero-vad)

<a id="lab-applied-jiwer-wer-cer"></a>

### 用 JiWER 分解语音错误并统一文本规范

[JiWER 项目 · JiWER 语音识别评测](team-map.md#applied-project-jiwer)

对同一批假设和参考分别报告原始评分、规范化评分和删除插入替换数量。

**环境** · CPU。JiWER 4.x，使用自建中英文短句和无语音参考行。

1. 准备英文大小写和标点差异、中文短句、以及空参考对。用 process_words 和 process_characters 保存 WER、CER 和对齐。
2. 冻结规范化步骤，例如大小写、标点、空白和简繁处理是否启用，再对参考和假设同时处理。保存两套结果。
3. 手工核对包含插入和删除的一句，并单列空参考上的插入数。分语种报告语料总错误数和参考长度。

**验收** · 原始和规范化评分都可从输入复算，删除、插入、替换之和与非空参考的总错误数对应。

**技术取舍** · 中文可用 CER 或定义明确的分词 WER。不同规范化会让指标含义发生变化，应保留原文与版本。

[JiWER 仓库及空参考规则](https://github.com/jitsi/jiwer)

[查看运行记录](reproduction.md#lab-applied-jiwer-wer-cer)

<a id="lab-applied-librosa-mel-resolution"></a>

### 改变 mel 特征步长，对比时间与频率分辨率

[librosa 项目 · librosa 音频分析](team-map.md#applied-project-librosa)

构造已知频率和起止时刻的信号，观察时频特征在窗长变化后的差别。

**环境** · CPU。NumPy、librosa 与 matplotlib，无网络数据需求。

1. 以 16 kHz 合成两条不同频率的短正弦，在指定秒数切换，插入一段静音。保留目标频率和切换时刻。
2. 用 librosa.feature.melspectrogram 输入同一波形，比较 n_fft=512 / 1024 与 hop_length=160 / 320，固定 n_mels=64。
3. 记录各配置形状，以相同动态范围画频谱图。读取能量跃迁所对应帧，换算回秒并与参考边界对照。

**验收** · 能从帧步长解释两个输出帧数。根据窗位置和 center 设置说明近似测得的切换时间。

**技术取舍** · 大窗提升频率分辨率也会抹平短变化；线上流式提取还需计算 look-ahead 与缓存开销。

[librosa mel 频谱 API](https://librosa.org/doc/main/api/generated/librosa.feature.melspectrogram.html)

<a id="lab-applied-torchaudio-ctc-alignment"></a>

### 用 TorchAudio 给已知台词做时间对齐

[PyTorch 基金会 · TorchAudio 语音对齐](team-map.md#applied-project-torchaudio-align)

用声学后验对齐录音和已知台词，观察漏写一个词后邻近区间如何漂移。

**环境** · CPU。采用官方教程列出的同版本 torch 与 torchaudio 2.8；下载音频和对齐模型。

1. 下载官方 Forced alignment for multilingual data notebook 或 Python 源码，依时序运行预处理、声学发射、分词和生成 token 区间的部分。
2. 把教程中的一小段音频替换为授权录音及其准确文本，另做删去相邻一个单词的对照。记录采样率与语言规范化规则。
3. 将区间转成秒并核对人工起止；对每次运行保存词区间、置信度与错误示例。

**验收** · 对齐起止按时间单调，落在音频总长内。两种文本对照可见遗漏区域和相邻词的定位变化。

**技术取舍** · 强制对齐使用已知文本，遇到录音和文本错配会产生漂移。不同版本对齐 API 需按各自教程使用。

[TorchAudio 2.8 多语言强制对齐](https://docs.pytorch.org/audio/2.8/tutorials/forced_alignment_for_multilingual_data_tutorial.html)

<a id="lab-applied-ffmpeg-loudness"></a>

### 用 FFmpeg 保持客服录音的响度输入可比

[FFmpeg 项目 · FFmpeg 音频处理](team-map.md#applied-project-ffmpeg-audio)

测量前后两批音频响度和峰值，让 ASR 比较使用相同的音频处理策略。

**环境** · CPU。带 loudnorm 滤镜的 FFmpeg。使用自录或获授权录音。

1. 对输入执行 ffmpeg -i input.wav -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -f null -，收集 stderr 的输入响度、真峰值和 LRA。
2. 按官方 loudnorm 的双遍说明，把测量结果填入 measured_* 参数进行第二遍；明确输出 16 kHz 单声道 WAV。
3. 对归一化结果重新测量，确认目标响度、峰值和录音时长。用同一 ASR 配置检查近静音样本、低音量样本和嘈杂样本的差异。

**验收** · 交付测量 JSON、音频时长对照与识别评分。偏离目标的短音频另列并注明原因。

**技术取舍** · 响度统一也会抬高背景噪声。ASR 对照要分别记录干净和嘈杂录音的表现。

[FFmpeg loudnorm 文档](https://ffmpeg.org/ffmpeg-filters.html#loudnorm)

<a id="direction-foundation"></a>

## 基础模型

<a id="repro-seed-coder-func"></a>

### 用 Seed-Coder 8B 评测几道短函数题

[字节跳动 · Seed-Coder 代码模型](team-map.md#bytedance-seed-coder)

从公开指令权重生成短函数，并用自建单元测试核对正确性和边界行为。

**环境** · Python 与 PyTorch CUDA 环境，按官方 Transformers 示例加载模型。BF16 使用支持该精度且能装载 8B 权重的 GPU，有条件可用多卡 device_map。

1. 打开 ByteDance-Seed/Seed-Coder README 的 Transformers 小节，安装 PyTorch 与 Transformers，填入模型 ByteDance-Seed/Seed-Coder-8B-Instruct。
2. 用官方对话模板输入自编的短函数规格，例如稳定去重、合并闭区间及多键排序。固定生成长度并关闭采样，保存模型原始输出。
3. 从输出中提取函数，在本地隔离测试目录用自建样例和边界用例验证。记录能执行和通过全部测试的题数，单独统计格式错误。

**验收** · 至少三道题，每道题保存输入提示、输出函数和测试结果。固定参数重新运行时可对比输出和通过率。

**技术取舍** · 几道自编题适合做回归和了解运行流程。推理框架、提示模板和最大生成长度会明显影响输出。

[Seed-Coder 官方 Transformers 示例](https://github.com/ByteDance-Seed/Seed-Coder) · [Seed-Coder-8B-Instruct 公开权重](https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Instruct)

<a id="lab-deepseek-r1-ollama"></a>

### 在本地运行 DeepSeek-R1 1.5B 蒸馏版

[DeepSeek · DeepSeek-R1](team-map.md#deepseek-r1)

用小模型跑一个可核对输出的本地推理实验，记录首轮和预热后的生成速度。

**环境** · 装有 Ollama 的 Linux、macOS 或 Windows。CPU 模式可用于短提示测试，首次下载需要联网。

1. 按 Ollama 官方安装页安装并启动服务。Linux 手动启动时在一个终端运行 ollama serve。
2. 在另一个终端运行 ollama pull deepseek-r1:1.5b，确认所需模型下载完成。
3. 运行 ollama run deepseek-r1:1.5b --verbose，输入「把 17、31、8、13 从小到大排序，最终输出 JSON 数组」。
4. 退出后用相同提示再运行一次。保存模型标识、生成长度和 verbose 输出的 eval rate，区分下载或加载时间与推理时间。

**验收** · 模型应返回持续生成的内容，正确最终结果是 [8,13,17,31]。核对两次输出并记录实际速度。

**技术取舍** · 蒸馏小模型适合低成本联通和格式测试。做速度对比时固定模型标识、量化、输入、输出长度和硬件。

[DeepSeek-R1 官方项目及蒸馏说明](https://github.com/deepseek-ai/DeepSeek-R1) · [Ollama 模型标签与运行方法](https://ollama.com/library/deepseek-r1:1.5b) · [Ollama 官方安装页](https://ollama.com/download)

<a id="lab-build-bytelevel-roundtrip"></a>

### 用小语料训练 ByteLevel BPE 并检查中英混排

[Hugging Face · Tokenizers](team-map.md#source-labs-tokenizers)

从分词训练串到编码、回解与字符偏移的验证。

**环境** · Python、tokenizers。自建几十行句子，含中英文、emoji、URL 与多空格。

1. 使用 Tokenizer(models.BPE(unk_token="[UNK]")) 配置 ByteLevel pre_tokenizer 和 decoder。通过 BpeTrainer 的 initial_alphabet=pre_tokenizers.ByteLevel.alphabet() 保留字节覆盖。
2. 用 train_from_iterator 喂训练集，分别设词表 300 和 500，保存 tokenizer JSON。
3. 在未见语料上对比 token ids、偏移、词长分布和解码。记录多个字节 token 对应同一字符位置的样例。

**验收** · 未见输入能回解成预期文本，比较每 100 字的 token 数，并解释不同词表的分割差异。

**技术取舍** · 更大的词表可能降低序列长度，同时会增加 embedding 与输出投影参数。

[Tokenizers 快速上手](https://huggingface.co/docs/tokenizers/main/en/quicktour) · [BpeTrainer](https://huggingface.co/docs/tokenizers/main/en/api/trainers)

[查看运行记录](reproduction.md#lab-build-bytelevel-roundtrip)

<a id="lab-build-left-padding"></a>

### 用小模型重现批量生成的左右填充差异

[Hugging Face · Transformers](team-map.md#source-labs-transformers)

把同一句短提示放进有长短差异的 batch，比较首个新 token。

**环境** · Python、PyTorch CPU、Transformers，下载 HuggingFaceTB/SmolLM2-135M 或另一 decoder-only 小模型。

1. 为没有 pad_token 的 tokenizer 配置 eos_token 作为 pad_token，保留 attention_mask。用不同长度的两条提示分别单独生成，限制 max_new_tokens=5、do_sample=False。
2. 同一请求分别左填充和右填充，调用 model.generate，按填充后的输入长度截取新 token。
3. 对左填充和右填充的首 token 与单样本结果做比对，并记录模型和 Transformers 版本。

**验收** · 左填充批量结果和逐条生成达到预期一致，说明右填充在最后位置取 logits 时可能发生的变化。

**技术取舍** · 模型结构和生成代码版本影响具体结果。服务压测时把 padding 比例和有效 token 数都记录下来。

[Transformers 生成教程](https://huggingface.co/docs/transformers/en/llm_tutorial)

<a id="lab-build-decoding-controls"></a>

### 同一提示下比较贪心、top-p 与低温采样

[Hugging Face · Transformers](team-map.md#source-labs-transformers)

固定模型、提示和生成长度，用 token 级输出理解采样参数。

**环境** · Python、PyTorch CPU、Transformers，选 135M 级可下载模型。

1. 固定前缀，对 do_sample=False 连续运行两次。
2. 对 do_sample=True 运行两组相同种子温度配置，调整 top_p 并记录独特输出数和生成 token 数。
3. 增加 return_dict_in_generate=True、output_scores=True，比较首步转换后的有效候选集合。

**验收** · 至少得到一张跨种子比较表，区分模型原始 logits 和经过生成处理的 scores。

**技术取舍** · 小模型输出质量无法代表线上模型。该实验用于隔离解码规则。

[生成策略](https://huggingface.co/docs/transformers/en/generation_strategies)

<a id="lab-build-causal-mask"></a>

### 检查因果语言模型的补齐与标签遮蔽

[Hugging Face · Transformers](team-map.md#source-labs-transformers)

找出训练批里哪些 token 参与 loss，对照手算交叉熵。

**环境** · Python、PyTorch CPU、Transformers，135M 级小模型与三条不同长度合成样本。

1. 令 tokenizer.pad_token=tokenizer.eos_token（或选择已有 pad token），设置 DataCollatorForLanguageModeling(..., mlm=False) 并打印 input_ids、attention_mask、labels。
2. 检查补齐位置的 labels 是否为 -100。如果 EOS 与 PAD 同 id，核对有效序列中的 EOS 是否被一并屏蔽。
3. 按 attention_mask 自行实现只遮蔽 PAD 的 labels，在 next-token shift 后手算均值交叉熵并对比 model 返回的 loss。

**验收** · 显示每个样本的有效监督 token 数，手算 loss 与模型返回值相符，记录 EOS/PAD 共享的副作用。

**技术取舍** · 做 SFT 时还需明确提示部分是否进入监督。有效 token 的分母应跟训练统计一致。

[Transformers Data Collator](https://huggingface.co/docs/transformers/en/main_classes/data_collator#transformers.DataCollatorForLanguageModeling)

<a id="lab-build-lora-merge"></a>

### 比较 LoRA 适配器独立加载和合并后的输出

[Hugging Face · PEFT](team-map.md#source-labs-peft)

从手动更新适配器到导出合并权重，验证模型交付是否保留训练结果。

**环境** · Python、PyTorch CPU、Transformers、PEFT。下载 SmolLM2-135M 等小模型。

1. 读取原模型层名称并确认目标层。使用 LoraConfig 指定同一命名的 Linear 模块，例如 q_proj、v_proj，再 get_peft_model，并打印训练参数占比。
2. 用几条合成文本做数步优化，save_pretrained 只保存适配器。用未改动基座与 PeftModel.from_pretrained 重新加载。
3. 在 FP32、eval、固定输入下记录 logits，再 merge_and_unload 保存合并模型，比较重载后的 logits 与适配器方案。

**验收** · 报告两种部署的最大绝对偏差和文件大小，确认基座通过独立加载可重复得到普通模型。

**技术取舍** · 独立适配器可共享基座；合并权重更便于单模型交付。量化后再合并需要单独核对支持情况。

[LoRA 配置](https://huggingface.co/docs/peft/en/package_reference/lora) · [PEFT 模型加载与合并](https://huggingface.co/docs/peft/en/package_reference/peft_model)

<a id="lab-build-sft-loss"></a>

### 训练微型 SFT 样例并检查模板与监督 token

[Hugging Face · TRL](team-map.md#source-labs-trl)

对十几条合成问答运行短时 SFT，抽查提示与助手答案如何进入 loss。

**环境** · Python、PyTorch CPU、datasets、Transformers、TRL。选择官方卡注明聊天模板的 SmolLM2-135M-Instruct。

1. 构造 prompt 与 completion 两列，并按 SFTTrainer 文档制作 prompt-completion dataset。对两条样例做 tokenize，打印解码、labels 与被屏蔽 token。
2. 使用 SFTConfig(use_cpu=True, bf16=False, fp16=False, completion_only_loss=True, max_steps=8, per_device_train_batch_size=1, report_to="none", output_dir="out") 初始化 SFTTrainer；用当前文档的 processing_class 参数传入 tokenizer。
3. 训练前后对固定提示执行贪心生成，保存检查点及训练损失，不提交模型到外部平台。

**验收** · 每条样本至少有一个助手 token 参与 loss，训练步骤全部满足有限数值，固定样例可重跑。

**技术取舍** · 几步训练只验证数据流正常；保留独立验证样本和固定模板有助于发现意外的全段监督。

[TRL SFTTrainer](https://huggingface.co/docs/trl/en/sft_trainer)

<a id="lab-build-dpo-trainer"></a>

### 让 DPO 在合成偏好对上跑通一个训练回合

[Hugging Face · TRL](team-map.md#source-labs-trl)

用 chosen/rejected 短回答理解偏好数据列、参考模型和可观测指标。

**环境** · Python、PyTorch CPU、datasets、Transformers、TRL。用 135M 级小模型，准备少量合成偏好对。

1. 以 prompt、chosen、rejected 构造偏好数据。每对回答对齐同一问题，检查 tokenizer 截断后两个回答仍有 token。
2. 按照当前版本文档构造 DPOTrainer 与 DPOConfig，CPU 运行时显式指定 use_cpu=True、bf16=False、fp16=False、max_steps=8 和 report_to="none"，设置处理器和输出目录。
3. 记录训练前后少量未进入训练的比较对，检查日志中的 rewards/chosen、rewards/rejected 与 loss。

**验收** · Trainer 完成八步，样本与偏好列可追溯；指标为有限值。报告训练对与留出对的差别。

**技术取舍** · 样本规模不足以做效果归因。批量训练质量评测需要覆盖短答、长答、拒答和答案等价情况。

[TRL DPOTrainer](https://huggingface.co/docs/trl/en/dpo_trainer)

<a id="lab-build-grpo-deterministic-reward"></a>

### 用可计算的数学小题验证 GRPO 奖励函数

[Hugging Face · TRL](team-map.md#source-labs-trl)

把后训练奖励拆成答案正确与格式合规，先测试奖励再跑短时训练。

**环境** · Python、PyTorch、datasets、TRL。正式 Trainer 使用单张支持所选模型的 GPU；奖励单测可在 CPU 跑。

1. 创建十几道确定答案的合成加法题。按 GRPOTrainer 接口编写接收 completions 与答案列的奖励函数，先核对正确、错误、空和格式破损四类输入。
2. 选 0.5B–1.5B 小模型，按当前 GRPOConfig 文档设定一个合法的生成组大小和批大小，关闭外部实验上报，仅训练少量步骤。
3. 固定提示与留出样本，对比训练前后的奖励均值和格式成功率，并检查同一组 reward 是否存在方差。

**验收** · CPU 单测的奖励值准确，短跑日志中 loss 与 reward 为有限值。留档说明标准化组中全同值的情形。

**技术取舍** · 短跑用于验证训练与奖励连通。生产奖励还需抗格式投机和跨来源题目泄漏检查。

[TRL GRPOTrainer](https://huggingface.co/docs/trl/en/grpo_trainer)

<a id="direction-robotics"></a>

## 机器人与自动驾驶

<a id="lab-unitree-go2-mujoco"></a>

### 在本机 MuJoCo 起 Go2 仿真并读取状态

[宇树科技 · Unitree MuJoCo](team-map.md#unitree-mujoco)

用官方 Python 仿真与测试程序验证本机 DDS 通信和状态回传。

**环境** · Ubuntu 桌面环境、Python 虚拟环境、MuJoCo、unitree_sdk2_python 及其文档要求的 CycloneDDS。

1. 克隆 unitreerobotics/unitree_mujoco 与 unitreerobotics/unitree_sdk2_python，按两仓 README 安装 Python SDK 和仿真依赖。
2. 进入 unitree_mujoco/simulate_python，按 config.py 选择 Go2 并使用 README 给出的本机仿真 DDS 配置。
3. 在该目录运行 python3 ./unitree_mujoco.py，等 Go2 仿真窗口启动。
4. 在第二个终端从 simulate_python 目录运行 python3 ./test/test_unitree_sdk2.py，查看模拟位姿及状态数据。

**验收** · 仿真窗口展示 Go2 场景，测试进程持续打印模拟机器人状态。比对时间戳、关节数量及项目配置。

**技术取舍** · 结果可用于验证本机接口和状态传输。仿真步长、渲染和物理参数会影响时序与轨迹。

[Unitree MuJoCo 官方 Python 示例](https://github.com/unitreerobotics/unitree_mujoco) · [Unitree SDK2 Python 安装与接口](https://github.com/unitreerobotics/unitree_sdk2_python)

<a id="lab-applied-gym-terminated-truncated"></a>

### 在 CartPole 中分清失败终止与步数截断

[Farama Foundation · Gymnasium 强化学习环境](team-map.md#applied-project-gymnasium)

固定种子，运行随机策略与简单控制策略，检查时间上限和真正失败的触发情况。

**环境** · CPU。Gymnasium，gym.make("CartPole-v1") 无需开启渲染。

1. 对同一预先记录的种子列表运行随机动作，每步保存 reward、terminated、truncated 和观察到的角度，两个结束条件取或来关闭回合。
2. 再使用基于角度与角速度符号的简单控制策略，记录同样字段。另开一组环境缩短 max_episode_steps 验证截断条件。
3. 分别统计累计回报、回合长度、达到时间限制的比率与失败率。写出训练时对 terminated 和 truncated 使用不同自举掩码的计算。

**验收** · 至少生成一个时间截断回合和一个任务失败回合，能从日志复核结束原因及回报。

**技术取舍** · 环境封装会改变时间限制。跨环境比较时应写清默认步数和新限制。

[Gymnasium CartPole 规格](https://gymnasium.farama.org/environments/classic_control/cart_pole/) · [Gymnasium 终止与截断说明](https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/)

<a id="lab-applied-mujoco-hinge-limits"></a>

### MuJoCo 单摆的执行器饱和与采样周期

[Google · MuJoCo 物理仿真器](team-map.md#applied-project-mujoco)

在纯仿真中给定相同的正弦控制，检查执行器限幅、关节响应和仿真步长。

**环境** · CPU。MuJoCo Python 包和一个自建 MJCF 单摆，无需渲染。

1. 创建一个带 hinge 关节和 capsule 几何体的悬挂连杆，配置 motor 和 ctrllimited。用 MjModel.from_xml_string 与 MjData 初始化。
2. 将 ctrlrange 设为 -1 1，对 data.ctrl 写入幅度大于 1 的同一正弦序列，用 mj_step 跑 3 秒。记录 data.time、qpos、qvel 和 actuator_force。
3. 固定输入的物理时钟，换用两个 timestep 重跑，再比较有无饱和时的相位、最大执行力和结束时角度。

**验收** · 两组仿真覆盖相同物理时长。限幅配置下执行器输出与设定范围一致；日志可定位超限请求。

**技术取舍** · 仿真执行器模型简化了实体电机与关节摩擦。实机参数需用独立系统辨识验证。

[MuJoCo Python API](https://mujoco.readthedocs.io/en/stable/python.html) · [MuJoCo 电机 MJCF 参考](https://mujoco.readthedocs.io/en/stable/XMLreference.html#actuator-motor)

<a id="lab-applied-lerobot-dataset-integrity"></a>

### 检查 LeRobot 轨迹的帧、动作和时间戳

[Hugging Face · LeRobot](team-map.md#applied-project-lerobot)

通过一条授权公开轨迹检查照片、观测和控制标签同一时刻如何对齐。

**环境** · CPU。LeRobot 与兼容的 PyTorch；官方数据工具和一个短的公开 LeRobot 数据集。

1. 从官方指南的示例中选数据集，固定 repo 与 revision。用 LeRobotDataset API 选择单条 episode，并按指南打开帧率和字段定义。
2. 导出逐样本索引、时间戳、动作与 observation.state，选开始、中间和结束三帧对照视频。对连续时间增量和动作维度做断言。
3. 另选一条 episode 重复核验；如果比较有无压缩的两份帧，明确用同一解码方案和同一帧号。

**验收** · 写出每条轨迹的帧数、采样间隔分布和状态动作维度，能够查到最后一帧对应的记录。

**技术取舍** · 数据集内声明的采样率和实际传感时钟可能有偏差。复现策略前应检查设备时延与动作格式。

[LeRobotDataset v3 规范](https://huggingface.co/docs/lerobot/lerobot-dataset-v3) · [LeRobot 可视化等数据工具](https://huggingface.co/docs/lerobot/using_dataset_tools)

<a id="direction-growth"></a>

## 增长与营销

<a id="lab-applied-dowhy-confounding"></a>

### DoWhy 从已知混杂中恢复营销处理效应

[PyWhy · DoWhy 因果推断](team-map.md#applied-project-dowhy)

合成一个历史活跃程度同时影响优惠券触达和购买的场景，核对估计值与模拟真值。

**环境** · CPU。Python、NumPy、pandas 与 DoWhy，使用自建人造数据。

1. 固定 seed 生成活动前活跃度 X。用 X 生成触达 T，再生成连续购买金额 Y = 2*T + 3*X + 噪声。
2. 先计算两组 Y 均值差。用 DoWhy CausalModel 描述 X→T、X→Y、T→Y，识别 backdoor 集，再用 backdoor.linear_regression 估计平均效果。
3. 调用 refute_estimate(..., method_name="placebo_treatment_refuter") 检查随机替换触达后的估计，保留原估计与安慰剂结果。

**验收** · 用多个种子观察调整 X 后在 2 附近波动，安慰剂结果接近 0；保存绘制的因果图和分组样本数。

**技术取舍** · 这一验证依赖已知生成机制。历史活动数据应额外检查可能遗漏的共同原因与人群重叠。

[DoWhy 简单因果估计](https://www.pywhy.org/dowhy/v0.11/example_notebooks/dowhy_simple_example.html) · [安慰剂检验](https://www.pywhy.org/dowhy/v0.11.1/user_guide/refuting_causal_estimates/refuting_effect_estimates/placebo_treatment.html)

<a id="lab-applied-econml-dml-heterogeneous"></a>

### 用 EconML 找出活动效果不同的两类用户

[PyWhy · EconML 异质处理效应](team-map.md#applied-project-econml)

模拟触达受到历史协变量影响的情况，检查基于交叉拟合的分组处理效应。

**环境** · CPU。EconML 和 scikit-learn，准备 3,000 行合成数据。

1. 随机生成待遇前的群体标记 X 和混杂变量 W。由 W 控制触达概率，把 X=0 的真效应设为 0.2，X=1 设为 1.0，保留生成脚本。
2. 按 EconML DML 说明实例化 LinearDML，设置 discrete_treatment=True，给处理模型选择分类器、结果模型选择回归器。用 fit(Y, T, X=X, W=W) 训练。
3. 对两类 X 计算 effect，记录不同随机种子下的分组均值，并与未经校正的两组均值差比较。

**验收** · 估计区分两组方向，报告与已知真值的差距和组内样本数。通过重跑体会小组样本不稳定。

**技术取舍** · 少数极端倾向得分会抬高方差。部署优惠策略前还需检验其他成本和长期留存。

[EconML DML 文档](https://www.pywhy.org/EconML/spec/estimation/dml.html)

<a id="lab-applied-causalml-uplift-tree"></a>

### 用 Uplift 树画一条预算下的增量曲线

[CausalML 项目 · CausalML Uplift](team-map.md#applied-project-causalml)

在已知处理组与对照组的合成数据上，看触达预算变化对总增量的影响。

**环境** · CPU。CausalML、pandas 和 scikit-learn，使用官方随机合成示例。

1. 按官方 notebook 用合成数据生成器创建具有不同处理效应的人群，分训练、验证两部分。运行 UpliftTreeClassifier。
2. 在留出集按预测增量降序排序，与相同预算的随机触达比较。用 10%、30%、60% 三个预算点记录曲线，并保存随机 seed。
3. 检查 top 人群的处理组与对照组样本数，另画官方 uplift/Qini 曲线并标记基线。

**验收** · 曲线与预算表可逐组重算，top 预算的人群平均增量有明确分母。至少按两种样本量重复。

**技术取舍** · 排序可用于试验方案；预算取舍还要把单次触达成本和负向影响一起纳入。

[CausalML 提升树官方样例](https://causalml.readthedocs.io/en/latest/examples/uplift_trees_with_synthetic_data.html)

<a id="lab-applied-ab-srm-proportions"></a>

### 重算活动 A/B 实验的 SRM 与转化差

[statsmodels 项目 · statsmodels 实验统计](team-map.md#applied-project-statsmodels)

在合成实验日志中同时检查流量分配和业务转化，理解两条检验回答的问题。

**环境** · CPU。Python、SciPy、statsmodels，可手工准备合成两组样本。

1. 准备 3 组汇总，其中一组 1:1 分流正常，一组设置显著偏流，一组给相同流量但不同转化。记录曝光、去重用户与转化事件。
2. 用 scipy.stats.chisquare 对处理组和对照组用户数执行 SRM 检验，期望为分配设定；用 proportions_ztest 比较两组转化率。
3. 将同一用户的重复曝光写入模拟事件表，分别按用户和曝光汇总重算，说明随机化单位为何影响分母。

**验收** · 表格对三组分别显示分流诊断和转化效应。偏流组标记需先回查分配与埋点。

**技术取舍** · 真实实验要同时观察去重、跨设备分组和样本比预期偏移；持续看指标时需采用有明确停止规则的方案。

[statsmodels 比例检验](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportions_ztest.html) · [SciPy 卡方检验](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chisquare.html)

[查看运行记录](reproduction.md#lab-applied-ab-srm-proportions)
