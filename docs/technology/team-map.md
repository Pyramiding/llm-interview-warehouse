# 公司与团队技术地图

[打开网页版](https://pyramiding.github.io/llm-interview-warehouse/technology.html?module=teams) · [返回仓库首页](../../README.md)

[公司与团队技术地图](team-map.md) · [工业技术案例库](industrial-cases.md) · [JD 技能图谱](jd-skills.md) · [开源实战与复现](open-source-labs.md) · [复现记录](reproduction.md)

共 246 条，覆盖 82 家公司和机构。每条标注公开团队、研究实验室或公开项目。点击每条出处可核对技术方向。网页版还能跳到站内同公司的岗位、面经和人物。

[Agentic AI Foundation](#global-mcp) · [Airbnb](#scale-airbnb-support) · [Alpha Cephei](#applied-project-vosk) · [Amazon](#global-aws-bedrock) · [Anthropic](#global-anthropic-interpretability) · [AppsFlyer](#scale-appsflyer-predictsk) · [BEIR 项目](#applied-project-beir) · [CNCF](#source-labs-opentelemetry) · [COCO 项目](#applied-project-coco-eval) · [CausalML 项目](#applied-project-causalml) · [DeepSeek](#deepseek-v3) · [DeepSpeed 项目](#source-labs-deepspeed) · [DuckDB Foundation](#source-labs-duckdb) · [FFmpeg 项目](#applied-project-ffmpeg-audio) · [Farama Foundation](#applied-project-gymnasium) · [Google](#global-google-deepmind) · [Hugging Face](#source-labs-transformers) · [Jaided AI](#applied-project-easyocr) · [JiWER 项目](#applied-project-jiwer) · [LangChain](#source-labs-langgraph) · [LinkedIn](#scale-linkedin-job-search-tech) · [Meta](#global-meta-fair) · [Microsoft](#global-microsoft-research) · [MiniMax](#minimax-01) · [NVIDIA](#global-nvidia-tensorrt-llm) · [Netflix](#scale-netflix-rec) · [Ollama](#source-labs-ollama) · [OpenAI](#global-openai-research) · [OpenCV 项目](#applied-project-opencv-vision) · [OpenMMLab](#openmmlab-mmdetection) · [Pinterest](#scale-pinterest-pinsage-tech) · [PyTorch Foundation](#source-labs-pytorch) · [PyTorch 基金会](#applied-project-torchaudio-align) · [PyWhy](#applied-project-dowhy) · [Pydantic](#source-labs-pydantic-ai) · [Qdrant](#source-labs-qdrant) · [Ray 项目](#source-labs-ray-data) · [Recommenders 项目](#applied-project-recommenders) · [SGLang 社区](#source-labs-sglang) · [SHAP 项目](#applied-project-shap) · [SQLite 项目](#source-labs-sqlite-fts) · [Sentence Transformers 社区](#source-labs-sentence-transformers) · [Shopify](#scale-shopify-sidekick) · [Silero 项目](#applied-project-silero-vad) · [Spotify](#scale-spotify-experiments) · [Stripe](#scale-stripe-radar) · [Terrier 项目](#applied-project-pyterrier) · [Tesseract OCR 项目](#applied-project-tesseract) · [Uber](#scale-uber-deepeta) · [Visa](#scale-visa-account-score) · [Yandex](#applied-project-catboost) · [ggml.org](#source-labs-llama-cpp) · [imbalanced-learn 项目](#applied-project-imbalanced-learn) · [ir-measures 项目](#applied-project-ir-measures) · [librosa 项目](#applied-project-librosa) · [ranx 项目](#applied-project-ranx) · [scikit-learn 项目](#applied-project-sklearn-text) · [statsmodels 项目](#applied-project-statsmodels) · [vLLM 社区](#global-vllm) · [中国人民大学](#applied-project-recbole) · [京东](#commerce-jd-ai) · [华为](#huawei-noah-lab) · [哔哩哔哩](#bilibili-search-recall) · [商汤](#sensetime-sensenova-u1) · [字节跳动](#bytedance-seed) · [宇树科技](#unitree-sdk2) · [小米](#xiaomi-zipformer) · [小红书](#rednote-hi-lab) · [快手](#kuaishou-onerec) · [携程集团](#commerce-trip-tripgenie) · [智元机器人](#agibot-world) · [智谱](#zhipu-glm5) · [月之暗面](#moonshot-kimi-k2) · [滴滴](#didi-dispatch) · [百度](#commerce-baidu-search) · [知乎](#zhihu-feed) · [科大讯飞](#iflytek-spark-audio) · [网易](#netease-fuxi) · [美团](#commerce-mei-coarse) · [腾讯](#tencent-ai-lab) · [蚂蚁集团](#commerce-ant-inclusion) · [阿里巴巴](#commerce-ali-qwen)

## Agentic AI Foundation

<a id="global-mcp"></a>

### Model Context Protocol

公开项目 · 智能体与客服

Anthropic 发起的开放协议，用于在模型应用与工具、数据源之间建立标准接口。MCP 后成为 Linux Foundation 旗下 Agentic AI Foundation 的项目。

[MCP 官方文档](https://modelcontextprotocol.io/) · [MCP 项目治理归属公告](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/) · [用 MCP stdio 校验本地计算工具的输入契约](open-source-labs.md#lab-build-mcp-tools) · [用 MCP 资源模板读取可引用的本地文档](open-source-labs.md#lab-build-mcp-resources)

## Airbnb

<a id="scale-airbnb-support"></a>

### Airbnb Voice Support

公开项目 · 智能体与客服

在电话语音入口把用户诉求定位到自助帮助文章，必要时接入人工。

[Airbnb 语音客服工程文章](https://airbnb.tech/ai-ml/listening-learning-and-helping-at-scale-how-machine-learning-transforms-airbnbs-voice-support-experience/) · [Airbnb 电话客服如何推荐准确的帮助文章](industrial-cases.md#scale-airbnb-ivr)

<a id="scale-airbnb-search"></a>

### Airbnb Search

公开项目 · 搜索与检索

Airbnb 的地图界面同时展示多个图钉，线性列表的注意力位置规律无法直接照搬。

[Airbnb 地图搜索排序](https://airbnb.tech/ai-ml/improving-search-ranking-for-maps/) · [地图搜索为什么需要不同的排名目标](industrial-cases.md#scale-airbnb-map-ranking)

<a id="scale-airbnb-chronon-tech"></a>

### Chronon

公开项目 · AI Infra

Airbnb 将批处理序列编码扩展到近实时路径，以减少当前会话事件的等待。

[Airbnb Chronon 近实时特征](https://airbnb.tech/ai-ml/the-guest-journey-updated-in-real-time-extending-airbnbs-sequence-recommender-with-chronon/) · [如何让最新交互即时刷新房源搜索里的用户序列表征](industrial-cases.md#scale-airbnb-chronon)

## Alpha Cephei

<a id="applied-project-vosk"></a>

### Vosk 离线语音识别

公开项目 · 语音与音频

离线识别工具，提供紧凑模型和流式解码 API，可在 CPU 上运行。

[官方项目页](https://github.com/alphacep/vosk-api) · [Vosk 流式识别的输入块与结果延迟](open-source-labs.md#lab-applied-vosk-streaming-latency)

## Amazon

<a id="global-aws-bedrock"></a>

### Amazon Bedrock

公开项目 · AI Infra

AWS 的托管基础模型平台，提供统一的模型推理和调用接口。Knowledge Bases 文档单独说明检索增强与数据接入。

[Amazon Bedrock 官方服务概览](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html) · [Knowledge Bases 原始文档](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html)

<a id="aws-amazon-connect"></a>

### Amazon Connect Customer

公开项目 · 智能体与客服

面向联络中心的公开产品。Amazon Q in Connect 用知识库回答政策和流程问题，支持带对话上下文升级给人工坐席。

[AWS 客服架构指南](https://docs.aws.amazon.com/solutions/ai-enhanced-amazon-connect-customer-experience/) · [订阅客服如何接入账单、订单与人工坐席](industrial-cases.md#case-evergent-connect)

<a id="scale-amazon-ads-tech"></a>

### Amazon Ads

公开项目 · 广告

Amazon Ads 希望保持相对稳定的商品语义表示，同时赶上随时间变化的购物兴趣。

[AWS Amazon Ads 技术案例](https://aws.amazon.com/solutions/case-studies/amazon-ads/) · [站内广告如何同时使用离线商品向量和实时趋势](industrial-cases.md#scale-amazon-ads-streaming) · [多广告渠道怎样在共享预算下联动投放](industrial-cases.md#scale-amazon-ads-full-funnel)

<a id="scale-aws-neptune-risk"></a>

### Amazon Neptune ML

公开项目 · 风控

AWS 的架构指南将交易表扩展成能表达账户和交易关系的异构图。

[AWS 近实时图风控架构](https://docs.aws.amazon.com/solutions/near-real-time-fraud-detection-with-graph-neural-network-on-aws/) · [如何在交易进来时查询关系图并打风险分](industrial-cases.md#scale-aws-gnn-risk)

## Anthropic

<a id="global-anthropic-interpretability"></a>

### Anthropic Interpretability

公开团队 · 机器学习

Anthropic 的模型可解释性研究团队，公开对模型内部特征、神经元和计算回路的研究。

[Anthropic 可解释性团队与发布索引](https://www.anthropic.com/research/team/interpretability) · [用稀疏自编码器拆解 Claude 中间表示](industrial-cases.md#scale-anthropic-sae)

<a id="scale-anthropic-research-agent"></a>

### Claude 多智能体研究系统

公开项目 · 智能体与客服

Anthropic 公开了 Claude Research 的多智能体协作设计和内部对照。

[Anthropic 研究系统文章](https://www.anthropic.com/research/multi-agent-research-system) · [到底哪些研究任务适合拆给并行子 Agent](industrial-cases.md#scale-anthropic-multiagents)

<a id="scale-anthropic-contextual"></a>

### Contextual Retrieval

公开项目 · RAG 与知识库

Anthropic 用片段解释补上被切走的背景，再对检索组合做消融。

[Anthropic Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) · [切块丢上下文时怎样让 RAG 找对文档](industrial-cases.md#scale-anthropic-context-retrieval)

<a id="scale-anthropic-code"></a>

### Claude Agent 工程实践

公开项目 · 智能体与客服

长任务需要保存可由新会话复核的外部状态。Anthropic 给出了用于编码任务的引导与后续执行方案。

[Anthropic 长时 Agent Harness](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) · [跨多个上下文窗口的 Agent 如何交接工程状态](industrial-cases.md#scale-anthropic-harness)

## AppsFlyer

<a id="scale-appsflyer-predictsk"></a>

### PredictSK

公开项目 · 增长与营销

AppsFlyer 在移动营销测量中用早期信号预测短观察窗口外的结果。

[AWS AppsFlyer 案例](https://aws.amazon.com/solutions/case-studies/appsflyer-sagemaker/) · [移动广告早期信号怎样预测长周期效果](industrial-cases.md#scale-appsflyer-predict-sk)

## BEIR 项目

<a id="applied-project-beir"></a>

### BEIR 检索评测

公开项目 · 搜索与检索

统一短文本检索数据加载、可替换的检索后端和评估接口，用不同来源的语料比较排序方法。

[官方项目页](https://github.com/beir-cellar/beir) · [用 BEIR 检查密集检索在跨领域语料的表现](open-source-labs.md#lab-applied-beir-nfcorpus-baseline)

## CNCF

<a id="source-labs-opentelemetry"></a>

### OpenTelemetry

公开项目 · AI Infra

开源可观测性标准与 SDK，可记录推理和检索链路的追踪数据与指标。

[项目文档](https://opentelemetry.io/) · [用 OpenTelemetry 追踪一次本地 RAG 的关键路径](open-source-labs.md#lab-build-otel-trace) · [用 OpenTelemetry 区分请求量、故障率与耗时分布](open-source-labs.md#lab-build-otel-metrics)

## COCO 项目

<a id="applied-project-coco-eval"></a>

### COCO API 与评价

公开项目 · 视觉与多模态

为目标检测和实例分割定义结果格式、IoU 匹配以及精确率与召回率的汇总。

[官方项目页](https://github.com/cocodataset/cocoapi) · [用手工框重算 COCO AP50 与 AP75](open-source-labs.md#lab-applied-coco-ap-iou)

## CausalML 项目

<a id="applied-project-causalml"></a>

### CausalML Uplift

公开项目 · 增长与营销

源自 Uber 的开源因果机器学习工具，提供提升树和观察数据效应估计。

[官方项目页](https://github.com/uber/causalml) · [用 Uplift 树画一条预算下的增量曲线](open-source-labs.md#lab-applied-causalml-uplift-tree)

## DeepSeek

<a id="deepseek-v3"></a>

### DeepSeek-V3

公开项目 · 基础模型

开源 MoE 语言模型。技术报告覆盖混合专家路由、FP8 混合精度训练与跨节点流水线通信。

[DeepSeek-V3 官方仓库](https://github.com/deepseek-ai/DeepSeek-V3) · [技术报告](https://arxiv.org/abs/2412.19437) · [DeepSeek-V3 的低精度分布式训练](industrial-cases.md#case-deepseek-v3-training)

<a id="deepseek-r1"></a>

### DeepSeek-R1

公开项目 · 基础模型

研究强化学习在推理阶段的作用，公开 R1、R1-Zero 和多种蒸馏权重。

[DeepSeek-R1 官方仓库](https://github.com/deepseek-ai/DeepSeek-R1) · [技术报告](https://arxiv.org/abs/2501.12948) · [在本地运行 DeepSeek-R1 1.5B 蒸馏版](open-source-labs.md#lab-deepseek-r1-ollama)

<a id="deepseek-v4"></a>

### DeepSeek-V4

公开项目 · 基础模型

面向长上下文和智能体任务的语言模型。技术报告披露注意力、缓存与长序列推理设计。

[DeepSeek-V4 技术报告](https://arxiv.org/abs/2606.19348) · [DeepSeek-V4-Flash 模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash)

<a id="deepseek-vl2"></a>

### DeepSeek-VL2

公开项目 · 视觉与多模态

将动态切图和稀疏专家模型用于文档 OCR、视觉问答和目标定位。

[DeepSeek-VL2 官方仓库](https://github.com/deepseek-ai/DeepSeek-VL2) · [技术报告](https://arxiv.org/abs/2412.10302)

<a id="deepseek-ocr"></a>

### DeepSeek-OCR

公开项目 · 视觉与多模态

把文档页编码为视觉 token 后交给解码器转写，研究视觉压缩率与识别质量的关系。

[DeepSeek-OCR 官方仓库](https://github.com/deepseek-ai/DeepSeek-OCR)

<a id="deepseek-deepep"></a>

### DeepEP

公开项目 · AI Infra

面向专家并行的通信库，提供跨 GPU 或节点的 token 分发与结果合并原语。

[DeepEP 官方代码及接口](https://github.com/deepseek-ai/DeepEP)

<a id="deepseek-deepgemm"></a>

### DeepGEMM

公开项目 · AI Infra

低精度矩阵乘法内核库，包含通用与分组 GEMM 等路径，可用于分析 MoE 和量化推理的计算开销。

[DeepGEMM 官方仓库](https://github.com/deepseek-ai/DeepGEMM)

<a id="deepseek-flashmla"></a>

### FlashMLA

公开项目 · AI Infra

适配 Multi-head Latent Attention 的 GPU 内核，公开解码及相关稀疏注意力实现和基准脚本。

[FlashMLA 官方仓库](https://github.com/deepseek-ai/FlashMLA)

## DeepSpeed 项目

<a id="source-labs-deepspeed"></a>

### DeepSpeed

公开项目 · AI Infra

为大模型训练提供 ZeRO、卸载和模型状态的显存估算工具。

[项目文档](https://www.deepspeed.ai/) · [比较 ZeRO-3 模型状态的显存估算](open-source-labs.md#lab-build-zero-memory)

## DuckDB Foundation

<a id="source-labs-duckdb"></a>

### DuckDB

公开项目 · AI Infra

进程内列式分析数据库，可读取 Parquet 元数据、做语料过滤与分组。

[项目文档](https://duckdb.org/docs/stable/) · [用 DuckDB 观察语料 Parquet 的列投影与行组裁剪](open-source-labs.md#lab-build-parquet-pruning)

## FFmpeg 项目

<a id="applied-project-ffmpeg-audio"></a>

### FFmpeg 音频处理

公开项目 · 语音与音频

提供音频重采样、响度测量、动态处理和容器转换，可建立 ASR 之前的可重现数据流程。

[官方项目页](https://ffmpeg.org/ffmpeg-filters.html) · [用 FFmpeg 保持客服录音的响度输入可比](open-source-labs.md#lab-applied-ffmpeg-loudness)

## Farama Foundation

<a id="applied-project-gymnasium"></a>

### Gymnasium 强化学习环境

公开项目 · 机器人与自动驾驶

提供可设种子的标准环境接口，分别标记任务终止和时间限制截断。

[官方项目页](https://gymnasium.farama.org/) · [在 CartPole 中分清失败终止与步数截断](open-source-labs.md#lab-applied-gym-terminated-truncated)

## Google

<a id="global-google-deepmind"></a>

### Google DeepMind

研究实验室 · 基础模型

Google 旗下人工智能研究机构，公开的研究项目涵盖基础模型、机器学习算法和科学应用。

[Google DeepMind 官方研究项目](https://deepmind.google/research/projects/)

<a id="global-deepmind-gemini"></a>

### Gemini

公开项目 · 基础模型

原生多模态模型系列，官方模型卡记录各型号的输入输出模态、能力评测和使用范围。

[Gemini 官方模型入口](https://deepmind.google/models/gemini/) · [模型卡列表](https://deepmind.google/models/model-cards/) · [Gemini 1.5 如何验证不同模态的长上下文](industrial-cases.md#scale-gemini-long-context)

<a id="applied-project-tensorflow-recommenders"></a>

### TensorFlow Recommenders

公开项目 · 推荐

TensorFlow 的推荐模型库，示例覆盖双塔检索、候选排序、多任务学习和排序损失。

[官方项目页](https://www.tensorflow.org/recommenders) · [用 MovieLens 训练双塔召回并检查冷启动](open-source-labs.md#lab-applied-tfrs-dual-tower) · [评分排序的随机切分和时间切分对照](open-source-labs.md#lab-applied-tfrs-ranking-split) · [联合训练召回与评分，比较任务权重](open-source-labs.md#lab-applied-tfrs-multitask-balance) · [从单条回归到列表排序损失](open-source-labs.md#lab-applied-tfrs-listwise-vs-pointwise)

<a id="applied-project-mujoco"></a>

### MuJoCo 物理仿真器

公开项目 · 机器人与自动驾驶

从 MJCF 模型描述构建刚体和关节仿真，支持 Python 控制与逐步读取状态。

[官方项目页](https://github.com/google-deepmind/mujoco) · [MuJoCo 单摆的执行器饱和与采样周期](open-source-labs.md#lab-applied-mujoco-hinge-limits)

<a id="scale-google-funsearch"></a>

### FunSearch

公开项目 · 基础模型

DeepMind 将生成式模型和可执行的目标函数结合，用于优化数学与算法问题。

[Google DeepMind FunSearch](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/) · [FunSearch 怎样用外部判题筛选程序候选](industrial-cases.md#scale-deepmind-funsearch)

<a id="scale-google-ad-privacy"></a>

### Google Research 广告隐私建模

公开项目 · 广告

在隐私约束下，模型只看到某次转化的候选点击集合。

[Google Learning from Attribution Sets](https://research.google/pubs/learning-from-attribution-sets/) · [点击与转化无法逐条配对时怎么训练预测模型](industrial-cases.md#scale-google-attribution-sets) · [广告点击样本稀疏时怎样评估差分隐私训练](industrial-cases.md#scale-google-ad-dp)

## Hugging Face

<a id="source-labs-transformers"></a>

### Transformers

公开项目 · 基础模型

提供开源模型加载、文本生成、训练与模型导出接口。

[项目文档](https://huggingface.co/docs/transformers/) · [用小模型重现批量生成的左右填充差异](open-source-labs.md#lab-build-left-padding) · [同一提示下比较贪心、top-p 与低温采样](open-source-labs.md#lab-build-decoding-controls) · [检查因果语言模型的补齐与标签遮蔽](open-source-labs.md#lab-build-causal-mask)

<a id="source-labs-tokenizers"></a>

### Tokenizers

公开项目 · 基础模型

用 Rust 实现分词管线，支持训练、对齐、特殊符号与序列化。

[项目文档](https://huggingface.co/docs/tokenizers/) · [用小语料训练 ByteLevel BPE 并检查中英混排](open-source-labs.md#lab-build-bytelevel-roundtrip)

<a id="source-labs-datasets"></a>

### Datasets

公开项目 · 机器学习

基于 Arrow 与可迭代数据集加载、清洗和混合训练数据。

[项目文档](https://huggingface.co/docs/datasets/) · [验证流式数据集的顺序、缓冲 shuffle 与重播](open-source-labs.md#lab-build-stream-shards) · [比较语料混合在来源耗尽时的采样策略](open-source-labs.md#lab-build-mix-exhaustion)

<a id="source-labs-safetensors"></a>

### Safetensors

公开项目 · AI Infra

保存张量、支持片段读取的格式，常用于交换模型权重。

[项目文档](https://huggingface.co/docs/safetensors/) · [不加载整张权重矩阵，读取 Safetensors 的指定切片](open-source-labs.md#lab-build-tensor-slice)

<a id="source-labs-peft"></a>

### PEFT

公开项目 · 基础模型

实现 LoRA 等参数高效微调及适配器的保存、加载与合并。

[项目文档](https://huggingface.co/docs/peft/) · [比较 LoRA 适配器独立加载和合并后的输出](open-source-labs.md#lab-build-lora-merge)

<a id="source-labs-trl"></a>

### TRL

公开项目 · 基础模型

提供 SFT、DPO、GRPO 等大模型后训练方法的开源 Trainer。

[项目文档](https://huggingface.co/docs/trl/) · [训练微型 SFT 样例并检查模板与监督 token](open-source-labs.md#lab-build-sft-loss) · [让 DPO 在合成偏好对上跑通一个训练回合](open-source-labs.md#lab-build-dpo-trainer) · [用可计算的数学小题验证 GRPO 奖励函数](open-source-labs.md#lab-build-grpo-deterministic-reward)

<a id="applied-project-lerobot"></a>

### LeRobot

公开项目 · 机器人与自动驾驶

面向机器人模仿学习的开源工具，提供多摄像头观测、关节状态与动作的共享数据格式。

[官方项目页](https://huggingface.co/docs/lerobot/) · [检查 LeRobot 轨迹的帧、动作和时间戳](open-source-labs.md#lab-applied-lerobot-dataset-integrity)

## Jaided AI

<a id="applied-project-easyocr"></a>

### EasyOCR

公开项目 · 视觉与多模态

基于 PyTorch 的多语言 OCR，返回文本框、识别字符串及置信度。

[官方项目页](https://github.com/JaidedAI/EasyOCR) · [EasyOCR 对照中英混排标牌的字号变化](open-source-labs.md#lab-applied-easyocr-bilingual)

## JiWER 项目

<a id="applied-project-jiwer"></a>

### JiWER 语音识别评测

公开项目 · 语音与音频

按词或字符统计识别错误，并可输出参考与假设之间的对齐差异。

[官方项目页](https://github.com/jitsi/jiwer) · [用 JiWER 分解语音错误并统一文本规范](open-source-labs.md#lab-applied-jiwer-wer-cer)

## LangChain

<a id="source-labs-langgraph"></a>

### LangGraph

公开项目 · 智能体与客服

通过状态图组织智能体工作流，并提供持久化和人工审批恢复机制。

[项目文档](https://docs.langchain.com/oss/python/langgraph/overview) · [用 LangGraph 中断模拟审批后恢复](open-source-labs.md#lab-build-langgraph-approval) · [检查 LangGraph 能否在进程重启后恢复两个会话](open-source-labs.md#lab-build-langgraph-reopen)

## LinkedIn

<a id="scale-linkedin-job-search-tech"></a>

### LinkedIn AI-Powered Job Search

公开项目 · 搜索与检索

把求职者的自由描述与职业、地点等结构化条件一同纳入检索系统。

[LinkedIn 岗位检索工程文章](https://www.linkedin.com/blog/engineering/ai/building-the-next-generation-of-job-search-at-linkedin) · [LinkedIn 怎样把自然语言求职意图接入检索和排序](industrial-cases.md#scale-linkedin-job-search) · [多个教师模型如何并行产生岗位排序训练数据](industrial-cases.md#scale-linkedin-teacher-distillation)

<a id="scale-linkedin-follows"></a>

### LinkedIn Follows 推荐

公开项目 · 推荐

关注推荐从专业档案抽取成员和创作者表征，以补足显式兴趣和互动数据。

[LinkedIn Follows 语义召回](https://www.linkedin.com/blog/engineering/ai/rebuilding-linkedins-follows-recommendations-with-llm-based-semantic-retrieval-and-ranking) · [LinkedIn 怎样从职业摘要找到值得关注的创作者](industrial-cases.md#scale-linkedin-follow-rec)

<a id="scale-linkedin-ads-tech"></a>

### LinkedIn Ads CTR

公开项目 · 广告

LinkedIn 记录了把浅层方案迁移到深层 CTR 预估后出现的过预测问题。

[LinkedIn Ads CTR 校准文章](https://www.linkedin.com/blog/engineering/machine-learning/challenges-and-practical-lessons-from-building-a-deep-learning-b) · [深度广告 CTR 预估如何处理展示导致的概率偏差](industrial-cases.md#scale-linkedin-ads-calibration)

<a id="scale-linkedin-train-platform"></a>

### LinkedIn 增量与在线训练平台

公开项目 · AI Infra

LinkedIn 在 Feed、职位和广告场景中验证增量训练与在线训练基础设施。

[LinkedIn 在线训练平台](https://www.linkedin.com/blog/engineering/infrastructure/incremental-and-online-training-platform-at-linkedin) · [怎么把日批量训练改成持续更新并验证收益](industrial-cases.md#scale-linkedin-incremental-train)

## Meta

<a id="global-meta-fair"></a>

### Fundamental AI Research（FAIR）

研究实验室 · 机器学习

Meta 的基础人工智能研究实验室，持续发布自监督学习、视觉、多模态等方向的研究。

[Meta 官方 FAIR 十周年回顾](https://ai.meta.com/blog/fair-10-year-anniversary-open-science-meta/)

<a id="global-meta-sam2"></a>

### Segment Anything Model 2

公开项目 · 视觉与多模态

支持提示式图像和视频分割，公开推理代码、模型权重和示例，视频推理可跟踪掩码随时间的变化。

[SAM 2 官方项目与示例](https://github.com/facebookresearch/sam2) · [SAM 2 原论文](https://arxiv.org/abs/2408.00714) · [SAM 2 单图比较点提示与框提示](open-source-labs.md#lab-applied-sam2-point-box) · [SAM 2 视频传播中断与重新提示](open-source-labs.md#lab-applied-sam2-video-occlusion)

<a id="source-labs-faiss"></a>

### Faiss

公开项目 · 搜索与检索

向量近邻检索库，提供暴力扫描、图索引、倒排和压缩索引。

[项目文档](https://github.com/facebookresearch/faiss) · [对比 Flat 精确检索与 HNSW 的召回和延迟](open-source-labs.md#lab-build-faiss-hnsw) · [给向量索引绑定业务 ID 并检查重载一致性](open-source-labs.md#lab-build-faiss-id-map) · [Faiss IVF Flat 检查分桶数与搜索预算](open-source-labs.md#lab-applied-faiss-ivf-nprobe) · [在 Faiss 检查归一化内积与余弦排序](open-source-labs.md#lab-applied-faiss-metric)

<a id="scale-meta-fsdp"></a>

### PyTorch FSDP

公开项目 · AI Infra

Meta 团队的论文介绍了 PyTorch FSDP 在大模型数据并行中的实现。

[PyTorch FSDP 原论文](https://arxiv.org/abs/2304.11277) · [PyTorch FSDP 怎样切分训练态](industrial-cases.md#scale-fsdp-shards)

<a id="scale-meta-whatsapp-alert"></a>

### WhatsApp Scam Alert

公开项目 · 风控

Meta 公开的是 WhatsApp 可选诈骗提醒的早期设计。

[Meta WhatsApp Scam Alert 工程文章](https://engineering.fb.com/2026/08/12/security/how-were-building-scam-alert-whatsapp/) · [加密聊天的诈骗提示如何在端侧运行](industrial-cases.md#scale-whatsapp-local-alert)

## Microsoft

<a id="global-microsoft-research"></a>

### Microsoft Research

研究实验室 · 机器学习

微软全球研究体系，公开计算机视觉、自然语言、机器学习及计算系统的项目和论文索引。

[Microsoft Research 官方入口](https://www.microsoft.com/en-us/research/)

<a id="global-microsoft-research-asia"></a>

### Microsoft Research Asia（微软亚洲研究院）

研究实验室 · 机器学习

Microsoft Research 的亚洲地区实验室，页面列出实验室的研究方向、研究人员和项目。

[Microsoft Research Asia 官方实验室页](https://www.microsoft.com/en-us/research/lab/microsoft-research-asia/)

<a id="global-onnx-runtime"></a>

### ONNX Runtime

公开项目 · AI Infra

微软发起的跨平台模型运行时，以 Execution Providers 适配多类执行后端，并在模型图上执行优化。

[ONNX Runtime 官方站](https://onnxruntime.ai/) · [Execution Providers 官方文档](https://onnxruntime.ai/docs/execution-providers/) · [导出支持动态批大小的 ONNX 模型](open-source-labs.md#lab-build-onnx-dynamic-batch) · [对 ONNX 全连接模型做动态 INT8 量化](open-source-labs.md#lab-build-onnx-int8) · [用 ONNX Runtime profiling 找到 CPU 推理开销](open-source-labs.md#lab-build-ort-profile)

<a id="microsoft-graphrag"></a>

### GraphRAG

公开项目 · RAG 与知识库

微软研究院的文档问答项目。从文本抽取实体和关系，汇总图社区，在查询时按问题范围组织来自多个文档的证据。

[Microsoft Research 项目页](https://www.microsoft.com/en-us/research/project/graphrag/) · [开源仓库](https://github.com/microsoft/graphrag) · [企业知识库怎么回答需要读完整个语料的问题](industrial-cases.md#case-graph-rag-global) · [用 GraphRAG 比较局部事实与跨文档汇总](open-source-labs.md#lab-build-graphrag-global)

<a id="scale-ms-deepspeed"></a>

### DeepSpeed ZeRO

公开项目 · AI Infra

Microsoft Research 将数据并行下重复保存的训练状态作为优化目标。

[Microsoft Research 工程介绍](https://www.microsoft.com/en-us/research/blog/zero-deepspeed-new-system-optimizations-enable-training-models-with-over-100-billion-parameters/) · [ZeRO 三个阶段分别省哪部分显存](industrial-cases.md#scale-zero-memory)

## MiniMax

<a id="minimax-01"></a>

### MiniMax-01

公开项目 · 基础模型

围绕长上下文扩展的模型系列，官方论文介绍 Lightning Attention 与部分全注意力层的混合架构。

[MiniMax-01 技术报告](https://arxiv.org/abs/2501.08313)

<a id="minimax-m1"></a>

### MiniMax-M1

公开项目 · 基础模型

结合混合注意力和后训练扩展测试时计算的推理模型，仓库给出模型、推理示例和评测信息。

[MiniMax-M1 官方仓库](https://github.com/MiniMax-AI/MiniMax-M1) · [M1 技术报告](https://arxiv.org/abs/2506.13585)

<a id="minimax-m25"></a>

### MiniMax-M2.5

公开项目 · 智能体与客服

面向代码及智能体任务的模型，发布资料列出可用权重、推理框架与公开评测。

[MiniMax-M2.5 官方仓库](https://github.com/MiniMax-AI/MiniMax-M2.5)

<a id="minimax-speech"></a>

### MiniMax-Speech

公开项目 · 语音与音频

语音生成研究项目，公开训练架构说明、说话人编码器设计和语音自然度及稳定性实验。

[MiniMax-Speech 官方技术页](https://minimax-ai.github.io/tts_tech_report/) · [MiniMax-Speech 论文](https://arxiv.org/abs/2505.07916) · [MiniMax-Speech 的多语言语音生成评测](industrial-cases.md#case-minimax-speech-quality)

## NVIDIA

<a id="global-nvidia-tensorrt-llm"></a>

### TensorRT-LLM

公开项目 · AI Infra

NVIDIA 的大语言模型推理优化项目，公开量化、批调度、缓存和推理服务实现。

[NVIDIA TensorRT-LLM 官方仓库](https://github.com/NVIDIA/TensorRT-LLM)

<a id="scale-nvidia-megatron"></a>

### Megatron Core

公开项目 · AI Infra

NVIDIA 公开了 Megatron Core 的动态上下文并行调度，用于长短样本混合的训练。

[NVIDIA 动态上下文并行文章](https://developer.nvidia.com/blog/speeding-up-variable-length-training-with-dynamic-context-parallelism-and-nvidia-megatron-core/) · [变长样本如何避免 Context Parallel 中的长尾](industrial-cases.md#scale-megatron-dynamic-cp) · [让分布式预训练的结果可重复](industrial-cases.md#scale-megatron-determinism)

## Netflix

<a id="scale-netflix-rec"></a>

### Netflix 推荐基础模型

公开项目 · 推荐

推荐基础模型用来自多场景的互动，比只用于单一入口的短窗口包含更多用户行为。

[Netflix 推荐基础模型](https://netflixtechblog.com/foundation-model-for-personalized-recommendation-1a0bd8e02d39) · [Netflix 如何用长互动序列训练共享推荐模型](industrial-cases.md#scale-netflix-foundation-scale)

<a id="scale-netflix-genrec"></a>

### Netflix GenRec

公开项目 · 推荐

Netflix 的 GenRec 公开讨论通用大模型推荐时的片库外输出、热度倾向及个性化不足。

[Netflix GenRec 工程文章](https://netflixtechblog.com/genrec-towards-llm-native-recommendation-at-netflix-f20be6f643e3) · [LLM 推荐怎样约束输出为真实片库条目](industrial-cases.md#scale-netflix-genrec-catalog)

## Ollama

<a id="source-labs-ollama"></a>

### Ollama

公开项目 · AI Infra

本地模型管理与推理工具，提供生成、嵌入与结构化输出接口。

[项目文档](https://github.com/ollama/ollama) · [在本地测 Ollama 冷加载与模型驻留](open-source-labs.md#lab-build-ollama-keepalive) · [用 Ollama 本地嵌入验证批查询的语义相近性](open-source-labs.md#lab-build-ollama-embed)

## OpenAI

<a id="global-openai-research"></a>

### OpenAI Research

研究实验室 · 基础模型

OpenAI 的研究发布入口，汇集基础模型、推理、后训练和安全评测的论文或技术报告，可按具体模型查找原始结果。

[OpenAI 官方研究索引](https://openai.com/research/) · [InstructGPT 如何用人工偏好调整回答行为](industrial-cases.md#scale-openai-instruct) · [数学推理怎样比较逐步反馈与结果反馈](industrial-cases.md#scale-openai-process-supervision)

<a id="global-openai-whisper"></a>

### Whisper

公开项目 · 语音与音频

以大规模弱监督数据训练的多语言语音模型，公开转写、语种识别和语音翻译的代码与模型权重。

[Whisper 官方代码与用法](https://github.com/openai/whisper) · [原论文](https://arxiv.org/abs/2212.04356) · [Whisper 跨数据集语音识别如何做弱监督](industrial-cases.md#scale-openai-whisper-weak) · [Whisper 比较整段转写与分段拼接](open-source-labs.md#lab-applied-whisper-chunk-context)

<a id="scale-openai-4o"></a>

### GPT-4o

公开项目 · 视觉与多模态

System Card 同时说明原生多模态能力和音频输出安全评测。

[GPT-4o System Card](https://openai.com/index/gpt-4o-system-card/) · [GPT-4o 原生音频模型的端到端评测](industrial-cases.md#scale-openai-4o-audio)

## OpenCV 项目

<a id="applied-project-opencv-vision"></a>

### OpenCV 标记与几何校准

公开项目 · 视觉与多模态

提供几何变换、相机校准、图像特征与 ArUco 标记检测，用于视觉测量链路。

[官方项目页](https://docs.opencv.org/4.x/) · [用 ArUco 合成图测试标记检测稳定性](open-source-labs.md#lab-applied-aruco-transform) · [用留出的棋盘格图像检查相机校准误差](open-source-labs.md#lab-applied-opencv-reprojection)

## OpenMMLab

<a id="openmmlab-mmdetection"></a>

### MMDetection

公开项目 · 视觉与多模态

开源检测和分割工具箱，将数据、骨干、检测头及评测封装为可组合模块，便于对照训练配置和推理开销。

[MMDetection 官方代码](https://github.com/open-mmlab/mmdetection) · [工具箱与基准论文](https://arxiv.org/abs/1906.07155) · [在 CPU 跑一次 RTMDet-tiny 目标检测](open-source-labs.md#lab-mmdet-rtmdet-cpu)

## Pinterest

<a id="scale-pinterest-pinsage-tech"></a>

### PinSage

公开项目 · 推荐

把用户收藏形成的图结构用于发现内容关系，并为线上召回复用图嵌入。

[PinSage 原论文](https://arxiv.org/abs/1806.01973) · [在十亿级图上构建 Pin 推荐召回](industrial-cases.md#scale-pinterest-pinsage)

<a id="scale-pinterest-pinnerformer-tech"></a>

### PinnerFormer

公开项目 · 推荐

PinnerFormer 用最近的 Pin 互动序列学习服务于多个未来动作的用户表示。

[PinnerFormer 原论文](https://arxiv.org/abs/2205.04507) · [用未来一段时间的行为训练用户表征](industrial-cases.md#scale-pinterest-pinnerformer)

<a id="scale-pinterest-transact-tech"></a>

### TransAct

公开项目 · 推荐

TransAct 将会话内的新用户动作接入 Pinterest 首页排序。

[Pinterest TransAct 原论文](https://arxiv.org/abs/2306.00248) · [实时推荐排序如何接入刚发生的行为](industrial-cases.md#scale-pinterest-transact)

## PyTorch Foundation

<a id="source-labs-pytorch"></a>

### PyTorch

公开项目 · AI Infra

覆盖张量运算、自动求导、编译与分布式训练，并提供模型导出工具。

[项目文档](https://pytorch.org/) · [CPU 验证梯度累积与等效大批量](open-source-labs.md#lab-build-gradient-accumulation) · [用两进程 Gloo 检查 all_reduce 和 all_gather](open-source-labs.md#lab-build-gloo-allreduce) · [重现 DistributedSampler 对无法整除样本的补齐与丢弃](open-source-labs.md#lab-build-ddp-uneven) · [用 torch.utils.benchmark 找到小矩阵的线程开销](open-source-labs.md#lab-build-cpu-threads) · [保存训练 checkpoint 后精确对齐续训](open-source-labs.md#lab-build-checkpoint-resume)

## PyTorch 基金会

<a id="applied-project-torchaudio-align"></a>

### TorchAudio 语音对齐

公开项目 · 语音与音频

提供基于预训练声学模型和发音片段的文本音频强制对齐教程。

[官方项目页](https://docs.pytorch.org/audio/2.8/tutorials/forced_alignment_for_multilingual_data_tutorial.html) · [用 TorchAudio 给已知台词做时间对齐](open-source-labs.md#lab-applied-torchaudio-ctc-alignment)

<a id="applied-project-torchvision-transforms"></a>

### TorchVision v2 联动变换

公开项目 · 视觉与多模态

为图像、边界框与掩码提供同步变换，常用于检测和分割数据增强。

[官方项目页](https://pytorch.org/vision/stable/auto_examples/transforms/plot_transforms_getting_started.html) · [用 TorchVision 验证增强后边界框坐标](open-source-labs.md#lab-applied-torchvision-box-augmentation)

## PyWhy

<a id="applied-project-dowhy"></a>

### DoWhy 因果推断

公开项目 · 增长与营销

输入因果图与数据以识别及估计因果效应，提供安慰剂、子样本和其他稳健性检验。

[官方项目页](https://www.pywhy.org/dowhy/) · [DoWhy 从已知混杂中恢复营销处理效应](open-source-labs.md#lab-applied-dowhy-confounding)

<a id="applied-project-econml"></a>

### EconML 异质处理效应

公开项目 · 增长与营销

用于估计人群处理效应的工具，包含双重机器学习、因果森林和多个推断接口。

[官方项目页](https://www.pywhy.org/EconML/) · [用 EconML 找出活动效果不同的两类用户](open-source-labs.md#lab-applied-econml-dml-heterogeneous)

## Pydantic

<a id="source-labs-pydantic-ai"></a>

### Pydantic AI

公开项目 · 智能体与客服

类型化 Agent 框架，支持工具调用、结构化输出和模型替身测试。

[项目文档](https://ai.pydantic.dev/) · [用 Pydantic AI 的模型替身测试工具选用](open-source-labs.md#lab-build-pydantic-test-agent)

## Qdrant

<a id="source-labs-qdrant"></a>

### Qdrant

公开项目 · RAG 与知识库

开源向量数据库，可在内存中测试过滤、混合召回和索引设计。

[项目文档](https://qdrant.tech/documentation/) · [在本地 Qdrant 给检索结果加业务范围过滤](open-source-labs.md#lab-build-qdrant-scope) · [对照稀疏、稠密召回与 RRF 混合结果](open-source-labs.md#lab-build-qdrant-rrf)

## Ray 项目

<a id="source-labs-ray-data"></a>

### Ray Data

公开项目 · AI Infra

依托 Ray 执行批量转换与模型推理，可由本地并行扩展到多机。

[项目文档](https://docs.ray.io/en/latest/data/) · [用 Ray Data 处理带稳定 ID 的离线预测批次](open-source-labs.md#lab-build-ray-map-batches) · [检查 Ray Data worker 是否复用模型初始化](open-source-labs.md#lab-build-ray-actor-reuse)

## Recommenders 项目

<a id="applied-project-recommenders"></a>

### Recommenders

公开项目 · 推荐

起源于微软的开源推荐项目，整理了协同过滤、召回排序及离线评估示例。

[官方项目页](https://github.com/recommenders-team/recommenders) · [SAR 物品相似度在稀疏交互下的表现](open-source-labs.md#lab-applied-recommenders-sar-cold)

## SGLang 社区

<a id="source-labs-sglang"></a>

### SGLang

公开项目 · AI Infra

开源模型服务项目，覆盖并发调度、缓存复用与结构化生成。

[项目文档](https://github.com/sgl-project/sglang) · [验证 SGLang Radix 缓存对共享长前缀的作用](open-source-labs.md#lab-build-radix-cache) · [用 SGLang 跑一组受限枚举的客服路由](open-source-labs.md#lab-build-sglang-choice)

## SHAP 项目

<a id="applied-project-shap"></a>

### SHAP TreeExplainer

公开项目 · 机器学习

为梯度提升树等模型分解样本预测贡献，提供全局汇总和单样本解释。

[官方项目页](https://shap.readthedocs.io/en/latest/) · [用 TreeExplainer 核对两批样本的风险特征变化](open-source-labs.md#lab-applied-shap-risk-drift)

## SQLite 项目

<a id="source-labs-sqlite-fts"></a>

### SQLite FTS5

公开项目 · 搜索与检索

SQLite 的全文搜索模块，可离线搭建词法召回、排名和证据片段基线。

[项目文档](https://www.sqlite.org/fts5.html) · [用 SQLite FTS5 生成 BM25 与原文引证基线](open-source-labs.md#lab-build-fts-bm25-snippets) · [SQLite FTS5 的标题权重怎样影响排序](open-source-labs.md#lab-applied-fts5-weighted-bm25)

## Sentence Transformers 社区

<a id="source-labs-sentence-transformers"></a>

### Sentence Transformers

公开项目 · RAG 与知识库

提供双塔嵌入、稀疏编码、交叉编码打分和相关检索示例。

[项目文档](https://www.sbert.net/) · [用 Sentence Transformers 搭一套召回再重排的管线](open-source-labs.md#lab-build-rerank-stage)

## Shopify

<a id="scale-shopify-sidekick"></a>

### Shopify Sidekick

公开项目 · 智能体与客服

Sidekick 将商家的任务意图转成 Shopify Flow 自动化。

[Shopify Flow 工程文章](https://shopify.engineering/fine-tuning-agent-shopify-flow) · [Shopify 怎样让自然语言生成可验证的商家工作流](industrial-cases.md#scale-shopify-flow) · [把高 Token 商家查询交给专门训练的 GraphQL 子 Agent](industrial-cases.md#scale-shopify-graphql)

## Silero 项目

<a id="applied-project-silero-vad"></a>

### Silero VAD

公开项目 · 语音与音频

用于检测录音中语音片段的轻量模型，提供 PyTorch 与 ONNX 推理方式。

[官方项目页](https://github.com/snakers4/silero-vad) · [Silero VAD 对比语音阈值和边界误差](open-source-labs.md#lab-applied-silero-vad-threshold)

## Spotify

<a id="scale-spotify-experiments"></a>

### Spotify 个性化与实验平台

公开项目 · 增长与营销

增长团队试图区分本来就会行动的用户和收到消息后才可能改变行为的用户。

[Spotify 站内消息增量实验](https://engineering.atspotify.com/2023/6/experimenting-with-machine-learning-to-target-in-app-messaging) · [Spotify 如何评估哪些用户值得收到站内消息](industrial-cases.md#scale-spotify-inapp) · [上下文 Bandit 如何在独立 A/B 中检验](industrial-cases.md#scale-spotify-bandits) · [生成式功能为什么要先做离线验收再上用户实验](industrial-cases.md#scale-spotify-eval-funnel)

<a id="scale-spotify-genrec"></a>

### Spotify 生成式推荐推理

公开项目 · AI Infra

Spotify 工程团队比较了文本化长历史与更紧凑的线上推荐表示。

[Spotify 生成式推荐推理工程文章](https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm) · [生成式音乐推荐怎样缩短用户历史提示](industrial-cases.md#scale-spotify-genrec-inference)

## Stripe

<a id="scale-stripe-radar"></a>

### Stripe Radar

公开项目 · 风控

Radar 利用支付网络信号对交易风险评分，并为商家提供风险决策和操作入口。

[Stripe Radar 工程文章](https://stripe.com/blog/how-we-built-it-stripe-radar) · [支付反欺诈如何在极不平衡标签下校验拦截](industrial-cases.md#scale-stripe-fraud)

## Terrier 项目

<a id="applied-project-pyterrier"></a>

### PyTerrier

公开项目 · 搜索与检索

在 Python 中定义检索、排序和评测流水线，支持可复用索引、BM25 及检索器组合。

[官方项目页](https://pyterrier.readthedocs.io/) · [用 PyTerrier 在同一索引比较 BM25 与 PL2](open-source-labs.md#lab-applied-pyterrier-bm25-pl2)

## Tesseract OCR 项目

<a id="applied-project-tesseract"></a>

### Tesseract OCR

公开项目 · 视觉与多模态

开源文字识别引擎，可指定版面模式和语言模型，并导出文字、位置和置信度。

[官方项目页](https://github.com/tesseract-ocr/tesseract) · [Tesseract 的版面模式如何影响票据识别](open-source-labs.md#lab-applied-tesseract-page-segmentation)

## Uber

<a id="scale-uber-deepeta"></a>

### DeepETA

公开项目 · 机器学习

路线系统先给出物理可解释的基础 ETA，神经模型再校正误差。

[Uber DeepETA 技术说明](https://www.uber.com/us/en/blog/deepeta-how-uber-predicts-arrival-times/) · [DeepETA 如何纠正路线引擎给出的到达时间](industrial-cases.md#scale-uber-eta)

<a id="scale-uber-michelangelo"></a>

### Michelangelo

公开项目 · AI Infra

Uber 的平台工程文章追踪 Michelangelo 从预测式模型到生成式场景的工具演进。

[Uber Michelangelo 演进](https://www.uber.com/us/en/blog/from-predictive-to-generative-ai/) · [如何给训练和线上预测提供一致的特征定义](industrial-cases.md#scale-uber-feature-platform)

<a id="scale-uber-causal"></a>

### Uber 因果推断

公开项目 · 增长与营销

Uber 介绍用因果推断和统计工具支持产品实验及异质性分析。

[Uber 因果推断工程文章](https://www.uber.com/ug/en/blog/causal-inference-at-uber/) · [随机实验之外怎样找出受营销干预影响的人群](industrial-cases.md#scale-uber-causal-uplift)

## Visa

<a id="scale-visa-account-score"></a>

### Visa Account Attack Intelligence Score

公开项目 · 风控

Visa 的 VAAI Score 提供针对账户枚举异常的风险信号，供发卡方决策。

[Visa 官方风控披露](https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.20661.html) · [支付授权节点怎样使用异常交易风险分](industrial-cases.md#scale-visa-fraud-score)

## Yandex

<a id="applied-project-catboost"></a>

### CatBoost

公开项目 · 风控

面向梯度提升树的开源实现，支持原生类别特征，可与独热编码基线比较。

[官方项目页](https://catboost.ai/docs/en/) · [CatBoost 检查类别编码与时间泄漏](open-source-labs.md#lab-applied-catboost-categorical-time)

## ggml.org

<a id="source-labs-llama-cpp"></a>

### llama.cpp

公开项目 · AI Infra

将 GGUF 模型部署到 CPU 或多种 GPU 后端，提供量化、压测、语法约束和本地 API。

[项目文档](https://github.com/ggml-org/llama.cpp) · [在 CPU 比较同一模型的 Q4_K_M 和 Q8_0](open-source-labs.md#lab-build-gguf-quantize) · [分开测量 prompt 处理和续写生成的 CPU 吞吐](open-source-labs.md#lab-build-llama-resource) · [让 llama.cpp 只生成满足 Schema 的 JSON](open-source-labs.md#lab-build-llama-schema) · [对照 GGUF 量化档位在固定自建语料上的困惑度](open-source-labs.md#lab-build-gguf-perplexity)

## imbalanced-learn 项目

<a id="applied-project-imbalanced-learn"></a>

### imbalanced-learn

公开项目 · 风控

为长尾类别提供采样方法和管线，把采样放进训练折以检查类别不平衡问题。

[官方项目页](https://imbalanced-learn.org/stable/) · [风控样本的 SMOTE 放在训练折内](open-source-labs.md#lab-applied-smote-train-fold)

## ir-measures 项目

<a id="applied-project-ir-measures"></a>

### ir-measures

公开项目 · 搜索与检索

统一解析相关性标注和检索运行文件，计算 nDCG、Recall、MRR 等信息检索指标。

[官方项目页](https://ir-measur.es/en/latest/) · [用三组手工标注检查 MRR 与 nDCG 的差异](open-source-labs.md#lab-applied-ir-mrr-ndcg)

## librosa 项目

<a id="applied-project-librosa"></a>

### librosa 音频分析

公开项目 · 语音与音频

用于生成频谱、mel 特征和音频时间对齐的 Python 工具。

[官方项目页](https://librosa.org/) · [改变 mel 特征步长，对比时间与频率分辨率](open-source-labs.md#lab-applied-librosa-mel-resolution)

## ranx 项目

<a id="applied-project-ranx"></a>

### ranx 排序评测

公开项目 · 搜索与检索

针对查询和排序结果计算检索指标，支持对比多个 run 并做配对统计检验。

[官方项目页](https://amenra.github.io/ranx/) · [用 ranx 比较检索改动的逐查询收益](open-source-labs.md#lab-applied-ranx-paired-significance)

## scikit-learn 项目

<a id="applied-project-sklearn-text"></a>

### scikit-learn 稀疏文本特征

公开项目 · 搜索与检索

由文本生成计数或 TF-IDF 稀疏矩阵，可调整词或字符切分、短语长度及文档频率阈值。

[官方项目页](https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction) · [字符 n-gram 与词 TF-IDF 对拼写误差的敏感度](open-source-labs.md#lab-applied-tfidf-char-typo)

<a id="applied-project-sklearn-eval"></a>

### scikit-learn 概率评估

公开项目 · 风控

以 PR 曲线、概率校准、Brier 分数等方法检查小概率事件预测。

[官方项目页](https://scikit-learn.org/stable/modules/model_evaluation.html) · [用概率校准曲线核对风控分数的可靠性](open-source-labs.md#lab-applied-risk-calibration) · [按审核容量选风控阈值并做留出验证](open-source-labs.md#lab-applied-risk-precision-budget)

## statsmodels 项目

<a id="applied-project-statsmodels"></a>

### statsmodels 实验统计

公开项目 · 增长与营销

统计建模库，包括比例检验、功效分析、线性模型和时间序列。

[官方项目页](https://www.statsmodels.org/stable/) · [重算活动 A/B 实验的 SRM 与转化差](open-source-labs.md#lab-applied-ab-srm-proportions)

## vLLM 社区

<a id="global-vllm"></a>

### vLLM

公开项目 · AI Infra

社区维护的开源大模型推理与服务框架。官方文档介绍 PagedAttention、连续批处理及多设备运行方式。

[vLLM 官方站](https://vllm.ai/) · [vLLM 官方项目与文档入口](https://github.com/vllm-project/vllm) · [PagedAttention 原论文](https://arxiv.org/abs/2309.06180) · [vLLM 怎样管理在线生成中的 KV Cache](industrial-cases.md#case-vllm-paged-attention) · [用 vLLM 比较两档并发下的延迟与吞吐](open-source-labs.md#lab-vllm-serving-latency) · [读取 vLLM 提示概率与新 token 候选](open-source-labs.md#lab-build-vllm-logprobs) · [在 vLLM 离线引擎中验证自动前缀复用](open-source-labs.md#lab-build-vllm-shared-prefix) · [在 vLLM 中按请求切换两份 LoRA 适配器](open-source-labs.md#lab-build-vllm-lora-routing)

## 中国人民大学

<a id="applied-project-recbole"></a>

### RecBole 推荐算法库

公开项目 · 推荐

RUCAIBox 的推荐系统研究工具，统一数据划分、候选选取、模型训练与标准指标。

[官方项目页](https://github.com/RUCAIBox/RecBole) · [用 RecBole 对比 BPR 与热门榜单](open-source-labs.md#lab-applied-recbole-bpr-vs-pop) · [用 GRU4Rec 检查近期行为对下一项推荐的影响](open-source-labs.md#lab-applied-recbole-session-gru)

## 京东

<a id="commerce-jd-ai"></a>

### 京东 AI Research

研究实验室 · 机器学习

公开讲座记录的京东研究团队，研究范围包括多模态、数字人和具身智能。京东 JoyAI 模型报告提供独立的研究成果。

[香港中文大学（深圳）讲座与研究团队介绍](https://www.cuhk.edu.cn/en/event/15524) · [JoyAI-LLM Flash 技术报告](https://arxiv.org/abs/2604.03044)

<a id="commerce-jd-joyai"></a>

### JoyAI-LLM Flash 大模型

公开项目 · 基础模型

京东公开的中等规模语言模型研究，围绕有效词元使用、模型能力及推理开销组织实验。

[JoyAI-LLM Flash 技术报告](https://arxiv.org/abs/2604.03044)

<a id="commerce-jd-query"></a>

### JDsearch 个性化商品搜索数据集

公开项目 · 搜索与检索

京东与中国人民大学合著工作。提供真实商品查询及多种用户交互，用于研究个性化电商搜索。

[JDsearch 论文](https://arxiv.org/abs/2305.14810) · [作者维护的数据说明和发布页](https://github.com/rucliujn/JDsearch) · [商品搜索怎样切出个性化评测集](industrial-cases.md#cn-case-jd-query-dataset) · [JDsearch 个性化商品搜索对照](open-source-labs.md#commerce-lab-jdsearch)

<a id="commerce-jd-ranking"></a>

### 京东电商推荐多目标排序

公开项目 · 推荐

把多方面行为历史与多个排序目标纳入统一模型，论文讨论大规模电商推荐中的多目标排序实现。

[Deep Multifaceted Transformers 论文](https://doi.org/10.1145/3340531.3412697) · [电商推荐如何同时训练多个排序目标](industrial-cases.md#commerce-case-jd-ranking)

<a id="commerce-jd-copy"></a>

### 京东商品文案生成系统

公开项目 · 机器学习

面向电商平台的自动文案生成研究，论文记录了推荐商品文案及直播辅助写作的落地。

[AI Magazine 论文与京东团队作者简介](https://onlinelibrary.wiley.com/doi/full/10.1002/aaai.12084) · [批量生成商品文案如何控制事实漂移](industrial-cases.md#cn-case-jd-product-copy)

<a id="commerce-jd-urban"></a>

### 京东智能城市研究院人工智能实验室

研究实验室 · 机器学习

面向交通和智慧城市的时空数据挖掘，研究包括流量预测、城市计算平台及图时空模型。

[京东科技城市计算团队](https://urban-computing.com/index-40.htm) · [西南交通大学报告及团队介绍](https://news.swjtu.edu.cn/info/1019/103815.htm)

<a id="commerce-jd-voice"></a>

### 京东 JoyAI-Voice 2.0

公开项目 · 语音与音频

京东语音生成方向公开研究，报告讨论连续表征、语义与声学联合建模和自回归语音生成。

[JoyAI-Voice 2.0 技术报告](https://arxiv.org/abs/2610.08834) · [京东探索研究院](https://research.joyai.com/) · [连续语音合成如何同时建模语义和声学](industrial-cases.md#cn-case-jd-continuous-speech)

<a id="scale-jd-service-intent"></a>

### 京东智能客服意图预测

公开项目 · 智能体与客服

在客服入口利用上下文预测咨询意图并降低用户操作成本。

[作者原文](https://jdcorporateblog.com/jds-smart-customer-service-can-predict-consumers-intentions/) · [把用户可能的售后意图放到咨询入口有何收益](industrial-cases.md#cn-case-jd-service-intent-routing)

## 华为

<a id="huawei-noah-lab"></a>

### 诺亚方舟实验室

研究实验室 · 机器学习

公开技术覆盖预训练语言模型、轻量视觉与硬件友好的模型压缩，可按团队代码库查对应论文和项目。

[诺亚方舟预训练项目合集](https://github.com/huawei-noah/Pretrained-Language-Model) · [诺亚方舟视觉骨干合集](https://github.com/huawei-noah/Efficient-AI-Backbones)

<a id="huawei-pangu-weather"></a>

### 盘古气象 Pangu-Weather

公开项目 · 基础模型

用三维神经网络预测全球气象状态，通过不同预测时长的模型生成中期预报。

[Nature 原论文](https://doi.org/10.1038/s41586-023-06185-3) · [作者公布的推理实现](https://github.com/198808xc/Pangu-Weather) · [盘古气象的中期全球天气预报](industrial-cases.md#case-huawei-pangu-forecast)

<a id="huawei-mindspore"></a>

### 昇思 MindSpore

公开项目 · AI Infra

开源深度学习框架，提供自动微分、动态图与静态图、训练和设备部署接口。

[MindSpore 官方框架](https://github.com/mindspore-ai/mindspore) · [MindSpore 文档](https://www.mindspore.cn/docs/en/stable/index.html) · [用 MindSpore 在 CPU 训练 MNIST](open-source-labs.md#lab-mindspore-mnist-cpu)

<a id="huawei-mindie"></a>

### 昇腾 MindIE

公开项目 · AI Infra

昇腾模型推理软件栈，官方资料介绍大模型服务、输入输出、模型适配和部署入口。

[昇腾 MindIE 官方文档](https://www.hiascend.com/document/detail/zh/mindie)

<a id="huawei-torch-npu"></a>

### Ascend Extension for PyTorch

公开项目 · AI Infra

将 PyTorch 算子和设备接口接入昇腾 NPU，版本选择需同时核对 torch、torch_npu 与 CANN。

[Ascend Extension 官方仓库](https://github.com/Ascend/pytorch)

<a id="scale-huawei-autofis"></a>

### AutoFIS 特征交互选择

公开项目 · 推荐

在应用市场推荐里自动筛选交叉特征，处理计算开销和噪声。

[作者原文](https://arxiv.org/abs/2003.11235) · [华为应用市场如何让模型自动筛选特征交叉](industrial-cases.md#cn-case-autofis-appstore)

<a id="scale-huawei-cloudmatrix-infer"></a>

### CloudMatrix-Infer 大模型推理

公开项目 · AI Infra

面向 Ascend 集群的 Prefill、Decode、缓存和大规模专家并行。

[作者原文](https://arxiv.org/abs/2506.12708) · [大规模专家并行如何跨算力节点调度](industrial-cases.md#cn-case-cloudmatrix-ep320)

<a id="scale-huawei-epd-serve"></a>

### EPD-Serve 多模态推理

公开项目 · AI Infra

把视觉等模态编码、Prefill 和 Decode 解耦并分别调度。

[作者原文](https://arxiv.org/abs/2601.11590) · [多模态请求为什么要把编码、预填充和生成分别部署](industrial-cases.md#cn-case-epd-multimodal-stages)

## 哔哩哔哩

<a id="bilibili-search-recall"></a>

### B 站搜索推荐召回系统

公开项目 · 搜索与检索

公开工程实践介绍统一召回链路，覆盖文本、向量、多通道编排和索引更新。

[哔哩哔哩技术官方分享](https://www.bilibili.com/opus/1019556520899117064) · [B 站的搜索推荐多通道召回怎样统一编排](industrial-cases.md#bilibili-multichannel-recall)

<a id="bilibili-indextts"></a>

### IndexTTS 语音合成

公开项目 · 语音与音频

由 B 站人工智能平台部公开的零样本语音合成方向，研究语速、音长和情感控制。

[IndexTTS 官方代码](https://github.com/index-tts/index-tts) · [IndexTTS2 技术报告](https://arxiv.org/abs/2506.21619) · [语音合成如何把内容、音色、时长和情绪拆开](industrial-cases.md#cn-case-indextts-duration-emotion) · [运行 IndexTTS2 官方语音合成示例](open-source-labs.md#repro-indextts2-demo)

## 商汤

<a id="sensetime-sensenova-u1"></a>

### SenseNova-U1

公开项目 · 视觉与多模态

公开的原生多模态模型系列，将图像理解与图像生成放在一个统一架构内。

[SenseNova-U1 技术报告](https://arxiv.org/abs/2605.12500) · [商汤的 SenseNova-U1.5 技术公告](https://sensetime.com/en/news/sensenova-u1-5-20260917-1850)

<a id="sensetime-internimage"></a>

### InternImage

公开项目 · 视觉与多模态

校企联合视觉研究项目，以可变形卷积搭建可扩展的视觉骨干，覆盖分类、检测和分割。

[CVPR 2023 署名原文](https://arxiv.org/abs/2211.05778) · [OpenGVLab 项目仓库](https://github.com/OpenGVLab/InternImage)

<a id="sensetime-sensenova-si"></a>

### SenseNova-SI

公开项目 · 视觉与多模态

公开空间智能研究项目，面向视觉场景中的空间理解和推理，团队仓库提供模型与评测入口。

[OpenSenseNova 官方项目](https://github.com/OpenSenseNova/SenseNova-SI)

## 字节跳动

<a id="bytedance-seed"></a>

### Seed 基础模型团队

公开团队 · 基础模型

字节跳动的基础模型研究团队，公开语言、视觉、语音和推理方向的研究与模型。

[Seed 官方研究站](https://seed.bytedance.com/en/)

<a id="bytedance-douyin-search"></a>

### 抖音搜索排序

公开团队 · 搜索与检索

公开研究与技术履历可查的抖音搜索排序方向，涉及生成式检索与召回、排序统一建模。

[抖音搜索排序研究者公开主页](https://shikangwu.github.io/)

<a id="bytedance-monolith"></a>

### Monolith 实时推荐框架

公开项目 · AI Infra

面向稀疏、高动态特征的嵌入存储与在线训练，论文说明曾用于 BytePlus Recommend。

[字节跳动 Monolith 官方仓库](https://github.com/bytedance/monolith) · [Monolith 技术论文](https://arxiv.org/abs/2209.07663) · [推荐的实时反馈怎样更新大规模稀疏特征](industrial-cases.md#cn-case-monolith-real-time)

<a id="bytedance-rankmixer"></a>

### RankMixer 工业精排

公开项目 · 推荐

用特征 Token 组织异构输入，通过混合与逐 Token 变换扩展大规模排序模型。

[RankMixer 原论文](https://arxiv.org/abs/2507.15551) · [工业精排扩大容量后怎样保住算力效率](industrial-cases.md#cn-case-rankmixer-hardware)

<a id="bytedance-douyin-sequence"></a>

### 抖音万级行为序列建模（10K）

公开项目 · 推荐

研究抖音推荐如何端到端利用万级用户交互历史，同时控制训练和在线计算。

[Make It Long, Keep It Fast 原论文](https://arxiv.org/abs/2511.06077) · [抖音推荐怎样让万级行为历史进入排序](industrial-cases.md#douyin-long-sequence-cost)

<a id="bytedance-lemur"></a>

### LEMUR 多模态推荐

公开项目 · 推荐

联合训练原始视频图文内容编码与推荐模型，研究多模态信号怎样提升个性化推荐。

[LEMUR 原论文](https://arxiv.org/abs/2511.10962) · [如何把视频内容表征接入推荐链路](industrial-cases.md#cn-case-lemur-multimodal-retrieval)

<a id="bytedance-seed-asr"></a>

### Seed-ASR 语音识别

公开项目 · 语音与音频

大模型语音识别，公开的技术报告关注多样化语音、场景上下文及识别准确率。

[Seed-ASR 官方项目](https://bytedancespeech.github.io/seedasr_tech_report/) · [有产品名和方言时怎样评测语音识别](industrial-cases.md#cn-case-seed-asr-context)

<a id="bytedance-seed-coder"></a>

### Seed-Coder 代码模型

公开项目 · 基础模型

公开基础、指令和推理版本，技术报告讨论让代码模型参与构建训练数据。

[Seed-Coder 官方仓库](https://github.com/ByteDance-Seed/Seed-Coder) · [Seed-Coder 论文](https://arxiv.org/abs/2506.03524) · [用 Seed-Coder 8B 评测几道短函数题](open-source-labs.md#repro-seed-coder-func)

<a id="bytedance-seedance"></a>

### Seedance 视频生成

公开项目 · 视觉与多模态

面向文生视频和图生视频，公开技术报告覆盖视频数据、质量评估、后训练及加速。

[Seedance 官方发布](https://seed.bytedance.com/en/seedance) · [Seedance 1.0 技术报告](https://arxiv.org/abs/2506.09113)

<a id="bytedance-seed-prover"></a>

### Seed-Prover 自动定理证明

公开项目 · 基础模型

将语言模型的长程推理与形式化证明验证结合，用 Lean 检验生成的证明。

[Seed-Prover 官方仓库](https://github.com/ByteDance-Seed/Seed-Prover) · [Seed-Prover 技术报告](https://arxiv.org/abs/2507.23726)

<a id="scale-bytedance-ab"></a>

### 抖音集团在线实验平台

公开项目 · 增长与营销

支持产品实验、埋点和在线指标分析的实验基础设施。

[作者原文](https://developer.volcengine.com/articles/7430708452902567945) · [大规模在线实验平台怎样把计算口径和实验结论连起来](industrial-cases.md#cn-case-bytedance-metrics-latency)

## 宇树科技

<a id="unitree-sdk2"></a>

### Unitree SDK2

公开项目 · 机器人与自动驾驶

宇树机器人软件开发工具，公开基于 DDS 的通信、状态订阅和控制接口。

[Unitree SDK2 官方仓库](https://github.com/unitreerobotics/unitree_sdk2)

<a id="unitree-rl-lab"></a>

### Unitree RL Lab

公开项目 · 机器人与自动驾驶

基于 Isaac Lab 的机器人强化学习代码库，提供训练、回放与部署适配入口。

[Unitree RL Lab 官方仓库](https://github.com/unitreerobotics/unitree_rl_lab)

<a id="unitree-mujoco"></a>

### Unitree MuJoCo

公开项目 · 机器人与自动驾驶

用于机器人控制开发的仿真环境，通过 SDK2 通信方式对接仿真状态和控制节点。

[Unitree MuJoCo 官方仓库](https://github.com/unitreerobotics/unitree_mujoco) · [在本机 MuJoCo 起 Go2 仿真并读取状态](open-source-labs.md#lab-unitree-go2-mujoco)

## 小米

<a id="xiaomi-zipformer"></a>

### Zipformer

公开项目 · 语音与音频

采用多时间分辨率编码器与下采样的识别模型。ICLR 论文作者署名为小米，Icefall 提供公开训练配方。

[Zipformer ICLR 原论文](https://arxiv.org/abs/2310.11230) · [Icefall 开源训练配置](https://github.com/k2-fsa/icefall/tree/master/egs/librispeech/ASR/zipformer) · [Zipformer 的语音识别效率](industrial-cases.md#case-xiaomi-zipformer-asr) · [用 Zipformer 在 CPU 转写配套示例音频](open-source-labs.md#lab-zipformer-cpu-asr)

<a id="xiaomi-mimo-audio"></a>

### MiMo-Audio

公开项目 · 语音与音频

小米公开的音频语言模型，技术报告涵盖少样本音频任务、语音理解及生成。

[MiMo-Audio 官方仓库](https://github.com/XiaomiMiMo/MiMo-Audio) · [技术报告](https://arxiv.org/abs/2512.23808)

<a id="xiaomi-mimo-v2-flash"></a>

### MiMo-V2-Flash

公开项目 · 基础模型

面向推理、编码和智能体任务的语言模型，技术报告讨论混合滑窗注意力和多 token 预测。

[MiMo-V2-Flash 官方仓库](https://github.com/XiaomiMiMo/MiMo-V2-Flash) · [技术报告](https://arxiv.org/abs/2601.02780)

<a id="xiaomi-robotics-0"></a>

### Xiaomi-Robotics-0

公开项目 · 机器人与自动驾驶

公开的机器人视觉语言动作模型，研究如何在实际执行中连接视觉观察、语言任务和动作生成。

[小米机器人研究官方项目](https://robotics.xiaomi.com/xiaomi-robotics-0.html) · [Xiaomi-Robotics-0 技术报告](https://arxiv.org/abs/2602.12684)

<a id="xiaomi-unidrivevla"></a>

### UniDriveVLA

公开项目 · 机器人与自动驾驶

将视觉语言理解、感知与规划连接为自动驾驶研究模型，开放代码和评测入口。

[UniDriveVLA 官方仓库](https://github.com/xiaomi-research/UniDriveVLA) · [UniDriveVLA 论文](https://arxiv.org/abs/2604.02190)

## 小红书

<a id="rednote-hi-lab"></a>

### 小红书 hi lab

研究实验室 · 基础模型

小红书公开基础模型研发团队，论文作者可见该实验室机构署名。

[红薯 hi lab 开源组织](https://github.com/rednote-hilab) · [Multimodal OCR 作者及机构署名](https://arxiv.org/html/2603.13032)

<a id="rednote-qilin"></a>

### Qilin 多模态搜索数据

公开项目 · 搜索与检索

小红书与清华大学合作整理多模态搜索和推荐会话数据，支持图文与视频检索研究。

[Qilin 原论文及作者单位](https://arxiv.org/html/2503.00501) · [怎样评测图文笔记的多模态检索](industrial-cases.md#cn-case-qilin-multimodal-search)

<a id="rednote-notellm"></a>

### NoteLLM 笔记召回

公开项目 · 推荐

使用语言模型对笔记进行可检索表示学习，研究大模型怎样融入已有笔记召回流程。

[ACM Web Conference NoteLLM 论文](https://doi.org/10.1145/3589335.3648314) · [NoteLLM 作者与技术原文](https://arxiv.org/html/2403.01744) · [用大模型文本表示召回小红书相似笔记](industrial-cases.md#cn-case-note-semantic-id)

<a id="rednote-qp-onemodel"></a>

### QP-OneModel 查询理解

公开项目 · 搜索与检索

使用统一生成式架构处理多个查询理解目标，为搜索改写、意图识别和排序提供语义信息。

[QP-OneModel 原论文](https://arxiv.org/abs/2602.09901) · [内容社区如何把多项查询理解任务放进一套模型](industrial-cases.md#cn-case-rednote-query-tasks)

<a id="rednote-onemodel"></a>

### OneModel 多场景统一精排

公开项目 · 推荐

联合使用内容推荐、广告和商家服务交互历史，进行跨场景的多目标排序。

[OneModel 技术报告](https://arxiv.org/abs/2608.18606) · [小红书如何在一个排序模型中处理内容、广告和商家服务](industrial-cases.md#rednote-onemodel-streams)

<a id="rednote-redone"></a>

### RedOne 社区域后训练

公开项目 · 基础模型

研究社区问答、搜索和内容理解中的领域后训练，公开数据构建、对齐和评测方法。

[ACL Industry Track RedOne 2.0](https://aclanthology.org/2026.acl-industry.90/)

## 快手

<a id="kuaishou-onerec"></a>

### OneRec 生成式推荐

公开项目 · 推荐

将候选召回和排序统一为序列生成，探索端到端优化和与线上策略的衔接。

[快手 OneRec 技术报告](https://arxiv.org/abs/2506.13695) · [OpenOneRec 官方开源项目](https://github.com/Kuaishou-OneRec/OpenOneRec) · [短视频推荐为什么用生成式模型合并多个阶段](industrial-cases.md#cn-case-onerec-session)

<a id="kuaishou-kuaiformer"></a>

### KuaiFormer 多兴趣召回

公开项目 · 推荐

用 Transformer 预测用户下一步动作，结合近期行为和多种兴趣表示做候选召回。

[KuaiFormer 原论文](https://arxiv.org/abs/2411.10057) · [快手短视频用下一步行为预测做多兴趣召回](industrial-cases.md#kuaishou-kuaiformer-retrieval)

<a id="kuaishou-kuaisar"></a>

### KuaiSAR 搜索与推荐数据

公开项目 · 搜索与检索

从快手短视频产品整理同一用户在搜索和推荐间的行为日志，用于研究不同入口的兴趣迁移。

[KuaiSAR 作者项目主页](https://kuaisar.github.io/) · [KuaiSAR 论文](https://arxiv.org/abs/2306.07705) · [搜索和推荐数据怎样串起会话行为](industrial-cases.md#cn-case-kuaisar-cross-behavior)

<a id="kuaishou-kuairec"></a>

### KuaiRec 高覆盖推荐数据

公开项目 · 推荐

快手与高校合作整理高覆盖度用户—短视频交互数据，用于分析观测缺失对离线评估的影响。

[KuaiRec 作者官方代码与数据索引](https://github.com/chongminggao/KuaiRec) · [KuaiRec 论文](https://arxiv.org/abs/2202.10842) · [用 KuaiRec 比较热门基线与随机召回](open-source-labs.md#repro-kuairec-offline)

<a id="kuaishou-recflow"></a>

### RecFlow 推荐全链路数据

公开项目 · 推荐

公开工业推荐各流转阶段的数据，用于比较不同训练环节与最终推荐表现。

[RecFlow 原论文](https://arxiv.org/abs/2410.20868) · [用推荐全链路候选观察召回与曝光差异](industrial-cases.md#cn-case-recflow-phase-data)

<a id="kuaishou-oneloc"></a>

### OneLoc 本地生活推荐

公开项目 · 推荐

将地理邻近、行为序列和候选商家位置放入生成式推荐，针对本地生活场景设计。

[OneLoc 原论文](https://arxiv.org/abs/2508.14646) · [本地生活推荐如何接入位置和兴趣](industrial-cases.md#cn-case-oneloc-location)

<a id="kuaishou-kling"></a>

### 可灵 AI

公开项目 · 视觉与多模态

快手发布的视觉生成产品与模型，支持图像、视频生成及多镜头创作。

[可灵 AI 官方站](https://klingai.com/) · [快手发布可灵 3.0](https://ir.kuaishou.com/news-releases/news-release-details/kling-ai-launches-30-model-ushering-era-where-everyone-can-be)

<a id="kuaishou-kat"></a>

### KAT-Coder 代码智能体

公开项目 · 智能体与客服

研究软件工程任务中的代码修改、工具调用与编程智能体，公开技术报告及应用信息。

[KwaiPilot KAT-Coder 官方仓库](https://github.com/Kwaipilot/KAT-Coder) · [KAT-Coder-V2 技术报告](https://arxiv.org/abs/2603.27703)

## 携程集团

<a id="commerce-trip-tripgenie"></a>

### Trip.com TripGenie 旅行助手

公开项目 · 智能体与客服

Trip.com 面向用户的旅行规划与问答项目，官方公开资料提供行程生成、推荐和服务交互的产品入口。

[Trip.com 产品发布](https://www.trip.com/newsroom/introducing-tripgenie-groundbreaking-ai-travel-assistant/) · [TripGenie 官方产品入口](https://www.trip.com/tripgenie/)

<a id="commerce-trip-apollo"></a>

### 携程起源的 Apollo 配置中心

公开项目 · AI Infra

Apollo 由携程发起，面向分布式应用统一管理和发布配置，可用于在线服务的环境隔离、灰度及回滚设计。

[Apollo 官方仓库](https://github.com/apolloconfig/apollo) · [Apollo 官方文档](https://www.apolloconfig.com/)

## 智元机器人

<a id="agibot-world"></a>

### AgiBot World

公开项目 · 机器人与自动驾驶

面向具身操作学习的开放数据项目。公开真实机器人操作片段、任务和数据格式。

[AgiBot World 官方项目站点](https://agibot-world.com/) · [AgiBot 研究主页](https://www.agibot.com/research) · [AgiBot World 真实操作数据如何支撑策略学习](industrial-cases.md#case-agibot-data-policies)

<a id="agibot-genie-envisioner"></a>

### Genie Envisioner

公开项目 · 机器人与自动驾驶

智元的机器人世界模型项目，连接视频预测与动作建模，用于探索动作条件下的场景演化。

[Genie Envisioner 官方项目页](https://genie-envisioner.github.io/) · [Genie-Envisioner-V1 仓库](https://github.com/AgibotTech/Genie-Envisioner-V1)

<a id="agibot-go1"></a>

### Genie Operator-1

公开项目 · 机器人与自动驾驶

机器人操作模型，与 AgiBot World 数据体系配套。官方模型卡列出预训练权重、运行环境和任务接口。

[GO-1 公开模型卡](https://huggingface.co/agibot-world/GO-1)

## 智谱

<a id="zhipu-glm5"></a>

### GLM-5

公开项目 · 基础模型

面向软件工程和长任务智能体的大语言模型。官方公开权重、部署配置与代码和智能体评测。

[GLM-5 官方仓库](https://github.com/zai-org/GLM-5) · [GLM-5 技术报告](https://arxiv.org/abs/2602.15763)

<a id="zhipu-cogvideox"></a>

### CogVideoX

公开项目 · 视觉与多模态

文本驱动视频生成模型，使用面向视频的 VAE 压缩时空数据，再在隐空间用专家 Transformer 做扩散生成。

[CogVideo 官方仓库](https://github.com/zai-org/CogVideo) · [CogVideoX 原论文](https://arxiv.org/abs/2408.06072) · [CogVideoX 的文本到视频生成](industrial-cases.md#case-zhipu-cogvideox-video)

<a id="zhipu-open-autoglm"></a>

### Open-AutoGLM

公开项目 · 智能体与客服

公开手机界面操作智能体代码，用屏幕观察和动作序列连接视觉语言模型与 Android 设备。

[Open-AutoGLM 官方仓库](https://github.com/zai-org/Open-AutoGLM)

<a id="zhipu-glm-asr"></a>

### GLM-ASR-Nano

公开项目 · 语音与音频

开源语音转写模型，模型卡记录接入方式、支持语言和针对语音识别的模型说明。

[GLM-ASR-Nano 官方模型卡](https://huggingface.co/zai-org/GLM-ASR-Nano-2512)

## 月之暗面

<a id="moonshot-kimi-k2"></a>

### Kimi K2

公开项目 · 智能体与客服

开源 MoE 模型。项目公开工具调用和智能体任务方面的训练、评测以及部署建议。

[Kimi K2 官方仓库](https://github.com/MoonshotAI/Kimi-K2) · [Kimi K2 技术报告](https://arxiv.org/abs/2507.20534)

<a id="moonshot-kimi-k25"></a>

### Kimi K2.5

公开项目 · 智能体与客服

公开视觉智能体模型，支持视觉输入、编码和长任务工作流，技术报告另介绍并行智能体任务。

[Kimi K2.5 官方仓库](https://github.com/MoonshotAI/Kimi-K2.5) · [Kimi K2.5 技术报告](https://arxiv.org/abs/2602.02276) · [Kimi K2.5 的并行研究任务调度](industrial-cases.md#case-kimi-parallel-research)

<a id="moonshot-kimi-linear"></a>

### Kimi Linear

公开项目 · AI Infra

混合线性注意力与常规注意力的架构研究，可对照序列长度、缓存开销和长上下文质量。

[Kimi Linear 官方仓库](https://github.com/MoonshotAI/Kimi-Linear)

<a id="moonshot-kimi-audio"></a>

### Kimi-Audio

公开项目 · 语音与音频

音频理解、生成和对话模型。技术报告涵盖音频分词、生成模型训练与多项音频任务评估。

[Kimi-Audio 官方仓库](https://github.com/MoonshotAI/Kimi-Audio) · [Kimi-Audio 技术报告](https://arxiv.org/abs/2504.18425)

## 滴滴

<a id="didi-dispatch"></a>

### 网约车派单强化学习

公开项目 · 机器学习

用强化学习估计司机后续接单价值，在网约车派单中权衡即时收益和未来供给。

[INFORMS 滴滴派单论文](https://doi.org/10.1287/inte.2020.1047) · [派单如何兼顾眼前匹配与未来运力](industrial-cases.md#cn-case-didi-reinforcement-dispatch)

<a id="didi-profillm"></a>

### ProfiLLM 出行画像

公开项目 · 智能体与客服

将用户轨迹提炼为可解释的出行偏好，用下游调度效果筛选画像并更新策略。

[滴滴与港科大（广州）作者项目](https://profillm.github.io/) · [滴滴如何用下游实验验证用户画像对派单的价值](industrial-cases.md#didi-profillm-reward-validation)

## 百度

<a id="commerce-baidu-search"></a>

### 百度搜索科学团队

公开团队 · 搜索与检索

公开研究覆盖网页检索、学习排序、偏差校正、问答及搜索数据集。团队论文记录预训练检索模型如何适配大规模搜索。

[百度搜索科学主页](https://searchscience.baidu.com/) · [网页排序论文](https://arxiv.org/abs/2105.11108) · [预训练语义模型在网页搜索的召回与排序](industrial-cases.md#commerce-case-websearch)

<a id="commerce-baidu-rocketqa"></a>

### 百度 RocketQA 密集检索

公开项目 · 搜索与检索

通过跨批次负例、去噪难负例和数据增强改善开放域问答中的段落检索。公开了系列模型与使用示例。

[RocketQA 官方仓库](https://github.com/PaddlePaddle/RocketQA) · [RocketQA 原论文](https://arxiv.org/abs/2010.08191) · [密集检索如何减少训练时假负例](industrial-cases.md#cn-case-rocketqa-train) · [RocketQA 小语料召回对照](open-source-labs.md#commerce-lab-rocketqa)

<a id="commerce-baidu-ultr"></a>

### 百度 ULTR 无偏学习排序数据集

公开项目 · 搜索与检索

从百度搜索的点击与展示日志构建公开排序研究数据，用于研究位置偏差与无偏学习排序。

[百度搜索科学数据页](https://searchscience.baidu.com/dataset.html) · [Baidu-ULTR 论文](https://arxiv.org/abs/2207.03051) · [用真实点击日志研究搜索排序的曝光偏差](industrial-cases.md#cn-case-baidu-click-bias)

<a id="commerce-baidu-mobius"></a>

### 百度凤巢 MOBIUS 搜索广告召回

公开项目 · 广告

围绕搜索词与广告的候选匹配，把历史用户交互与神经候选检索用于搜索广告召回。

[MOBIUS 论文](https://arxiv.org/abs/2409.03449) · [搜索广告召回怎样结合相关性和点击信号](industrial-cases.md#commerce-case-mobius)

<a id="commerce-baidu-ernie"></a>

### 百度 ERNIE 大模型研发

公开团队 · 基础模型

公开 ERNIE 4.5 系列权重和 ERNIEKit 开发工具。项目说明涵盖模型选型、推理、微调和部署。

[ERNIE 与 ERNIEKit 官方仓库](https://github.com/PaddlePaddle/ERNIE) · [文本和图像共享专家时怎样支撑多模态基础模型](industrial-cases.md#cn-case-ernie-heterogeneous-moe)

<a id="commerce-baidu-ocr"></a>

### 百度飞桨 PaddleOCR

公开项目 · 视觉与多模态

开源文字识别与文档解析项目，提供 OCR、文档结构化与多语言模型，适合验证复杂页面的提取质量。

[PaddleOCR 官方仓库](https://github.com/PaddlePaddle/PaddleOCR) · [PaddleOCR 3.0 技术报告](https://arxiv.org/abs/2507.05595) · [文档 OCR 怎样同时处理版面、表格和阅读顺序](industrial-cases.md#cn-case-paddle-layout-parsing) · [PaddleOCR 文档预处理对照](open-source-labs.md#commerce-lab-paddleocr)

<a id="commerce-baidu-speech"></a>

### 百度飞桨 PaddleSpeech

公开项目 · 语音与音频

开源语音识别、语音合成及相关流水线，提供预训练模型和训练推理示例。

[PaddleSpeech 官方仓库](https://github.com/PaddlePaddle/PaddleSpeech)

<a id="commerce-baidu-paddlerec"></a>

### 百度飞桨 PaddleRec

公开项目 · 推荐

提供推荐和点击率预估模型及示例，适合在相同数据上比较基础模型、特征交互和序列建模。

[PaddleRec 官方仓库](https://github.com/PaddlePaddle/PaddleRec) · [DeepFM 检查稀疏字段对广告 CTR 建模的贡献](open-source-labs.md#lab-applied-paddlerec-deepfm-fields)

## 知乎

<a id="zhihu-feed"></a>

### 知乎首页推荐与排序

公开项目 · 推荐

历史公开技术分享介绍知乎首页多阶段推荐、信息流排序和统一推荐架构。

[知乎首页推荐团队负责人公开讲座](https://ai2018.csdn.net/m/topic/ai_nextcon2018/guest?id=6950&language=ch&mid=1664) · [知乎推荐系统实践与重构演讲](https://time.geekbang.org/dailylesson/detail/100022913)

## 科大讯飞

<a id="iflytek-spark-audio"></a>

### 讯飞 Spark-Audio

公开项目 · 语音与音频

将多语言识别、语音翻译与音频理解统一到语音输入、文本输出的基础模型。

[科大讯飞研究院技术页](https://iflytekresearch.iflytek.com/technology/model_54LEIhi6ous7HS7MWk) · [Spark-Audio 1.0 技术报告与团队署名](https://arxiv.org/html/2610.31292v1)

<a id="iflytek-spark-api"></a>

### 星火认知大模型 API

公开项目 · 基础模型

讯飞面向开发者的大模型接口。官方文档说明模型接入、请求响应和应用鉴权方式。

[讯飞开放平台星火文档](https://www.xfyun.cn/doc/spark/Web.html)

## 网易

<a id="netease-fuxi"></a>

### 网易伏羲实验室

研究实验室 · 机器学习

关注游戏 AI、强化学习和虚拟人，公开游戏智能体、决策算法与仿真平台成果。

[网易伏羲实验室官方站](https://fuxi.netease.com/laboratory) · [网易伏羲强化学习团队论文](https://neteasefuxirl.github.io/publications/)

<a id="netease-melo"></a>

### 网易云音乐 Melo

公开项目 · 智能体与客服

用大模型编排音乐检索、目录和偏好工具，控制候选筛选和工具失效后的重试。

[Melo 生产系统报告](https://arxiv.org/abs/2607.23718) · [网易云音乐如何给音乐推荐智能体增加故障恢复](industrial-cases.md#netease-melo-tool-recovery)

<a id="netease-youdao-ziyue"></a>

### 网易有道子曰教育模型

公开项目 · 基础模型

面向中文教育场景，其中 Confucius3-Math 报告聚焦中小学数学推理。

[网易有道官网](https://www.youdao.com/) · [Confucius3-Math 原论文](https://arxiv.org/abs/2506.18330)

## 美团

<a id="commerce-mei-coarse"></a>

### 美团搜索粗排实践

公开项目 · 搜索与检索

美团技术团队记录搜索粗排从简单模型到向量检索、交叉特征和端到端模型的演进，涵盖线上性能与效果的取舍。

[美团搜索粗排官方技术文](https://tech.meituan.com/2022/08/11/Coarse-Ranking-Exploration-Practice.html) · [美团搜索粗排如何在候选数和延迟间取舍](industrial-cases.md#cn-case-meituan-coarse-search)

<a id="commerce-mei-mtgr"></a>

### 美团外卖 MTGR 生成式推荐

公开项目 · 推荐

面向美团外卖首页排序的生成式推荐框架，公开文章说明行为序列、计算规模与工程落地。

[美团 MTGR 落地实践](https://tech.meituan.com/2025/05/19/Meituan-Generative-Recommendation.html) · [MTGR 论文](https://arxiv.org/abs/2505.18654) · [外卖首页从深度排序转到生成式推荐](industrial-cases.md#commerce-case-mtgr)

<a id="commerce-mei-mtfm"></a>

### 美团外卖 MTFM 推荐基座

公开项目 · 推荐

美团统一推荐基座在外卖多业务场景的落地工作。可以对照同一基础模型如何扩展到不同任务及数据分布。

[美团 MTFM 落地实践](https://tech.meituan.com/2026/09/22/Meituan-Foundation-Model-for-Recommendation.html) · [MTFM 论文](https://arxiv.org/abs/2602.11235) · [外卖推荐怎样共享基础表征给多个场景](industrial-cases.md#cn-case-meituan-foundation-recommendation)

<a id="commerce-mei-longcat"></a>

### 美团 LongCat 大模型团队

公开团队 · 基础模型

公开基础模型、推理、多模态模型和评测集。团队开源站可核对各模型报告和可用权重。

[美团 LongCat 开源组织](https://github.com/meituan-longcat) · [LongCat-Flash 技术报告](https://arxiv.org/abs/2509.01322)

<a id="commerce-mei-deepresearch"></a>

### LongCat-DeepResearch 深度搜索

公开项目 · 智能体与客服

面向深度研究任务的搜索智能体项目，公开模型和评测资料，覆盖多轮搜索与资料综合。

[LongCat-DeepResearch 项目站](https://meituan-longcat.github.io/LongCat-DeepResearch/) · [LongCat-DeepResearch 技术报告](https://arxiv.org/abs/2609.36071) · [深度搜索智能体怎样拆分检索与写报告的预算](industrial-cases.md#cn-case-longcat-research)

<a id="commerce-mei-uditsr"></a>

### 美团 UDITSR 搜索推荐联合建模

公开项目 · 推荐

联合学习搜索和推荐中的两类用户意图，用查询信号和推荐交互互补。该研究由美团和高校、科研院所共同完成。

[美团 KDD 2024 技术解读](https://tech.meituan.com/2024/07/26/KDD-2024.html) · [UDITSR 论文](https://arxiv.org/abs/2407.00912) · [搜索和推荐共用交互数据时怎样降低场景干扰](industrial-cases.md#cn-case-meituan-search-recommendation-transfer)

<a id="commerce-mei-state"></a>

### 美团 STATE 在线实验估计

公开项目 · 增长与营销

美团与南京大学合作研究重尾指标下的平均处理效应估计，用于减少在线对照实验中的方差。

[美团 KDD 2024 技术解读](https://tech.meituan.com/2024/07/26/KDD-2024.html) · [STATE 论文](https://arxiv.org/abs/2407.16337) · [重尾指标下的增长实验和方差缩减](industrial-cases.md#commerce-case-state)

<a id="scale-mei-online-coupons"></a>

### 美团单车在线发券

公开项目 · 增长与营销

联合转化预测、券面额优化和预算反馈控制。

[作者原文](https://arxiv.org/abs/2406.05987) · [单车会员券怎样在预算约束下实时分配](industrial-cases.md#cn-case-meituan-coupon-budget)

<a id="scale-mei-mt-lift"></a>

### MT-LIFT 增量营销数据

公开项目 · 增长与营销

研究者公开的美团生产增长数据，用于 Uplift 评测。

[作者原文](https://mtdjdsp.github.io/MT-LIFT/) · [效果营销为什么要以增量而非转化概率评估](industrial-cases.md#cn-case-mt-lift-uplift-benchmark)

<a id="scale-mei-eta"></a>

### 美团外卖预估送达时间

公开项目 · 机器学习

以配送各阶段耗时和实时状态形成预计送达时间。

[作者原文](https://www.meituan.com/news/NN250825131002446) · [为什么外卖 ETA 不能只预测骑手行驶时间](industrial-cases.md#cn-case-meituan-delivery-eta)

<a id="scale-mei-keeta-rsi"></a>

### Keeta 客服模型 RSI

公开项目 · 智能体与客服

使用实际服务会话定位错误并构造受验证的改进反馈。

[作者原文](https://tech.meituan.com/2026/11/26/Agent-RSI-practice-in-meituan.html) · [客服 Agent 怎么只修正会话里最早的错误](industrial-cases.md#cn-case-keeta-rsi-first-failure)

<a id="scale-mei-wowservice"></a>

### LongCat Interaction WOWService

公开项目 · 智能体与客服

面向多种客服场景的交互模型、持续训练与多智能体协作。

[作者原文](https://tech.meituan.com/2025/11/21/LongCat-Interaction-WOWService.html) · [客服多场景的主子智能体如何协作](industrial-cases.md#cn-case-wowservice-multi-agent)

<a id="scale-mei-search-3"></a>

### 美团搜索 3.0

公开项目 · 搜索与检索

将大语言模型语义表征融入搜索排序。

[作者原文](https://tech.meituan.com/2026/08/20/01-meituan-Query-3.0.html) · [大模型产生的语义表征怎样送入本地生活搜索排序](industrial-cases.md#cn-case-meituan-llm-ranker)

<a id="scale-mei-zeus"></a>

### 风控规则引擎 Zeus

公开项目 · 风控

用规则运行管线和性能治理支持风控策略迭代。

[作者原文](https://tech.meituan.com/2020/05/14/Meituan-Security-Zeus.html) · [模型评分和业务规则如何一起做风控决策](industrial-cases.md#cn-case-zeus-feature-rule-boundary)

## 腾讯

<a id="tencent-ai-lab"></a>

### 腾讯 AI Lab

研究实验室 · 机器学习

公开论文与研究项目涉及机器学习、自然语言处理、视觉和语音。按公开研究署名收录。

[腾讯 AI Lab 官方站](https://ailab.tencent.com/)

<a id="tencent-ads-ml"></a>

### 腾讯广告算法

公开团队 · 广告

研究广告排序、点击与转化预测及多场景推荐，行业论文与竞赛报告有腾讯广告署名。

[腾讯广告官网](https://e.qq.com/ads/) · [腾讯广告算法大赛官方报告](https://arxiv.org/html/2604.04976)

<a id="tencent-pcg-ple"></a>

### 腾讯 PCG 多任务推荐 PLE

公开项目 · 推荐

腾讯内容平台的多任务排序研究，分别组织任务专用专家和共享专家，缓解任务间负迁移。

[ACM RecSys PLE 会议信息](https://recsys.acm.org/recsys20/session-4/) · [PLE 论文](https://doi.org/10.1145/3383313.3412236) · [腾讯内容推荐中怎样缓解观看次数和时长的目标冲突](industrial-cases.md#tencent-ple-task-conflict)

<a id="tencent-lfm4ads"></a>

### LFM4Ads 广告基础模型

公开项目 · 广告

用广告预训练模型生成用户、广告及交互表征，并在下游广告排序中按场景迁移。

[LFM4Ads 原论文](https://arxiv.org/abs/2508.14948) · [腾讯广告怎样跨场景迁移预训练表征](industrial-cases.md#tencent-lfm-cross-surface)

<a id="tencent-taac"></a>

### 腾讯广告算法大赛 TencentGR

公开项目 · 广告

使用匿名化腾讯广告日志构建多模态推荐数据集，含曝光、点击和转化等事件。

[腾讯广告算法大赛官方基线](https://github.com/TencentAdvertisingAlgorithmCompetition/baseline_2025) · [TencentGR 竞赛技术报告](https://arxiv.org/abs/2604.04976)

<a id="tencent-wechat-vision"></a>

### 微信视觉

公开团队 · 视觉与多模态

微信视觉公开发布面向图像、视频和文本的表征、理解与感知模型。

[微信视觉公开项目署名](https://tencent.github.io/WeMM-Embedding/)

<a id="tencent-wemm"></a>

### WeMM-Embedding 多模态检索

公开项目 · 搜索与检索

将图像、视频和文本编码为同一空间的向量，支持跨模态相似度计算和检索。

[微信视觉 WeMM-Embedding 官方项目](https://github.com/Tencent/WeMM-Embedding) · [WeMM-Embedding 技术报告](https://arxiv.org/abs/2608.24053) · [用 WeMM-Embedding-2B 跑图文相似度检索](open-source-labs.md#repro-wemm-retrieval)

<a id="tencent-hunyuan"></a>

### 腾讯混元

公开团队 · 基础模型

研究和发布语言、视觉、多模态和生成式基础模型，公开模型与技术报告。

[腾讯混元官网](https://hunyuan.tencent.com/) · [腾讯混元开源组织](https://github.com/Tencent-Hunyuan)

<a id="tencent-hunyuan-ocr"></a>

### HunyuanOCR

公开项目 · 视觉与多模态

将文字检测、转录、文档解析和键值抽取整合到视觉语言模型。

[HunyuanOCR 官方仓库](https://github.com/Tencent-Hunyuan/HunyuanOCR) · [HunyuanOCR 技术报告](https://arxiv.org/abs/2511.19575) · [轻量 OCR 专用视觉模型怎样兼顾任务覆盖](industrial-cases.md#cn-case-hunyuan-ocr-vlm) · [运行 HunyuanOCR-1.5 单页文档解析](open-source-labs.md#repro-hunyuan-ocr-doc)

<a id="tencent-hunyuan3d"></a>

### Hunyuan3D 2.0

公开项目 · 视觉与多模态

用扩散模型生成网格形状与纹理，关注高分辨率三维内容生成。

[Hunyuan3D 2.0 官方仓库](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) · [Hunyuan3D 2.0 技术报告](https://arxiv.org/abs/2501.12202)

<a id="scale-tencent-wechat-related"></a>

### 微信看一看实时相关推荐

公开项目 · 推荐

从当前文章和实时行为出发召回相关文章。

[作者原文](https://developer.cloud.tencent.com/article/1810879) · [文章的实时相关推荐怎样用当前阅读内容](industrial-cases.md#cn-case-wechat-related-content)

## 蚂蚁集团

<a id="commerce-ant-inclusion"></a>

### inclusionAI 开放模型与智能体团队

公开团队 · 基础模型

蚂蚁开源组织发布百灵系列、推理模型、智能体工具和技术报告。具体研究可从各项目公开的作者及公司署名核对。

[inclusionAI 官方组织](https://github.com/inclusionAI) · [Ling 官方模型仓库](https://github.com/inclusionAI/Ling)

<a id="commerce-ant-aworld"></a>

### AWorld 智能体框架

公开项目 · 智能体与客服

提供智能体执行、工具调用与评测能力。适合研究同一任务如何在不同推理后端和工具组合上复用。

[AWorld 官方仓库](https://github.com/inclusionAI/AWorld) · [AWorld 论文](https://arxiv.org/abs/2508.09889)

<a id="commerce-ant-asearcher"></a>

### ASearcher 搜索智能体

公开项目 · 智能体与客服

围绕搜索智能体的训练与评估，提供公开研究材料。可观察检索工具调用、长程搜索与结果质量如何共同考量。

[ASearcher 官方仓库](https://github.com/inclusionAI/ASearcher) · [ASearcher 论文](https://arxiv.org/abs/2508.07976) · [浏览器型搜索智能体如何用多步工具调用获得证据](industrial-cases.md#cn-case-asearcher-tool-trace)

<a id="commerce-ant-llada"></a>

### LLaDA2.X 扩散语言模型

公开项目 · 基础模型

蚂蚁 inclusionAI 的扩散语言模型系列，提供技术报告、权重或演示入口。可以比较迭代式去噪生成与自回归生成的成本和质量。

[LLaDA2.X 官方仓库](https://github.com/inclusionAI/LLaDA2.X) · [LLaDA 2.1 论文](https://arxiv.org/abs/2602.08676)

<a id="commerce-ant-gem"></a>

### 支付宝 GEM 异质图风控

公开项目 · 风控

基于账号与设备等多类交互关系建模，研究如何识别支付宝恶意账号与共享行为模式。

[GEM 原论文](https://arxiv.org/abs/2002.12307) · [用账号和设备关系识别恶意账号](industrial-cases.md#commerce-case-gem)

<a id="commerce-ant-scql"></a>

### 隐语 SCQL 多方协作查询

公开项目 · AI Infra

隐语项目的安全协作查询系统，以 SQL 接口表达多方查询并根据配置控制结果可见范围。

[SCQL 官方仓库](https://github.com/secretflow/scql) · [隐语官方组织](https://github.com/secretflow) · [SCQL 多方 SQL 小样例](open-source-labs.md#commerce-lab-scql)

<a id="commerce-ant-agl"></a>

### 蚂蚁 AGL 工业图学习

公开项目 · AI Infra

开源图学习方案，覆盖图样本处理及图神经网络训练。可借此研究数据结构和采样流程如何接上训练。

[Ant Graph Learning 官方仓库](https://github.com/TuGraph-family/TuGraph-AntGraphLearning)

<a id="commerce-ant-openspg"></a>

### OpenSPG 与 KAG 知识增强

公开项目 · RAG 与知识库

蚂蚁集团与 OpenKG 合作开源的可编程知识图谱引擎。KAG 在此基础上组织知识建模及检索推理。

[OpenSPG 官方仓库](https://github.com/OpenSPG/openspg) · [KAG 官方仓库](https://github.com/OpenSPG/KAG) · [结构化业务知识怎样和生成式问答结合](industrial-cases.md#cn-case-openspg-kag-logic)

<a id="scale-ant-antprophet"></a>

### 支付宝 AntProphet 客服意图预测

公开项目 · 智能体与客服

从访问轨迹和上下文预判客户常见意图，接入支付宝客服。

[作者原文](https://www.ijcai.org/proceedings/2019/935) · [支付宝客服怎样根据入口轨迹猜测下一问](industrial-cases.md#cn-case-ant-prophet-service-journey)

<a id="scale-ant-graphfas"></a>

### GraphFAS 交易图特征工程

公开项目 · 风控

从工业交易网络自动生成并筛选图特征的分布式系统。

[作者原文](https://arxiv.org/abs/2609.08970) · [交易图风控如何在大规模候选特征里自动筛选](industrial-cases.md#cn-case-ant-graph-feature-selection)

## 阿里巴巴

<a id="commerce-ali-qwen"></a>

### 通义千问团队

公开团队 · 基础模型

发布千问开放权重模型与技术报告，覆盖稠密和混合专家模型及下游推理。公开报告可核对团队署名、训练阶段和评测设置。

[Qwen3 官方仓库](https://github.com/QwenLM/Qwen3) · [Qwen3 技术报告](https://arxiv.org/abs/2505.09388)

<a id="commerce-ali-tsgr"></a>

### 淘宝搜索 TSGR 生成式召回

公开项目 · 搜索与检索

围绕淘宝商品搜索的生成式召回。论文解释查询到商品表示的生成式检索及其与已有检索系统的配合。

[TSGR 论文](https://arxiv.org/abs/2607.18796) · [电商生成式召回如何返回合法商品候选](industrial-cases.md#cn-case-taobao-generative-search)

<a id="commerce-ali-din"></a>

### 阿里展示广告 DIN 兴趣建模

公开项目 · 广告

根据候选广告激活用户历史中相关行为，形成候选感知的兴趣表示并预测点击率。原论文记录阿里展示广告应用。

[DIN 论文](https://arxiv.org/abs/1706.06978) · [展示广告如何匹配用户兴趣](industrial-cases.md#commerce-case-din) · [用 PaddleRec DIN 样例检查历史序列掩码](open-source-labs.md#lab-applied-paddlerec-din-history-mask)

<a id="commerce-ali-sim"></a>

### 阿里展示广告 SIM 长序列兴趣

公开项目 · 广告

使用检索机制从长期行为序列中筛选与候选广告相关的行为，再交给更精细的兴趣模型。

[SIM 论文](https://arxiv.org/abs/2006.05639) · [长期行为序列中的广告点击预测](industrial-cases.md#commerce-case-sim)

<a id="commerce-ali-esmm"></a>

### ESMM 点击后转化率建模

公开项目 · 广告

以整个曝光空间联合学习点击率和点击后转化链路，研究样本选择偏差与稀疏转化标签。

[ESMM 论文](https://arxiv.org/abs/1804.07931) · [让低频转化学习覆盖整个曝光空间](industrial-cases.md#cn-case-esmm-joint) · [从 PaddleRec ESMM 检查点击与转化概率约束](open-source-labs.md#lab-applied-paddlerec-esmm-probability)

<a id="commerce-ali-mind"></a>

### 天猫 MIND 多兴趣召回

公开项目 · 推荐

用动态路由把历史行为概括为多个兴趣向量，再用多个兴趣检索候选商品，覆盖单兴趣召回容易遗漏的偏好。

[MIND 论文](https://arxiv.org/abs/1904.08030) · [用多个向量呈现一个人的不同购物兴趣](industrial-cases.md#cn-case-mind-multi-interest)

<a id="commerce-ali-bst"></a>

### 阿里电商推荐 BST 序列排序

公开项目 · 推荐

在电商推荐排序中用 Transformer 建模行为序列与商品之间的联系。可与基于池化兴趣表示的排序对照。

[BST 论文](https://arxiv.org/abs/1905.06874) · [商品排序怎么用注意力读用户行为序列](industrial-cases.md#cn-case-bst-attention)

<a id="commerce-ali-easyrec"></a>

### 阿里云 PAI EasyRec 推荐框架

公开项目 · AI Infra

面向推荐检索与排序的开源训练框架，提供数据输入、特征表达、模型配置、训练和导出示例。

[阿里巴巴 EasyRec 仓库](https://github.com/alibaba/EasyRec) · [EasyRec 本地点击率样例](open-source-labs.md#commerce-lab-easyrec)

<a id="commerce-ali-xiyan"></a>

### 阿里析言 XiYan-SQL

公开项目 · 智能体与客服

面向自然语言到 SQL 的开源项目。论文使用多个生成器提高候选多样性，再用修复与选择模块处理候选。

[开源实现](https://github.com/XGenerationLab/XiYan-SQL) · [XiYan-SQL 论文](https://arxiv.org/abs/2411.08599) · [企业语义表多时如何提高 SQL 生成覆盖](industrial-cases.md#cn-case-xiyan-candidates)

<a id="commerce-ali-graphscope"></a>

### GraphScope 图计算平台

公开项目 · AI Infra

以统一的 Python 接口使用图查询、图分析与图学习，项目提供单机和分布式使用方式。

[阿里巴巴 GraphScope 官方仓库](https://github.com/alibaba/GraphScope) · [GraphScope 官方文档](https://graphscope.io/)

<a id="scale-taobao-moppr"></a>

### 淘宝搜索 MOPPR

公开项目 · 搜索与检索

多目标个性化商品向量召回，联合平衡相关性、曝光、点击和转化。

[作者原文](https://arxiv.org/abs/2210.04170) · [商品召回如何把相关性和成交信号一起训练](industrial-cases.md#cn-case-taobao-moppr-multiobjective)

<a id="scale-taobao-pailitao"></a>

### 拍立淘多模态生成式搜索

公开项目 · 搜索与检索

将多种查询形态和检索意图放进同一生成式图文搜索系统。

[作者原文](https://arxiv.org/abs/2610.36958) · [拍照购如何兼容裁图、文本和混合查询](industrial-cases.md#cn-case-pailitao-multimodal-generative)

<a id="scale-alibaba-cold"></a>

### 展示广告 COLD 粗排

公开项目 · 广告

面向候选集到精排之间的模型效率、实时学习与实验基础设施。

[作者原文](https://arxiv.org/abs/2007.16122) · [展示广告粗排怎样做实时训练与服务](industrial-cases.md#cn-case-cold-preranking)

<a id="scale-alibaba-visual-ctr"></a>

### 图搜广告视觉编码去偏

公开项目 · 广告

从图像内容和反馈标签两个方向改善图搜广告 CTR。

[作者原文](https://arxiv.org/abs/2205.04168) · [图搜广告如何减少素材编码的曝光偏差](industrial-cases.md#cn-case-visual-ad-position-debias)

<a id="scale-alibaba-alime"></a>

### AliMe 电商客服

公开项目 · 智能体与客服

用领域意图识别、对话和在线知识支持电商客户。

[作者原文](https://arxiv.org/abs/1801.05032) · [电商自助服务怎样把咨询和动作路由到一起](industrial-cases.md#cn-case-alime-service-intent)

<a id="scale-alibaba-canniuplift"></a>

### 淘宝天猫 CanniUplift

公开项目 · 增长与营销

在多商家、多种补贴共存时建模平台级增量。

[作者原文](https://arxiv.org/abs/2607.05242) · [补贴把订单从一个商家移到另一个时怎么计算增量](industrial-cases.md#cn-case-canniuplift-interference)
