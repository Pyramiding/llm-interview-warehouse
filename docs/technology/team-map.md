# 公司与团队技术地图

[打开网页版](https://pyramiding.github.io/llm-interview-warehouse/technology.html?module=teams) · [返回仓库首页](../../README.md)

[公司与团队技术地图](team-map.md) · [工业技术案例库](industrial-cases.md) · [JD 技能图谱](jd-skills.md) · [开源实战与复现](open-source-labs.md)

共 142 条，覆盖 34 家公司和机构。每条标注公开团队、研究实验室或公开项目。点击每条出处可核对技术方向。网页版还能跳到站内同公司的岗位、面经和人物。

[Agentic AI Foundation](#global-mcp) · [Amazon](#global-aws-bedrock) · [Anthropic](#global-anthropic-interpretability) · [DeepSeek](#deepseek-v3) · [Google](#global-google-deepmind) · [Meta](#global-meta-fair) · [Microsoft](#global-microsoft-research) · [MiniMax](#minimax-01) · [NVIDIA](#global-nvidia-tensorrt-llm) · [OpenAI](#global-openai-research) · [OpenMMLab](#openmmlab-mmdetection) · [vLLM 社区](#global-vllm) · [京东](#commerce-jd-ai) · [华为](#huawei-noah-lab) · [哔哩哔哩](#bilibili-search-recall) · [商汤](#sensetime-sensenova-u1) · [字节跳动](#bytedance-seed) · [宇树科技](#unitree-sdk2) · [小米](#xiaomi-zipformer) · [小红书](#rednote-hi-lab) · [快手](#kuaishou-onerec) · [携程集团](#commerce-trip-tripgenie) · [智元机器人](#agibot-world) · [智谱](#zhipu-glm5) · [月之暗面](#moonshot-kimi-k2) · [滴滴](#didi-dispatch) · [百度](#commerce-baidu-search) · [知乎](#zhihu-feed) · [科大讯飞](#iflytek-spark-audio) · [网易](#netease-fuxi) · [美团](#commerce-mei-coarse) · [腾讯](#tencent-ai-lab) · [蚂蚁集团](#commerce-ant-inclusion) · [阿里巴巴](#commerce-ali-qwen)

## Agentic AI Foundation

<a id="global-mcp"></a>

### Model Context Protocol

公开项目 · 智能体与客服

Anthropic 发起的开放协议，用于在模型应用与工具、数据源之间建立标准接口。MCP 后成为 Linux Foundation 旗下 Agentic AI Foundation 的项目。

[MCP 官方文档](https://modelcontextprotocol.io/) · [MCP 项目治理归属公告](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/)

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

## Anthropic

<a id="global-anthropic-interpretability"></a>

### Anthropic Interpretability

公开团队 · 机器学习

Anthropic 的模型可解释性研究团队，公开对模型内部特征、神经元和计算回路的研究。

[Anthropic 可解释性团队与发布索引](https://www.anthropic.com/research/team/interpretability)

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

[Gemini 官方模型入口](https://deepmind.google/models/gemini/) · [模型卡列表](https://deepmind.google/models/model-cards/)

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

[SAM 2 官方项目与示例](https://github.com/facebookresearch/sam2) · [SAM 2 原论文](https://arxiv.org/abs/2408.00714)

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

[ONNX Runtime 官方站](https://onnxruntime.ai/) · [Execution Providers 官方文档](https://onnxruntime.ai/docs/execution-providers/)

<a id="microsoft-graphrag"></a>

### GraphRAG

公开项目 · RAG 与知识库

微软研究院的文档问答项目。从文本抽取实体和关系，汇总图社区，在查询时按问题范围组织来自多个文档的证据。

[Microsoft Research 项目页](https://www.microsoft.com/en-us/research/project/graphrag/) · [开源仓库](https://github.com/microsoft/graphrag) · [企业知识库怎么回答需要读完整个语料的问题](industrial-cases.md#case-graph-rag-global)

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

## OpenAI

<a id="global-openai-research"></a>

### OpenAI Research

研究实验室 · 基础模型

OpenAI 的研究发布入口，汇集基础模型、推理、后训练和安全评测的论文或技术报告，可按具体模型查找原始结果。

[OpenAI 官方研究索引](https://openai.com/research/)

<a id="global-openai-whisper"></a>

### Whisper

公开项目 · 语音与音频

以大规模弱监督数据训练的多语言语音模型，公开转写、语种识别和语音翻译的代码与模型权重。

[Whisper 官方代码与用法](https://github.com/openai/whisper) · [原论文](https://arxiv.org/abs/2212.04356)

## OpenMMLab

<a id="openmmlab-mmdetection"></a>

### MMDetection

公开项目 · 视觉与多模态

开源检测和分割工具箱，将数据、骨干、检测头及评测封装为可组合模块，便于对照训练配置和推理开销。

[MMDetection 官方代码](https://github.com/open-mmlab/mmdetection) · [工具箱与基准论文](https://arxiv.org/abs/1906.07155) · [在 CPU 跑一次 RTMDet-tiny 目标检测](open-source-labs.md#lab-mmdet-rtmdet-cpu)

## vLLM 社区

<a id="global-vllm"></a>

### vLLM

公开项目 · AI Infra

社区维护的开源大模型推理与服务框架。官方文档介绍 PagedAttention、连续批处理及多设备运行方式。

[vLLM 官方站](https://vllm.ai/) · [vLLM 官方项目与文档入口](https://github.com/vllm-project/vllm) · [PagedAttention 原论文](https://arxiv.org/abs/2309.06180) · [vLLM 怎样管理在线生成中的 KV Cache](industrial-cases.md#case-vllm-paged-attention) · [用 vLLM 比较两档并发下的延迟与吞吐](open-source-labs.md#lab-vllm-serving-latency)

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

[JDsearch 论文](https://arxiv.org/abs/2305.14810) · [作者维护的数据说明和发布页](https://github.com/rucliujn/JDsearch) · [JDsearch 个性化商品搜索对照](open-source-labs.md#commerce-lab-jdsearch)

<a id="commerce-jd-ranking"></a>

### 京东电商推荐多目标排序

公开项目 · 推荐

把多方面行为历史与多个排序目标纳入统一模型，论文讨论大规模电商推荐中的多目标排序实现。

[Deep Multifaceted Transformers 论文](https://doi.org/10.1145/3340531.3412697) · [电商推荐如何同时训练多个排序目标](industrial-cases.md#commerce-case-jd-ranking)

<a id="commerce-jd-copy"></a>

### 京东商品文案生成系统

公开项目 · 机器学习

面向电商平台的自动文案生成研究，论文记录了推荐商品文案及直播辅助写作的落地。

[AI Magazine 论文与京东团队作者简介](https://onlinelibrary.wiley.com/doi/full/10.1002/aaai.12084)

<a id="commerce-jd-urban"></a>

### 京东智能城市研究院人工智能实验室

研究实验室 · 机器学习

面向交通和智慧城市的时空数据挖掘，研究包括流量预测、城市计算平台及图时空模型。

[京东科技城市计算团队](https://urban-computing.com/index-40.htm) · [西南交通大学报告及团队介绍](https://news.swjtu.edu.cn/info/1019/103815.htm)

<a id="commerce-jd-voice"></a>

### 京东 JoyAI-Voice 2.0

公开项目 · 语音与音频

京东语音生成方向公开研究，报告讨论连续表征、语义与声学联合建模和自回归语音生成。

[JoyAI-Voice 2.0 技术报告](https://arxiv.org/abs/2610.08834) · [京东探索研究院](https://research.joyai.com/)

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

[IndexTTS 官方代码](https://github.com/index-tts/index-tts) · [IndexTTS2 技术报告](https://arxiv.org/abs/2506.21619) · [运行 IndexTTS2 官方语音合成示例](open-source-labs.md#repro-indextts2-demo)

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

[字节跳动 Monolith 官方仓库](https://github.com/bytedance/monolith) · [Monolith 技术论文](https://arxiv.org/abs/2209.07663)

<a id="bytedance-rankmixer"></a>

### RankMixer 工业精排

公开项目 · 推荐

用特征 Token 组织异构输入，通过混合与逐 Token 变换扩展大规模排序模型。

[RankMixer 原论文](https://arxiv.org/abs/2507.15551)

<a id="bytedance-douyin-sequence"></a>

### 抖音万级行为序列建模（10K）

公开项目 · 推荐

研究抖音推荐如何端到端利用万级用户交互历史，同时控制训练和在线计算。

[Make It Long, Keep It Fast 原论文](https://arxiv.org/abs/2511.06077) · [抖音推荐怎样让万级行为历史进入排序](industrial-cases.md#douyin-long-sequence-cost)

<a id="bytedance-lemur"></a>

### LEMUR 多模态推荐

公开项目 · 推荐

联合训练原始视频图文内容编码与推荐模型，研究多模态信号怎样提升个性化推荐。

[LEMUR 原论文](https://arxiv.org/abs/2511.10962)

<a id="bytedance-seed-asr"></a>

### Seed-ASR 语音识别

公开项目 · 语音与音频

大模型语音识别，公开的技术报告关注多样化语音、场景上下文及识别准确率。

[Seed-ASR 官方项目](https://bytedancespeech.github.io/seedasr_tech_report/)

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

[Qilin 原论文及作者单位](https://arxiv.org/html/2503.00501)

<a id="rednote-notellm"></a>

### NoteLLM 笔记召回

公开项目 · 推荐

使用语言模型对笔记进行可检索表示学习，研究大模型怎样融入已有笔记召回流程。

[ACM Web Conference NoteLLM 论文](https://doi.org/10.1145/3589335.3648314) · [NoteLLM 作者与技术原文](https://arxiv.org/html/2403.01744)

<a id="rednote-qp-onemodel"></a>

### QP-OneModel 查询理解

公开项目 · 搜索与检索

使用统一生成式架构处理多个查询理解目标，为搜索改写、意图识别和排序提供语义信息。

[QP-OneModel 原论文](https://arxiv.org/abs/2602.09901)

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

[快手 OneRec 技术报告](https://arxiv.org/abs/2506.13695) · [OpenOneRec 官方开源项目](https://github.com/Kuaishou-OneRec/OpenOneRec)

<a id="kuaishou-kuaiformer"></a>

### KuaiFormer 多兴趣召回

公开项目 · 推荐

用 Transformer 预测用户下一步动作，结合近期行为和多种兴趣表示做候选召回。

[KuaiFormer 原论文](https://arxiv.org/abs/2411.10057) · [快手短视频用下一步行为预测做多兴趣召回](industrial-cases.md#kuaishou-kuaiformer-retrieval)

<a id="kuaishou-kuaisar"></a>

### KuaiSAR 搜索与推荐数据

公开项目 · 搜索与检索

从快手短视频产品整理同一用户在搜索和推荐间的行为日志，用于研究不同入口的兴趣迁移。

[KuaiSAR 作者项目主页](https://kuaisar.github.io/) · [KuaiSAR 论文](https://arxiv.org/abs/2306.07705)

<a id="kuaishou-kuairec"></a>

### KuaiRec 高覆盖推荐数据

公开项目 · 推荐

快手与高校合作整理高覆盖度用户—短视频交互数据，用于分析观测缺失对离线评估的影响。

[KuaiRec 作者官方代码与数据索引](https://github.com/chongminggao/KuaiRec) · [KuaiRec 论文](https://arxiv.org/abs/2202.10842) · [用 KuaiRec 比较热门基线与随机召回](open-source-labs.md#repro-kuairec-offline)

<a id="kuaishou-recflow"></a>

### RecFlow 推荐全链路数据

公开项目 · 推荐

公开工业推荐各流转阶段的数据，用于比较不同训练环节与最终推荐表现。

[RecFlow 原论文](https://arxiv.org/abs/2410.20868)

<a id="kuaishou-oneloc"></a>

### OneLoc 本地生活推荐

公开项目 · 推荐

将地理邻近、行为序列和候选商家位置放入生成式推荐，针对本地生活场景设计。

[OneLoc 原论文](https://arxiv.org/abs/2508.14646)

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

[INFORMS 滴滴派单论文](https://doi.org/10.1287/inte.2020.1047)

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

[RocketQA 官方仓库](https://github.com/PaddlePaddle/RocketQA) · [RocketQA 原论文](https://arxiv.org/abs/2010.08191) · [RocketQA 小语料召回对照](open-source-labs.md#commerce-lab-rocketqa)

<a id="commerce-baidu-ultr"></a>

### 百度 ULTR 无偏学习排序数据集

公开项目 · 搜索与检索

从百度搜索的点击与展示日志构建公开排序研究数据，用于研究位置偏差与无偏学习排序。

[百度搜索科学数据页](https://searchscience.baidu.com/dataset.html) · [Baidu-ULTR 论文](https://arxiv.org/abs/2207.03051)

<a id="commerce-baidu-mobius"></a>

### 百度凤巢 MOBIUS 搜索广告召回

公开项目 · 广告

围绕搜索词与广告的候选匹配，把历史用户交互与神经候选检索用于搜索广告召回。

[MOBIUS 论文](https://arxiv.org/abs/2409.03449) · [搜索广告召回怎样结合相关性和点击信号](industrial-cases.md#commerce-case-mobius)

<a id="commerce-baidu-ernie"></a>

### 百度 ERNIE 大模型研发

公开团队 · 基础模型

公开 ERNIE 4.5 系列权重和 ERNIEKit 开发工具。项目说明涵盖模型选型、推理、微调和部署。

[ERNIE 与 ERNIEKit 官方仓库](https://github.com/PaddlePaddle/ERNIE)

<a id="commerce-baidu-ocr"></a>

### 百度飞桨 PaddleOCR

公开项目 · 视觉与多模态

开源文字识别与文档解析项目，提供 OCR、文档结构化与多语言模型，适合验证复杂页面的提取质量。

[PaddleOCR 官方仓库](https://github.com/PaddlePaddle/PaddleOCR) · [PaddleOCR 3.0 技术报告](https://arxiv.org/abs/2507.05595) · [PaddleOCR 文档预处理对照](open-source-labs.md#commerce-lab-paddleocr)

<a id="commerce-baidu-speech"></a>

### 百度飞桨 PaddleSpeech

公开项目 · 语音与音频

开源语音识别、语音合成及相关流水线，提供预训练模型和训练推理示例。

[PaddleSpeech 官方仓库](https://github.com/PaddlePaddle/PaddleSpeech)

<a id="commerce-baidu-paddlerec"></a>

### 百度飞桨 PaddleRec

公开项目 · 推荐

提供推荐和点击率预估模型及示例，适合在相同数据上比较基础模型、特征交互和序列建模。

[PaddleRec 官方仓库](https://github.com/PaddlePaddle/PaddleRec)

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

[美团搜索粗排官方技术文](https://tech.meituan.com/2022/08/11/Coarse-Ranking-Exploration-Practice.html)

<a id="commerce-mei-mtgr"></a>

### 美团外卖 MTGR 生成式推荐

公开项目 · 推荐

面向美团外卖首页排序的生成式推荐框架，公开文章说明行为序列、计算规模与工程落地。

[美团 MTGR 落地实践](https://tech.meituan.com/2025/05/19/Meituan-Generative-Recommendation.html) · [MTGR 论文](https://arxiv.org/abs/2505.18654) · [外卖首页从深度排序转到生成式推荐](industrial-cases.md#commerce-case-mtgr)

<a id="commerce-mei-mtfm"></a>

### 美团外卖 MTFM 推荐基座

公开项目 · 推荐

美团统一推荐基座在外卖多业务场景的落地工作。可以对照同一基础模型如何扩展到不同任务及数据分布。

[美团 MTFM 落地实践](https://tech.meituan.com/2026/09/22/Meituan-Foundation-Model-for-Recommendation.html) · [MTFM 论文](https://arxiv.org/abs/2602.11235)

<a id="commerce-mei-longcat"></a>

### 美团 LongCat 大模型团队

公开团队 · 基础模型

公开基础模型、推理、多模态模型和评测集。团队开源站可核对各模型报告和可用权重。

[美团 LongCat 开源组织](https://github.com/meituan-longcat) · [LongCat-Flash 技术报告](https://arxiv.org/abs/2509.01322)

<a id="commerce-mei-deepresearch"></a>

### LongCat-DeepResearch 深度搜索

公开项目 · 智能体与客服

面向深度研究任务的搜索智能体项目，公开模型和评测资料，覆盖多轮搜索与资料综合。

[LongCat-DeepResearch 项目站](https://meituan-longcat.github.io/LongCat-DeepResearch/) · [LongCat-DeepResearch 技术报告](https://arxiv.org/abs/2609.36071)

<a id="commerce-mei-uditsr"></a>

### 美团 UDITSR 搜索推荐联合建模

公开项目 · 推荐

联合学习搜索和推荐中的两类用户意图，用查询信号和推荐交互互补。该研究由美团和高校、科研院所共同完成。

[美团 KDD 2024 技术解读](https://tech.meituan.com/2024/07/26/KDD-2024.html) · [UDITSR 论文](https://arxiv.org/abs/2407.00912)

<a id="commerce-mei-state"></a>

### 美团 STATE 在线实验估计

公开项目 · 增长与营销

美团与南京大学合作研究重尾指标下的平均处理效应估计，用于减少在线对照实验中的方差。

[美团 KDD 2024 技术解读](https://tech.meituan.com/2024/07/26/KDD-2024.html) · [STATE 论文](https://arxiv.org/abs/2407.16337) · [重尾指标下的增长实验和方差缩减](industrial-cases.md#commerce-case-state)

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

[HunyuanOCR 官方仓库](https://github.com/Tencent-Hunyuan/HunyuanOCR) · [HunyuanOCR 技术报告](https://arxiv.org/abs/2511.19575) · [运行 HunyuanOCR-1.5 单页文档解析](open-source-labs.md#repro-hunyuan-ocr-doc)

<a id="tencent-hunyuan3d"></a>

### Hunyuan3D 2.0

公开项目 · 视觉与多模态

用扩散模型生成网格形状与纹理，关注高分辨率三维内容生成。

[Hunyuan3D 2.0 官方仓库](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) · [Hunyuan3D 2.0 技术报告](https://arxiv.org/abs/2501.12202)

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

[ASearcher 官方仓库](https://github.com/inclusionAI/ASearcher) · [ASearcher 论文](https://arxiv.org/abs/2508.07976)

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

[OpenSPG 官方仓库](https://github.com/OpenSPG/openspg) · [KAG 官方仓库](https://github.com/OpenSPG/KAG)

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

[TSGR 论文](https://arxiv.org/abs/2607.18796)

<a id="commerce-ali-din"></a>

### 阿里展示广告 DIN 兴趣建模

公开项目 · 广告

根据候选广告激活用户历史中相关行为，形成候选感知的兴趣表示并预测点击率。原论文记录阿里展示广告应用。

[DIN 论文](https://arxiv.org/abs/1706.06978) · [展示广告如何匹配用户兴趣](industrial-cases.md#commerce-case-din)

<a id="commerce-ali-sim"></a>

### 阿里展示广告 SIM 长序列兴趣

公开项目 · 广告

使用检索机制从长期行为序列中筛选与候选广告相关的行为，再交给更精细的兴趣模型。

[SIM 论文](https://arxiv.org/abs/2006.05639) · [长期行为序列中的广告点击预测](industrial-cases.md#commerce-case-sim)

<a id="commerce-ali-esmm"></a>

### ESMM 点击后转化率建模

公开项目 · 广告

以整个曝光空间联合学习点击率和点击后转化链路，研究样本选择偏差与稀疏转化标签。

[ESMM 论文](https://arxiv.org/abs/1804.07931)

<a id="commerce-ali-mind"></a>

### 天猫 MIND 多兴趣召回

公开项目 · 推荐

用动态路由把历史行为概括为多个兴趣向量，再用多个兴趣检索候选商品，覆盖单兴趣召回容易遗漏的偏好。

[MIND 论文](https://arxiv.org/abs/1904.08030)

<a id="commerce-ali-bst"></a>

### 阿里电商推荐 BST 序列排序

公开项目 · 推荐

在电商推荐排序中用 Transformer 建模行为序列与商品之间的联系。可与基于池化兴趣表示的排序对照。

[BST 论文](https://arxiv.org/abs/1905.06874)

<a id="commerce-ali-easyrec"></a>

### 阿里云 PAI EasyRec 推荐框架

公开项目 · AI Infra

面向推荐检索与排序的开源训练框架，提供数据输入、特征表达、模型配置、训练和导出示例。

[阿里巴巴 EasyRec 仓库](https://github.com/alibaba/EasyRec) · [EasyRec 本地点击率样例](open-source-labs.md#commerce-lab-easyrec)

<a id="commerce-ali-xiyan"></a>

### 阿里析言 XiYan-SQL

公开项目 · 智能体与客服

面向自然语言到 SQL 的开源项目。论文使用多个生成器提高候选多样性，再用修复与选择模块处理候选。

[开源实现](https://github.com/XGenerationLab/XiYan-SQL) · [XiYan-SQL 论文](https://arxiv.org/abs/2411.08599)

<a id="commerce-ali-graphscope"></a>

### GraphScope 图计算平台

公开项目 · AI Infra

以统一的 Python 接口使用图查询、图分析与图学习，项目提供单机和分布式使用方式。

[阿里巴巴 GraphScope 官方仓库](https://github.com/alibaba/GraphScope) · [GraphScope 官方文档](https://graphscope.io/)
