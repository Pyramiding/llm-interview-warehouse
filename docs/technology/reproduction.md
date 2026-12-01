# 复现记录与踩坑索引

[打开网页筛选](https://pyramiding.github.io/llm-interview-warehouse/technology.html?module=repro) · [实验目录](open-source-labs.md)

覆盖 109 个实战实验，其中 15 个有公开的运行记录。下表按最近一次记录标注状态。

实跑通过 12 · 部分验证 3 · 实跑未通过 0 · 暂无实跑记录 94

实跑通过表示在记录的环境和范围内达到了验收条件。部分验证表示只检查了部分步骤或最小样本。

[提交复现记录](#submit-record)

## 实验状态

| 实验 | 最近记录 |
|---|---|
| [CPU 验证梯度累积与等效大批量](open-source-labs.md#lab-build-gradient-accumulation) | [实跑通过 · 2026-12-01](#lab-build-gradient-accumulation) |
| [重现 DistributedSampler 对无法整除样本的补齐与丢弃](open-source-labs.md#lab-build-ddp-uneven) | [实跑通过 · 2026-12-01](#lab-build-ddp-uneven) |
| [用小语料训练 ByteLevel BPE 并检查中英混排](open-source-labs.md#lab-build-bytelevel-roundtrip) | [实跑通过 · 2026-12-01](#lab-build-bytelevel-roundtrip) |
| [用 SQLite FTS5 生成 BM25 与原文引证基线](open-source-labs.md#lab-build-fts-bm25-snippets) | [实跑通过 · 2026-12-01](#lab-build-fts-bm25-snippets) |
| [用 OpenTelemetry 追踪一次本地 RAG 的关键路径](open-source-labs.md#lab-build-otel-trace) | [实跑通过 · 2026-12-01](#lab-build-otel-trace) |
| [用 OpenTelemetry 区分请求量、故障率与耗时分布](open-source-labs.md#lab-build-otel-metrics) | [实跑通过 · 2026-12-01](#lab-build-otel-metrics) |
| [保存训练 checkpoint 后精确对齐续训](open-source-labs.md#lab-build-checkpoint-resume) | [实跑通过 · 2026-12-01](#lab-build-checkpoint-resume) |
| [用 DuckDB 观察语料 Parquet 的列投影与行组裁剪](open-source-labs.md#lab-build-parquet-pruning) | [实跑通过 · 2026-12-01](#lab-build-parquet-pruning) |
| [SQLite FTS5 的标题权重怎样影响排序](open-source-labs.md#lab-applied-fts5-weighted-bm25) | [实跑通过 · 2026-12-01](#lab-applied-fts5-weighted-bm25) |
| [在 Faiss 检查归一化内积与余弦排序](open-source-labs.md#lab-applied-faiss-metric) | [部分验证 · 2026-12-01](#lab-applied-faiss-metric) |
| [字符 n-gram 与词 TF-IDF 对拼写误差的敏感度](open-source-labs.md#lab-applied-tfidf-char-typo) | [实跑通过 · 2026-12-01](#lab-applied-tfidf-char-typo) |
| [用三组手工标注检查 MRR 与 nDCG 的差异](open-source-labs.md#lab-applied-ir-mrr-ndcg) | [部分验证 · 2026-12-01](#lab-applied-ir-mrr-ndcg) |
| [重算活动 A/B 实验的 SRM 与转化差](open-source-labs.md#lab-applied-ab-srm-proportions) | [部分验证 · 2026-12-01](#lab-applied-ab-srm-proportions) |
| [按审核容量选风控阈值并做留出验证](open-source-labs.md#lab-applied-risk-precision-budget) | [实跑通过 · 2026-12-01](#lab-applied-risk-precision-budget) |
| [用 JiWER 分解语音错误并统一文本规范](open-source-labs.md#lab-applied-jiwer-wer-cer) | [实跑通过 · 2026-12-01](#lab-applied-jiwer-wer-cer) |
| [EasyRec 本地点击率样例](open-source-labs.md#commerce-lab-easyrec) | 暂无实跑记录 |
| [RocketQA 小语料召回对照](open-source-labs.md#commerce-lab-rocketqa) | 暂无实跑记录 |
| [PaddleOCR 文档预处理对照](open-source-labs.md#commerce-lab-paddleocr) | 暂无实跑记录 |
| [JDsearch 个性化商品搜索对照](open-source-labs.md#commerce-lab-jdsearch) | 暂无实跑记录 |
| [SCQL 多方 SQL 小样例](open-source-labs.md#commerce-lab-scql) | 暂无实跑记录 |
| [用 KuaiRec 比较热门基线与随机召回](open-source-labs.md#repro-kuairec-offline) | 暂无实跑记录 |
| [用 WeMM-Embedding-2B 跑图文相似度检索](open-source-labs.md#repro-wemm-retrieval) | 暂无实跑记录 |
| [运行 IndexTTS2 官方语音合成示例](open-source-labs.md#repro-indextts2-demo) | 暂无实跑记录 |
| [用 Seed-Coder 8B 评测几道短函数题](open-source-labs.md#repro-seed-coder-func) | 暂无实跑记录 |
| [运行 HunyuanOCR-1.5 单页文档解析](open-source-labs.md#repro-hunyuan-ocr-doc) | 暂无实跑记录 |
| [在本地运行 DeepSeek-R1 1.5B 蒸馏版](open-source-labs.md#lab-deepseek-r1-ollama) | 暂无实跑记录 |
| [用 Zipformer 在 CPU 转写配套示例音频](open-source-labs.md#lab-zipformer-cpu-asr) | 暂无实跑记录 |
| [用 MindSpore 在 CPU 训练 MNIST](open-source-labs.md#lab-mindspore-mnist-cpu) | 暂无实跑记录 |
| [在本机 MuJoCo 起 Go2 仿真并读取状态](open-source-labs.md#lab-unitree-go2-mujoco) | 暂无实跑记录 |
| [在 CPU 跑一次 RTMDet-tiny 目标检测](open-source-labs.md#lab-mmdet-rtmdet-cpu) | 暂无实跑记录 |
| [用 vLLM 比较两档并发下的延迟与吞吐](open-source-labs.md#lab-vllm-serving-latency) | 暂无实跑记录 |
| [用两进程 Gloo 检查 all_reduce 和 all_gather](open-source-labs.md#lab-build-gloo-allreduce) | 暂无实跑记录 |
| [用 torch.utils.benchmark 找到小矩阵的线程开销](open-source-labs.md#lab-build-cpu-threads) | 暂无实跑记录 |
| [导出支持动态批大小的 ONNX 模型](open-source-labs.md#lab-build-onnx-dynamic-batch) | 暂无实跑记录 |
| [对 ONNX 全连接模型做动态 INT8 量化](open-source-labs.md#lab-build-onnx-int8) | 暂无实跑记录 |
| [不加载整张权重矩阵，读取 Safetensors 的指定切片](open-source-labs.md#lab-build-tensor-slice) | 暂无实跑记录 |
| [用小模型重现批量生成的左右填充差异](open-source-labs.md#lab-build-left-padding) | 暂无实跑记录 |
| [同一提示下比较贪心、top-p 与低温采样](open-source-labs.md#lab-build-decoding-controls) | 暂无实跑记录 |
| [验证流式数据集的顺序、缓冲 shuffle 与重播](open-source-labs.md#lab-build-stream-shards) | 暂无实跑记录 |
| [比较语料混合在来源耗尽时的采样策略](open-source-labs.md#lab-build-mix-exhaustion) | 暂无实跑记录 |
| [检查因果语言模型的补齐与标签遮蔽](open-source-labs.md#lab-build-causal-mask) | 暂无实跑记录 |
| [比较 LoRA 适配器独立加载和合并后的输出](open-source-labs.md#lab-build-lora-merge) | 暂无实跑记录 |
| [训练微型 SFT 样例并检查模板与监督 token](open-source-labs.md#lab-build-sft-loss) | 暂无实跑记录 |
| [让 DPO 在合成偏好对上跑通一个训练回合](open-source-labs.md#lab-build-dpo-trainer) | 暂无实跑记录 |
| [比较 ZeRO-3 模型状态的显存估算](open-source-labs.md#lab-build-zero-memory) | 暂无实跑记录 |
| [在 CPU 比较同一模型的 Q4_K_M 和 Q8_0](open-source-labs.md#lab-build-gguf-quantize) | 暂无实跑记录 |
| [分开测量 prompt 处理和续写生成的 CPU 吞吐](open-source-labs.md#lab-build-llama-resource) | 暂无实跑记录 |
| [让 llama.cpp 只生成满足 Schema 的 JSON](open-source-labs.md#lab-build-llama-schema) | 暂无实跑记录 |
| [在本地测 Ollama 冷加载与模型驻留](open-source-labs.md#lab-build-ollama-keepalive) | 暂无实跑记录 |
| [用 Ollama 本地嵌入验证批查询的语义相近性](open-source-labs.md#lab-build-ollama-embed) | 暂无实跑记录 |
| [验证 SGLang Radix 缓存对共享长前缀的作用](open-source-labs.md#lab-build-radix-cache) | 暂无实跑记录 |
| [用 SGLang 跑一组受限枚举的客服路由](open-source-labs.md#lab-build-sglang-choice) | 暂无实跑记录 |
| [读取 vLLM 提示概率与新 token 候选](open-source-labs.md#lab-build-vllm-logprobs) | 暂无实跑记录 |
| [在 vLLM 离线引擎中验证自动前缀复用](open-source-labs.md#lab-build-vllm-shared-prefix) | 暂无实跑记录 |
| [在 vLLM 中按请求切换两份 LoRA 适配器](open-source-labs.md#lab-build-vllm-lora-routing) | 暂无实跑记录 |
| [对比 Flat 精确检索与 HNSW 的召回和延迟](open-source-labs.md#lab-build-faiss-hnsw) | 暂无实跑记录 |
| [给向量索引绑定业务 ID 并检查重载一致性](open-source-labs.md#lab-build-faiss-id-map) | 暂无实跑记录 |
| [在本地 Qdrant 给检索结果加业务范围过滤](open-source-labs.md#lab-build-qdrant-scope) | 暂无实跑记录 |
| [对照稀疏、稠密召回与 RRF 混合结果](open-source-labs.md#lab-build-qdrant-rrf) | 暂无实跑记录 |
| [用 Sentence Transformers 搭一套召回再重排的管线](open-source-labs.md#lab-build-rerank-stage) | 暂无实跑记录 |
| [用 GraphRAG 比较局部事实与跨文档汇总](open-source-labs.md#lab-build-graphrag-global) | 暂无实跑记录 |
| [用 MCP stdio 校验本地计算工具的输入契约](open-source-labs.md#lab-build-mcp-tools) | 暂无实跑记录 |
| [用 MCP 资源模板读取可引用的本地文档](open-source-labs.md#lab-build-mcp-resources) | 暂无实跑记录 |
| [用 LangGraph 中断模拟审批后恢复](open-source-labs.md#lab-build-langgraph-approval) | 暂无实跑记录 |
| [检查 LangGraph 能否在进程重启后恢复两个会话](open-source-labs.md#lab-build-langgraph-reopen) | 暂无实跑记录 |
| [用 Pydantic AI 的模型替身测试工具选用](open-source-labs.md#lab-build-pydantic-test-agent) | 暂无实跑记录 |
| [用 Ray Data 处理带稳定 ID 的离线预测批次](open-source-labs.md#lab-build-ray-map-batches) | 暂无实跑记录 |
| [检查 Ray Data worker 是否复用模型初始化](open-source-labs.md#lab-build-ray-actor-reuse) | 暂无实跑记录 |
| [用 ONNX Runtime profiling 找到 CPU 推理开销](open-source-labs.md#lab-build-ort-profile) | 暂无实跑记录 |
| [用可计算的数学小题验证 GRPO 奖励函数](open-source-labs.md#lab-build-grpo-deterministic-reward) | 暂无实跑记录 |
| [对照 GGUF 量化档位在固定自建语料上的困惑度](open-source-labs.md#lab-build-gguf-perplexity) | 暂无实跑记录 |
| [Faiss IVF Flat 检查分桶数与搜索预算](open-source-labs.md#lab-applied-faiss-ivf-nprobe) | 暂无实跑记录 |
| [用 PyTerrier 在同一索引比较 BM25 与 PL2](open-source-labs.md#lab-applied-pyterrier-bm25-pl2) | 暂无实跑记录 |
| [用 BEIR 检查密集检索在跨领域语料的表现](open-source-labs.md#lab-applied-beir-nfcorpus-baseline) | 暂无实跑记录 |
| [用 ranx 比较检索改动的逐查询收益](open-source-labs.md#lab-applied-ranx-paired-significance) | 暂无实跑记录 |
| [用 MovieLens 训练双塔召回并检查冷启动](open-source-labs.md#lab-applied-tfrs-dual-tower) | 暂无实跑记录 |
| [评分排序的随机切分和时间切分对照](open-source-labs.md#lab-applied-tfrs-ranking-split) | 暂无实跑记录 |
| [联合训练召回与评分，比较任务权重](open-source-labs.md#lab-applied-tfrs-multitask-balance) | 暂无实跑记录 |
| [从单条回归到列表排序损失](open-source-labs.md#lab-applied-tfrs-listwise-vs-pointwise) | 暂无实跑记录 |
| [用 RecBole 对比 BPR 与热门榜单](open-source-labs.md#lab-applied-recbole-bpr-vs-pop) | 暂无实跑记录 |
| [用 GRU4Rec 检查近期行为对下一项推荐的影响](open-source-labs.md#lab-applied-recbole-session-gru) | 暂无实跑记录 |
| [SAR 物品相似度在稀疏交互下的表现](open-source-labs.md#lab-applied-recommenders-sar-cold) | 暂无实跑记录 |
| [用 PaddleRec DIN 样例检查历史序列掩码](open-source-labs.md#lab-applied-paddlerec-din-history-mask) | 暂无实跑记录 |
| [DeepFM 检查稀疏字段对广告 CTR 建模的贡献](open-source-labs.md#lab-applied-paddlerec-deepfm-fields) | 暂无实跑记录 |
| [从 PaddleRec ESMM 检查点击与转化概率约束](open-source-labs.md#lab-applied-paddlerec-esmm-probability) | 暂无实跑记录 |
| [DoWhy 从已知混杂中恢复营销处理效应](open-source-labs.md#lab-applied-dowhy-confounding) | 暂无实跑记录 |
| [用 EconML 找出活动效果不同的两类用户](open-source-labs.md#lab-applied-econml-dml-heterogeneous) | 暂无实跑记录 |
| [用 Uplift 树画一条预算下的增量曲线](open-source-labs.md#lab-applied-causalml-uplift-tree) | 暂无实跑记录 |
| [风控样本的 SMOTE 放在训练折内](open-source-labs.md#lab-applied-smote-train-fold) | 暂无实跑记录 |
| [用概率校准曲线核对风控分数的可靠性](open-source-labs.md#lab-applied-risk-calibration) | 暂无实跑记录 |
| [CatBoost 检查类别编码与时间泄漏](open-source-labs.md#lab-applied-catboost-categorical-time) | 暂无实跑记录 |
| [用 TreeExplainer 核对两批样本的风险特征变化](open-source-labs.md#lab-applied-shap-risk-drift) | 暂无实跑记录 |
| [Whisper 比较整段转写与分段拼接](open-source-labs.md#lab-applied-whisper-chunk-context) | 暂无实跑记录 |
| [Vosk 流式识别的输入块与结果延迟](open-source-labs.md#lab-applied-vosk-streaming-latency) | 暂无实跑记录 |
| [Silero VAD 对比语音阈值和边界误差](open-source-labs.md#lab-applied-silero-vad-threshold) | 暂无实跑记录 |
| [改变 mel 特征步长，对比时间与频率分辨率](open-source-labs.md#lab-applied-librosa-mel-resolution) | 暂无实跑记录 |
| [用 TorchAudio 给已知台词做时间对齐](open-source-labs.md#lab-applied-torchaudio-ctc-alignment) | 暂无实跑记录 |
| [用 FFmpeg 保持客服录音的响度输入可比](open-source-labs.md#lab-applied-ffmpeg-loudness) | 暂无实跑记录 |
| [SAM 2 单图比较点提示与框提示](open-source-labs.md#lab-applied-sam2-point-box) | 暂无实跑记录 |
| [SAM 2 视频传播中断与重新提示](open-source-labs.md#lab-applied-sam2-video-occlusion) | 暂无实跑记录 |
| [用 ArUco 合成图测试标记检测稳定性](open-source-labs.md#lab-applied-aruco-transform) | 暂无实跑记录 |
| [用留出的棋盘格图像检查相机校准误差](open-source-labs.md#lab-applied-opencv-reprojection) | 暂无实跑记录 |
| [Tesseract 的版面模式如何影响票据识别](open-source-labs.md#lab-applied-tesseract-page-segmentation) | 暂无实跑记录 |
| [EasyOCR 对照中英混排标牌的字号变化](open-source-labs.md#lab-applied-easyocr-bilingual) | 暂无实跑记录 |
| [用手工框重算 COCO AP50 与 AP75](open-source-labs.md#lab-applied-coco-ap-iou) | 暂无实跑记录 |
| [在 CartPole 中分清失败终止与步数截断](open-source-labs.md#lab-applied-gym-terminated-truncated) | 暂无实跑记录 |
| [MuJoCo 单摆的执行器饱和与采样周期](open-source-labs.md#lab-applied-mujoco-hinge-limits) | 暂无实跑记录 |
| [检查 LeRobot 轨迹的帧、动作和时间戳](open-source-labs.md#lab-applied-lerobot-dataset-integrity) | 暂无实跑记录 |
| [用 TorchVision 验证增强后边界框坐标](open-source-labs.md#lab-applied-torchvision-box-augmentation) | 暂无实跑记录 |

## 运行记录

<a id="lab-build-gradient-accumulation"></a>

### CPU 验证梯度累积与等效大批量

**2026-12-01 · 实跑通过**

- 环境 · macOS 27.2.1，Apple Silicon arm64 CPU，Python 3.12.12，PyTorch 2.12.1、NumPy 2.2.2。
- 结果 · 64 条样本一次反传与 4 个均长微批的最大梯度差为 2.66e-15，更新后权重差为 1.39e-16。63 条样本按微批人数加权后梯度差为 1.78e-15。微批等权对照的梯度差为 0.0432，累积不缩放的梯度差为 25.97。
- 验证范围与踩坑 · 固定随机种子，在单线程 CPU 上比较 float64 线性回归。每种方案从同一组权重开始，均执行一次 SGD 更新。

~~~text
python tools/repro/infra.py lab-build-gradient-accumulation
~~~

<a id="lab-build-ddp-uneven"></a>

### 重现 DistributedSampler 对无法整除样本的补齐与丢弃

**2026-12-01 · 实跑通过**

- 环境 · macOS 27.2.1，Apple Silicon arm64 CPU，Python 3.12.12，PyTorch 2.12.1、NumPy 2.2.2。
- 结果 · 9 个样本被补齐为 10 次发放，ID 0 重复。采样器丢尾后剩 8 个不同样本。两个 rank 使用不同 epoch 时只覆盖 7 个 ID。DataLoader 自己丢尾时，rank 0 的批大小从 2、2、1 变为 2、2。
- 验证范围与踩坑 · 显式实例化两个 rank 的 DistributedSampler，并跑过 DataLoader 的两种丢尾设置。范围限于采样行为，无需启动进程组。

~~~text
python tools/repro/infra.py lab-build-ddp-uneven
~~~

<a id="lab-build-bytelevel-roundtrip"></a>

### 用小语料训练 ByteLevel BPE 并检查中英混排

**2026-12-01 · 实跑通过**

- 环境 · macOS 27.2.1，Apple Silicon arm64 CPU，Python 3.12.12，tokenizers 0.22.0。
- 结果 · 两套 tokenizer 保存重载后均能逐字回解两条未见混排文本。配置词表上限 300 与 500，实际词表分别为 300 和 371。每百个 Unicode 字符分别产生 107.69 与 98.08 个 token，样例中的「单」由三枚同偏移 token 表示。
- 验证范围与踩坑 · 用 64 条自建中英混排样本训练。记录完整 token ID、偏移宽度分布与多 token 同偏移的示例。小语料的合并候选提前耗尽，第二套词表未达到上限。

~~~text
python tools/repro/infra.py lab-build-bytelevel-roundtrip
~~~

<a id="lab-build-fts-bm25-snippets"></a>

### 用 SQLite FTS5 生成 BM25 与原文引证基线

**2026-12-01 · 实跑通过**

- 环境 · macOS 27.2.1（arm64 CPU），Python 3.12.11，SQLite 3.54.0（FTS5，Python sqlite3）
- 结果 · 4 条自建英文文档。标题加权时 car charger 的命中顺序为 [1, 2]，改为正文字段加权后为 [2, 1]。两条命中均保留文档 ID 和高亮片段。同义查询 automobile charger 与词形查询 car charging 均为 0 命中。
- 验证范围与踩坑 · 验证了 FTS5 建索引、参数绑定、BM25 调权、证据片段以及漏召对照。自建英文样本只适合检查行为，中文生产分词和同义词规则需要独立验证。

~~~text
python3 tools/repro/search_checks.py fts-snippets
~~~

<a id="lab-build-otel-trace"></a>

### 用 OpenTelemetry 追踪一次本地 RAG 的关键路径

**2026-12-01 · 实跑通过**

- 环境 · macOS 27.2.1，Apple Silicon arm64 CPU，Python 3.12.12，OpenTelemetry API 1.39.1、OpenTelemetry SDK 1.39.1。
- 结果 · 控制台共导出 3 条 trace、10 条 span。正常请求包含检索、重排、生成，空检索在第一阶段结束。生成失败的 span 为 ERROR 并带 1 条 exception 事件，所有子 span 均能用 parent_id 关联到父请求。
- 验证范围与踩坑 · 用本机内存输出与 1 毫秒阶段延迟模拟器校验链路、时序和失败分支。无外部 collector。

~~~text
python tools/repro/infra.py lab-build-otel-trace
~~~

<a id="lab-build-otel-metrics"></a>

### 用 OpenTelemetry 区分请求量、故障率与耗时分布

**2026-12-01 · 实跑通过**

- 环境 · macOS 27.2.1，Apple Silicon arm64 CPU，Python 3.12.12，OpenTelemetry SDK 1.39.1。
- 结果 · 计数器和直方图均覆盖 200 次模拟请求，记录 search 超时 10 次、chat 超时 5 次，总超时率 7.5%。4 个分组的 count、sum 与 bucket counts 都和注入值一致。
- 验证范围与踩坑 · 通过 InMemoryMetricReader 读取聚合，按 endpoint 和 status 两个属性区分分组，验证 10、50、100 毫秒区间及溢出桶。

~~~text
python tools/repro/infra.py lab-build-otel-metrics
~~~

<a id="lab-build-checkpoint-resume"></a>

### 保存训练 checkpoint 后精确对齐续训

**2026-12-01 · 实跑通过**

- 环境 · macOS 27.2.1，Apple Silicon arm64 CPU，Python 3.12.12，PyTorch 2.12.1、NumPy 2.2.2。
- 结果 · 连续训练与第 6 步保存、重建、恢复的 12 步损失和学习率逐步一致，最终权重最大差为 0。故意省略 Adam 状态恢复后，第 8 步损失首次出现差异。
- 验证范围与踩坑 · CPU 小型 MLP 含 Dropout，保存并恢复模型、Adam、调度器、CPU RNG、全局步和样本指针。对照实验保留调度器学习率，以隔离优化器历史的影响。

~~~text
python tools/repro/infra.py lab-build-checkpoint-resume
~~~

<a id="lab-build-parquet-pruning"></a>

### 用 DuckDB 观察语料 Parquet 的列投影与行组裁剪

**2026-12-01 · 实跑通过**

- 环境 · macOS 27.2.1，Apple Silicon arm64 CPU，Python 3.12.12，DuckDB 1.4.2。
- 结果 · 两种布局查询均返回 5,000 行，按来源计数一致。两个文件均有 49 个行组，day 的 min/max 覆盖查询值的候选行组分别为 2 个和 49 个。单次查询耗时分别约 1.89 和 3.32 毫秒。
- 验证范围与踩坑 · 单线程生成 20 万行合成语料。保存排序版与固定哈希次序版，记录 EXPLAIN ANALYZE。行组数来自 Parquet 元数据，耗时是当次本机观测。

~~~text
python tools/repro/infra.py lab-build-parquet-pruning
~~~

<a id="lab-applied-fts5-weighted-bm25"></a>

### SQLite FTS5 的标题权重怎样影响排序

**2026-12-01 · 实跑通过**

- 环境 · macOS 27.2.1（arm64 CPU），Python 3.12.11，SQLite 3.54.0（FTS5，Python sqlite3）
- 结果 · 10 条商品文档和 5 个查询。结果集合全部一致，5 个查询的分数或名次有变化。usb charger 的前 3 名由 [2, 1, 9] 变为 [1, 2, 9]，两组 Hit@3 均为 5/5。CSV 写出并重新读回 30 条排序记录。
- 验证范围与踩坑 · 完整执行默认权重与标题权重 5.0 两个分支，按 rowid 打破并列并核查 CSV。实验数据和 CSV 由脚本在临时目录生成。

~~~text
python3 tools/repro/search_checks.py fts-weighted
~~~

<a id="lab-applied-faiss-metric"></a>

### 在 Faiss 检查归一化内积与余弦排序

**2026-12-01 · 部分验证**

- 环境 · macOS 27.2.1（arm64 CPU），Python 3.12.11，NumPy 2.2.2
- 结果 · 原始内积排序为 [0, 1, 2]，查询和文档做 L2 归一化后为 [1, 2, 0]。扩展样例剔除了 1 个零向量。
- 验证范围与踩坑 · 只复核教材里的 NumPy 基线和归一化行为，尚未执行 Faiss 的 IndexFlatIP 或 normalize_L2。

~~~text
python3 tools/repro/search_checks.py cosine-reference
~~~

<a id="lab-applied-tfidf-char-typo"></a>

### 字符 n-gram 与词 TF-IDF 对拼写误差的敏感度

**2026-12-01 · 实跑通过**

- 环境 · macOS 27.2.1（arm64 CPU），Python 3.12.11，NumPy 2.2.2，SciPy 1.16.2，scikit-learn 1.6.1
- 结果 · 50 条商品标题，20 对原始和扰动查询。原始查询两组均命中 20/20。扰动后词 n-gram 命中 12/20，字符 n-gram 命中 20/20。词特征 59 个、非零值 350 个，字符特征 291 个、非零值 3,530 个。扰动例 irranet AX412 的目标文档在字符方案排第 1，词方案未进前 5。
- 验证范围与踩坑 · 复验了两套 TfidfVectorizer、4 组 Recall@5、拼写错误例和稀疏索引开销。脚本另输出本机一次检索用时，样本量和规模有限，用时无法代表生产容量。

~~~text
python3 tools/repro/search_checks.py tfidf-typo
~~~

<a id="lab-applied-ir-mrr-ndcg"></a>

### 用三组手工标注检查 MRR 与 nDCG 的差异

**2026-12-01 · 部分验证**

- 环境 · macOS 27.2.1（arm64 CPU），Python 3.12.11 标准库
- 结果 · 在 3 个查询上，两个排序的平均 RR@10 均为 0.6111，nDCG@10 分别为 0.7212 和 0.6870。加入一个无命中查询后，平均 RR@10 均为 0.4583。单个查询 q1 的 RR@10 为 0.5，nDCG@10 为 0.669672。
- 验证范围与踩坑 · 只复核了计算公式、 graded relevance 与宏平均分母；未运行 ir-measures 的 CLI 和 Python API。

~~~text
python3 tools/repro/search_checks.py ir-reference
~~~

<a id="lab-applied-ab-srm-proportions"></a>

### 重算活动 A/B 实验的 SRM 与转化差

**2026-12-01 · 部分验证**

- 环境 · macOS 27.2.1（arm64 CPU），Python 3.12.11，NumPy 2.2.2，SciPy 1.16.2
- 结果 · 偏流组的 SRM p 值为 1.97×10⁻¹¹，两组转化率同为 10%。等分流且转化率不同的组，SRM p 为 1.0，转化差 5.00 个百分点，比例检验 p 为 0.000723。加入重复曝光后，按曝光统计的转化差为 4.29 个百分点，按用户仍为 5.00 个百分点。
- 验证范围与踩坑 · 运行了 SciPy 的卡方检验和三组事件口径对照。两比例 pooled z 检验用标准库直接计算，未调用 statsmodels。

~~~text
python3 tools/repro/search_checks.py ab-reference
~~~

<a id="lab-applied-risk-precision-budget"></a>

### 按审核容量选风控阈值并做留出验证

**2026-12-01 · 实跑通过**

- 环境 · macOS 27.2.1（arm64 CPU），Python 3.12.11，NumPy 2.2.2，SciPy 1.16.2，scikit-learn 1.6.1
- 结果 · 合成 14 天事件，前 7 天选得固定阈值 0.91325、共 698 条待审。留出集 7 天中有 5 天超过 100 条。第 11 天事件量翻倍后，固定阈值产生 198 条待审，每日 top-100 策略保留 100 条；当天两组命中分别为 40 条和 23 条。
- 验证范围与踩坑 · 阈值只在前 7 天选定。留出与压力对照均逐日保存待审、命中与漏报计数，另输出整体 Precision、Recall 和超容量天数。合成风险分与标签只用于演示容量取舍。

~~~text
python3 tools/repro/search_checks.py risk-budget
~~~

<a id="lab-applied-jiwer-wer-cer"></a>

### 用 JiWER 分解语音错误并统一文本规范

**2026-12-01 · 实跑通过**

- 环境 · macOS 27.2.1，Apple Silicon arm64 CPU，Python 3.12.12，JiWER 4.0.0。
- 结果 · 英文 WER 从 4/9（44.44%）变为 2/9（22.22%），中文 CER 从 3/8（37.50%）变为 2/7（28.57%）。手算例检查到 1 次插入、1 次删除，空参考单独记录 2 次插入。
- 验证范围与踩坑 · 针对合成中英短句分别统计原始和规范化评分。规范化启用 NFKC、大小写折叠、去标点及合并空白。中文重点检查 CER，没有加中文分词。

~~~text
python tools/repro/infra.py lab-applied-jiwer-wer-cer
~~~

<a id="submit-record"></a>

## 提交复现记录

在 [data/reproduction.json](../../data/reproduction.json) 追加一次实际运行的记录并发起 Pull Request。带上实验 ID、运行日期、状态、操作系统与依赖版本、可重跑的命令、观测结果和验证范围。可以用去除敏感信息的最小输出说明现象。失败或只验证部分步骤也可以提交。

| 字段 | 填写内容 |
|---|---|
| lab | 使用实验目录的条目 ID |
| date | 运行日期，格式为 YYYY-MM-DD |
| status | 实跑通过用 passed，部分验证用 partial，实跑未通过用 failed |
| environment | 操作系统、架构、CPU 或 GPU、运行时和依赖版本 |
| command | 运行命令及必要的安装、数据准备步骤 |
| result | 实际输出或可核对的指标 |
| scope | 跑过的步骤、与原路线不同的地方和遇到的问题 |
