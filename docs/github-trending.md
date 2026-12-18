# GitHub Trending · 大模型、Agent 与 LLM Infra

[筛选项目与排序](https://pyramiding.github.io/llm-interview-warehouse/trending.html) · [GitHub 话题](github-discussions.md) · [仓库首页](../README.md)

北京时间 2026-12-18 20:28–20:29 采集，共 50 个项目。各方向内按总 Star 数排列，项目名直达仓库。

总数和新增均取自 GitHub Trending。点击新增数看对应的全站或语言榜，名次按采集时的页面顺序记录，原榜会滚动更新。同一项目在同一周期只取一条，优先全站榜。不同周期分别展示，不能相加。本期 gemini-skills 的全站日榜新增 711，Python 周榜新增 570，均保留原榜数值。

“—”表示本次未在该周期的采集榜单中看到该项目。百分比按新增 ÷（总数 − 新增）估算，未计入取消 Star 等变化，实际净增率可能不同。

[大模型与应用（13）](#trending-model) · [Agent（19）](#trending-agent) · [LLM Infra（18）](#trending-infra)

<a id="trending-model"></a>

## 大模型与应用

[只看这个方向](https://pyramiding.github.io/llm-interview-warehouse/trending.html?direction=model)

| 项目与方向 | 总 Star | 月榜新增 | 周榜新增 | 日榜新增 | 项目介绍 |
|---|---:|---|---|---|---|
| [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch)<br>从零预训练 | 110,154 | [+1,762](https://github.com/trending/jupyter-notebook?since=monthly) ≈1.63%<br>Jupyter Notebook #13 | [+373](https://github.com/trending/jupyter-notebook?since=weekly) ≈0.34%<br>Jupyter Notebook #10 | [+59](https://github.com/trending/jupyter-notebook) ≈0.05%<br>Jupyter Notebook #14 | 用 PyTorch 逐步实现 GPT 风格的语言模型。从文本切片到注意力、权重加载和指令微调，都有分章节代码。 |
| [infiniflow/ragflow](https://github.com/infiniflow/ragflow)<br>检索增强生成 | 95,663 | — | — | [+38](https://github.com/trending/go) ≈0.04%<br>Go #19 | 把文档解析、切分、检索和生成接在一起。可以从答案的引用反查原文，区分切分错误和召回遗漏。 |
| [unslothai/unsloth](https://github.com/unslothai/unsloth)<br>微调与量化 | 84,562 | [+5,009](https://github.com/trending/python?since=monthly) ≈6.30%<br>Python #8 | [+1,379](https://github.com/trending/python?since=weekly) ≈1.66%<br>Python #16 | — | 为本地微调提供模型加载、低显存训练和导出工具。适合比较不同精度、上下文长度对可训练批大小的影响。 |
| [openai/openai-cookbook](https://github.com/openai/openai-cookbook)<br>应用示例 | 78,439 | [+1,323](https://github.com/trending/jupyter-notebook?since=monthly) ≈1.72%<br>Jupyter Notebook #2 | [+671](https://github.com/trending/jupyter-notebook?since=weekly) ≈0.86%<br>Jupyter Notebook #1 | — | OpenAI 的公开代码与教程合集。按任务查找模型调用、工具使用和评测示例，适合为新方案先搭一个对照版本。 |
| [jingyaogong/minimind](https://github.com/jingyaogong/minimind)<br>从零预训练 | 77,405 | [+11,949](https://github.com/trending?since=monthly) ≈18.26%<br>全站 #14 | — | — | 用小规模语言模型串起分词、预训练和指令微调。可以沿着同一份模型定义，比较不同训练阶段怎样构造输入和标签。 |
| [shiyu-coder/Kronos](https://github.com/shiyu-coder/Kronos)<br>时序基础模型 | 50,086 | — | [+1,358](https://github.com/trending?since=weekly) ≈2.79%<br>全站 #14 | — | 将金融市场的 K 线序列编码为离散符号，再预测后续序列。可用来理解时序分词与文本分词的差异。 |
| [Tencent/WeKnora](https://github.com/Tencent/WeKnora)<br>知识库 | 39,676 | — | — | [+49](https://github.com/trending/go) ≈0.12%<br>Go #15 | 腾讯的文档问答和知识管理项目。既能把文件组织成可检索的知识库，也能观察 Agent 怎样将多份资料整理成 Wiki。 |
| [karpathy/llm.c](https://github.com/karpathy/llm.c)<br>训练实现 | 31,739 | [+267](https://github.com/trending/cuda?since=monthly) ≈0.85%<br>CUDA #2 | [+68](https://github.com/trending/cuda?since=weekly) ≈0.21%<br>CUDA #3 | [+8](https://github.com/trending/cuda) ≈0.03%<br>CUDA #7 | 用 C 和 CUDA 写出 GPT 训练过程。适合对照高层框架，逐层检查前向、梯度与显存分配。 |
| [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2)<br>视频生成 | 20,206 | — | [+646](https://github.com/trending/python?since=weekly) ≈3.30%<br>Python #15 | — | 万相视频生成模型，提供文生视频、图生视频等推理入口。可对照不同任务的条件输入和显存要求。 |
| [huggingface/tokenizers](https://github.com/huggingface/tokenizers)<br>分词 | 11,424 | — | — | [+10](https://github.com/trending/rust) ≈0.09%<br>Rust #11 | Hugging Face 的 Rust 分词库。把规范化、预切分、词表训练与编码拆开，可以比较同一段中英文在不同词表下的长度。 |
| [gepa-ai/gepa](https://github.com/gepa-ai/gepa)<br>反思优化 | 7,890 | [+419](https://github.com/trending/jupyter-notebook?since=monthly) ≈5.61%<br>Jupyter Notebook #16 | — | — | 让模型阅读运行反馈，提出新的提示词或代码候选，再用多目标搜索筛选版本。适合研究 Agent 如何从失败样例中改进。 |
| [future-agi/future-agi](https://github.com/future-agi/future-agi)<br>评测与观测 | 3,065 | — | [+684](https://github.com/trending/python?since=weekly) ≈28.73%<br>Python #7 | — | 收集模型调用和工具执行轨迹，结合模拟对话与评测定位错误。可追查一次失败发生在检索、生成还是工具调用。 |
| [NVIDIA-NeMo/Nemotron](https://github.com/NVIDIA-NeMo/Nemotron)<br>模型与数据 | 2,697 | [+347](https://github.com/trending/jupyter-notebook?since=monthly) ≈14.77%<br>Jupyter Notebook #6 | [+112](https://github.com/trending/jupyter-notebook?since=weekly) ≈4.33%<br>Jupyter Notebook #2 | — | NVIDIA 汇集的 Nemotron 训练方案、数据集和使用示例。按具体模型查找相应的训练流程与评测材料。 |

<a id="trending-agent"></a>

## Agent

[只看这个方向](https://pyramiding.github.io/llm-interview-warehouse/trending.html?direction=agent)

| 项目与方向 | 总 Star | 月榜新增 | 周榜新增 | 日榜新增 | 项目介绍 |
|---|---:|---|---|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills)<br>工程实践 | 351,480 | — | — | [+1,242](https://github.com/trending) ≈0.35%<br>全站 #1 | Matt Pocock 公开的工程技能集，可以单独挑选需求梳理、测试或重构方法，观察不同任务怎样触发不同指导。 |
| [obra/superpowers](https://github.com/obra/superpowers)<br>研发技能 | 340,137 | [+23,443](https://github.com/trending?since=monthly) ≈7.40%<br>全站 #13 | — | [+715](https://github.com/trending) ≈0.21%<br>全站 #8 | 把需求澄清、计划、测试驱动开发和代码审查拆成可复用技能。可以从一次需求变更观察哪些步骤需要重新执行。 |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)<br>通用助手 | 274,108 | [+10,985](https://github.com/trending/python?since=monthly) ≈4.17%<br>Python #16 | [+4,257](https://github.com/trending?since=weekly) ≈1.58%<br>全站 #12 | — | Hermes 可以调用工具、保留跨会话记忆，并把重复任务整理成可复用技能。适合追踪一次用户纠正怎样影响后续任务。 |
| [anomalyco/opencode](https://github.com/anomalyco/opencode)<br>编程助手 | 234,081 | — | — | [+406](https://github.com/trending/rust) ≈0.17%<br>Rust #9 | 可在终端等界面使用的编程 Agent，能切换模型提供方。适合对比同一仓库任务在不同模型上的工具调用和改动范围。 |
| [stablyai/orca](https://github.com/stablyai/orca)<br>并行开发 | 193,614 | [+64,558](https://github.com/trending?since=monthly) ≈50.02%<br>全站 #10 | [+19,640](https://github.com/trending?since=weekly) ≈11.29%<br>全站 #16 | [+2,868](https://github.com/trending/typescript) ≈1.50%<br>TypeScript #7 | 从桌面、手机或协作工具分派编码任务，让多个机器人在本地或远端运行。适合跟踪并行任务何时需要人介入。 |
| [openai/codex](https://github.com/openai/codex)<br>编程助手 | 139,029 | — | [+1,223](https://github.com/trending/rust?since=weekly) ≈0.89%<br>Rust #7 | — | OpenAI 的本地编程 Agent。可以从终端发起任务，查看它怎样读取仓库、执行命令、修改文件和呈现差异。 |
| [pingdotgg/t3code](https://github.com/pingdotgg/t3code)<br>编程工作台 | 104,459 | [+40,810](https://github.com/trending?since=monthly) ≈64.12%<br>全站 #7 | — | — | 把 Claude Code、Codex 等编程会话集中在同一界面管理。可在电脑或手机上接续任务、查看改动和追加要求。 |
| [hindsightai/hindsight](https://github.com/hindsightai/hindsight)<br>长期记忆 | 74,709 | — | [+6,103](https://github.com/trending/python?since=weekly) ≈8.90%<br>Python #10 | — | 把保存经历、按需召回和基于记忆反思拆为不同操作。适合测试偏好改变后，助手能否同时回答当前状态和历史问题。 |
| [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything)<br>工具调用 | 74,530 | [+15,649](https://github.com/trending?since=monthly) ≈26.58%<br>全站 #5 | — | — | 将有图形界面的软件封装成 Agent 可操作的命令行工具。可以对比同一任务用点击和结构化参数完成时的差异。 |
| [upstash/context7](https://github.com/upstash/context7)<br>上下文检索 | 66,594 | [+1,702](https://github.com/trending/typescript?since=monthly) ≈2.62%<br>TypeScript #19 | — | — | 给编程助手提供按库和版本查询文档的工具，帮助生成代码前先取回对应版本的 API 说明和示例。 |
| [langbot-app/LangBot](https://github.com/langbot-app/LangBot)<br>对话机器人 | 25,749 | — | [+4,378](https://github.com/trending?since=weekly) ≈20.49%<br>全站 #5 | — | 将模型、知识库和插件接到多个聊天平台。可以顺着一条消息查看如何选择工作流、维护会话和发送回复。 |
| [simular-ai/Agent-S](https://github.com/simular-ai/Agent-S)<br>电脑操作 | 13,238 | — | [+82](https://github.com/trending/swift?since=weekly) ≈0.62%<br>Swift #3 | — | 用屏幕理解和动作执行完成桌面任务。可以沿一段交互记录区分看错控件、点错位置与任务规划出错。 |
| [MervinPraison/PraisonAI](https://github.com/MervinPraison/PraisonAI)<br>多智能体 | 10,546 | — | [+651](https://github.com/trending/python?since=weekly) ≈6.58%<br>Python #17 | — | Python 框架，用于配置多个助手的分工、工具和调度。可把定时任务与支出限制放在一起考察。 |
| [Tencent/LoopForge](https://github.com/Tencent/LoopForge)<br>研发协作 | 6,918 | [+4,644](https://github.com/trending/go?since=monthly) ≈204.22%<br>Go #2 | — | [+68](https://github.com/trending/go) ≈0.99%<br>Go #12 | 腾讯的自托管编码流程工具。可以把不同编程助手、脚本和人工审批放进同一个交付流程，跟踪代码在哪一步通过验收。 |
| [netease-youdao/LobsterAI](https://github.com/netease-youdao/LobsterAI)<br>桌面助手 | 6,787 | — | [+332](https://github.com/trending/typescript?since=weekly) ≈5.14%<br>TypeScript #15 | — | 网易有道的本地优先桌面 Agent，支持办公文件编辑和浏览器操作。可以把生成文档与实际修改原文件的流程分开看。 |
| [agentscope-ai/AgentTeams](https://github.com/agentscope-ai/AgentTeams)<br>多智能体 | 6,353 | — | — | [+8](https://github.com/trending/go) ≈0.13%<br>Go #11 | 以 Matrix 房间组织多人和多个 Agent 的协作，保留任务交接与人工参与的过程。适合观察并发分工时如何同步状态。 |
| [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills)<br>模型接入 | 6,335 | — | [+570](https://github.com/trending/python?since=weekly) ≈9.89%<br>Python #5 | [+711](https://github.com/trending) ≈12.64%<br>全站 #5 | 为编码助手整理 Gemini API、SDK 与模型交互的使用指南。适合检查 Agent 写出的调用方式是否符合当前接口。 |
| [NousResearch/hermes-agent-self-evolution](https://github.com/NousResearch/hermes-agent-self-evolution)<br>自进化 | 5,999 | — | [+125](https://github.com/trending/python?since=weekly) ≈2.13%<br>Python #19 | — | 为 Hermes 提供基于 DSPy 和 GEPA 的优化实验，尝试改进技能、提示词或代码。阅读实验结果时要分清历史样例与新任务表现。 |
| [MiniMax-AI/minimax-code](https://github.com/MiniMax-AI/minimax-code)<br>编程运行时 | 3,862 | — | [+940](https://github.com/trending/typescript?since=weekly) ≈32.17%<br>TypeScript #5 | — | MiniMax 将终端交互、无界面命令行和 SDK 接入同一个运行时。适合比较人在场的编程会话与流水线任务。 |

<a id="trending-infra"></a>

## LLM Infra

[只看这个方向](https://pyramiding.github.io/llm-interview-warehouse/trending.html?direction=infra)

| 项目与方向 | 总 Star | 月榜新增 | 周榜新增 | 日榜新增 | 项目介绍 |
|---|---:|---|---|---|---|
| [ollama/ollama](https://github.com/ollama/ollama)<br>本地服务 | 190,593 | [+4,121](https://github.com/trending/go?since=monthly) ≈2.21%<br>Go #22 | — | — | 提供本地模型管理、命令行和服务接口。适合把模型下载、加载、对话请求与常驻内存分开排查。 |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)<br>本地推理 | 139,703 | [+5,262](https://github.com/trending/c++?since=monthly) ≈3.91%<br>C++ #11 | — | — | 用 C/C++ 实现语言模型推理，支持 GGUF、量化和多种计算后端。可以对比不同量化档位对内存、首字等待和生成速度的影响。 |
| [Niko1221/Strata](https://github.com/Niko1221/Strata)<br>桌面推理 | 65,695 | [+20,517](https://github.com/trending/c++?since=monthly) ≈45.41%<br>C++ #9 | [+5,827](https://github.com/trending/c++?since=weekly) ≈9.73%<br>C++ #3 | — | 面向个人电脑的本地模型运行工具，覆盖多种硬件与操作系统。可从设备适配和模型选择两方面比较本地部署门槛。 |
| [BerriAI/litellm](https://github.com/BerriAI/litellm)<br>模型网关 | 65,271 | — | — | [+86](https://github.com/trending/python) ≈0.13%<br>Python #6 | 用统一调用格式接入多种模型提供方，支持路由和花费跟踪。比较不同后端前，可以先检查请求参数和用量字段如何映射。 |
| [AlexsJones/llmfit](https://github.com/AlexsJones/llmfit)<br>容量估算 | 41,519 | — | [+1,757](https://github.com/trending/rust?since=weekly) ≈4.42%<br>Rust #5 | — | 根据本机硬件筛选适合运行的模型和量化方案。可先估算可用空间，再用实际上下文长度检验估算误差。 |
| [jundot/omlx](https://github.com/jundot/omlx)<br>苹果芯片推理 | 25,943 | [+2,306](https://github.com/trending/python?since=monthly) ≈9.76%<br>Python #9 | — | — | 面向 Apple Silicon 的本地模型服务，支持连续批处理与 SSD 缓存。可观察长上下文请求复用缓存时的变化。 |
| [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)<br>分层存储 | 22,059 | [+13,825](https://github.com/trending/rust?since=monthly) ≈167.90%<br>Rust #4 | [+5,835](https://github.com/trending?since=weekly) ≈35.97%<br>全站 #10 | — | 把模型分布到 GPU、主存和 SSD，让设备在显存不足时仍可尝试推理。重点看哪些权重常驻、哪些按需搬入。 |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino)<br>跨设备推理 | 13,892 | [+2,757](https://github.com/trending/c++?since=monthly) ≈24.76%<br>C++ #14 | — | [+12](https://github.com/trending/c++) ≈0.09%<br>C++ #5 | OpenVINO 提供模型转换、优化和部署工具。可在 CPU、GPU 或 NPU 上比较相同模型的延迟和内存占用。 |
| [deepseek-ai/DeepEP](https://github.com/deepseek-ai/DeepEP)<br>专家并行 | 10,529 | [+84](https://github.com/trending/cuda?since=monthly) ≈0.80%<br>CUDA #4 | [+14](https://github.com/trending/cuda?since=weekly) ≈0.13%<br>CUDA #5 | [+2](https://github.com/trending/cuda) ≈0.02%<br>CUDA #1 | DeepSeek 为 MoE 提供的专家并行通信库，负责把词元发往目标专家再合并结果。可比较训练吞吐和在线解码延迟的不同要求。 |
| [deepseek-ai/DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)<br>矩阵计算 | 9,286 | [+102](https://github.com/trending/cuda?since=monthly) ≈1.11%<br>CUDA #8 | [+19](https://github.com/trending/cuda?since=weekly) ≈0.21%<br>CUDA #8 | [+1](https://github.com/trending/cuda) ≈0.01%<br>CUDA #4 | DeepSeek 的 GPU 矩阵乘法库，覆盖低精度与分组计算。可结合 MoE 的专家负载分布研究小批量矩阵乘法。 |
| [jesdga95/basalt](https://github.com/jesdga95/basalt)<br>硬件优化 | 8,188 | [+6,823](https://github.com/trending/c++?since=monthly) ≈499.85%<br>C++ #6 | [+2,461](https://github.com/trending?since=weekly) ≈42.97%<br>全站 #15 | — | 针对 NVIDIA Blackwell 的本地推理引擎。比较不同引擎时可固定权重和上下文长度，分别测提示处理与持续生成。 |
| [google-ai-edge/LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM)<br>端侧部署 | 7,138 | — | — | [+38](https://github.com/trending/c++) ≈0.54%<br>C++ #6 | Google 面向端侧设备的语言模型推理框架。可比较不同设备后端上的模型加载、上下文容量与响应速度。 |
| [flashinfer-ai/flashinfer](https://github.com/flashinfer-ai/flashinfer)<br>推理算子 | 7,133 | [+183](https://github.com/trending/cuda?since=monthly) ≈2.63%<br>CUDA #1 | [+38](https://github.com/trending/cuda?since=weekly) ≈0.54%<br>CUDA #1 | [+4](https://github.com/trending/cuda) ≈0.06%<br>CUDA #2 | 为模型服务提供注意力等 GPU 算子和生成工具。适合对照预填充和逐词解码时不同的访存模式。 |
| [vllm-project/semantic-router](https://github.com/vllm-project/semantic-router)<br>语义路由 | 6,765 | — | [+86](https://github.com/trending/go?since=weekly) ≈1.29%<br>Go #20 | — | 根据请求内容和策略选择模型或计算资源。适合比较固定调用单一模型与分流后在质量、成本和延迟上的差异。 |
| [mostlygeek/llama-swap](https://github.com/mostlygeek/llama-swap)<br>模型切换 | 6,531 | — | [+88](https://github.com/trending/go?since=weekly) ≈1.37%<br>Go #13 | — | 在统一接口后面管理多个本地推理服务，按请求切换所需模型。适合测量显存复用带来的加载等待。 |
| [vllm-project/vllm-ascend](https://github.com/vllm-project/vllm-ascend)<br>昇腾适配 | 3,469 | — | — | [+136](https://github.com/trending) ≈4.08%<br>全站 #12 | 让 vLLM 在华为昇腾 NPU 上运行的社区硬件插件。对照主项目和插件，可以看出调度、模型执行与设备算子的分工。 |
| [mirage-project/mirage](https://github.com/mirage-project/mirage)<br>内核融合 | 2,671 | [+55](https://github.com/trending/cuda?since=monthly) ≈2.10%<br>CUDA #9 | — | — | 把模型计算编译成常驻 GPU 的大型内核。适合研究减少算子启动开销后，任务调度和数据依赖如何处理。 |
| [Helldez/BigMoeOnEdge](https://github.com/Helldez/BigMoeOnEdge)<br>端侧 MoE | 1,682 | [+677](https://github.com/trending/c++?since=monthly) ≈67.36%<br>C++ #16 | — | — | 把每步必需的权重和常用专家留在内存，其他专家从闪存按需读取。适合研究专家命中率与逐词延迟的关系。 |
