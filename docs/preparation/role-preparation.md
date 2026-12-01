# 岗位备战路线

[打开网页版](https://pyramiding.github.io/llm-interview-warehouse/preparation.html) · [返回首页](../../README.md)

为 13 个岗位方向提供校招与实习、社招两套准备清单。网页版可以选一条现有 JD，查看命中的技能和同方向面经。模拟题用于练习。

[预训练与数据](#pretraining) · [后训练与强化学习](#posttraining) · [LLM Infra 与推理](#infra) · [Agent 与 RAG](#agent) · [搜索与检索](#search) · [广告算法](#ads) · [推荐算法](#recommendation) · [用户增长与营销](#growth) · [风控与内容安全](#risk) · [语音与实时交互](#speech) · [客服与对话系统](#support) · [多模态与生成](#multimodal) · [应用机器学习](#applied_ml)

<a id="pretraining"></a>

## 预训练与数据

能从语料切分、去重和混配追到训练指标，设计一次算力可控且可复查的预训练对照。

[网页备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html?direction=pretraining)

### 校招与实习

1. 用短语料训练小分词器，测不同语种的 Token 数并记录编码解码失败案例。
2. 按文本或文档来源切分训练与验证，做精确和近似去重，留档清理前后的规模与样本。
3. 固定模型、训练 Token 数和随机种子，修改一种数据混配权重，保存分域验证损失和训练日志。

### 社招

1. 把来源、授权、清洗、去重簇、混配版本和评测污染检查串成可审计的数据谱系。
2. 先做小规模配方筛选，再预先确定扩算力、停训以及续训条件，划清可由小模型外推的指标。
3. 同时用每秒 Token 数、失败恢复、分语种损失和下游任务检查吞吐、数据质量及阶段性收益。

### 相关资料

- 技术案例 · [DeepSeek-V3 的低精度分布式训练](../technology/industrial-cases.md#case-deepseek-v3-training) · [Gemini 1.5 如何验证不同模态的长上下文](../technology/industrial-cases.md#scale-gemini-long-context) · [让分布式预训练的结果可重复](../technology/industrial-cases.md#scale-megatron-determinism)
- 开源实战 · [用小语料训练 ByteLevel BPE 并检查中英混排](../technology/open-source-labs.md#lab-build-bytelevel-roundtrip) · [验证流式数据集的顺序、缓冲 shuffle 与重播](../technology/open-source-labs.md#lab-build-stream-shards) · [比较语料混合在来源耗尽时的采样策略](../technology/open-source-labs.md#lab-build-mix-exhaustion)
- 专题练习 · [Transformer与数学基础](../topics/01-transformer-and-math.md) · [预训练与数据工程](../topics/02-pretraining-and-data.md) · [架构、MoE与长上下文](../topics/05-architectures-moe-long-context.md) · [分布式训练与AI Infra](../topics/09-distributed-training.md)

### 模拟面试

新抓取语料占预训练 Token 的 30%。加入后总体困惑度下降，低资源语言能力却退化。训练预算只允许做三组小实验。请给出数据排查与混配对照。

#### 追问

- 怎样把重复、分词粒度和训练权重造成的影响拆开？
- 没有可靠的语种标签时，如何抽样检查清洗误伤和验证集污染？
- 哪些小实验结果可以用来决定扩训，哪些需要等到更大规模确认？

#### 自评要点

- 对照保持模型、算力预算和训练 Token 数一致，清楚标出唯一变化自变量。
- 分语种或来源报告损失、覆盖与下游任务，保留退化样例和去重审计数据。
- 交代扩训门槛与回滚配方，在阶段性评测后再增大混配比例。

<a id="posttraining"></a>

## 后训练与强化学习

能把指令微调、偏好对齐和可验证奖励区分开，给出能归因的训练与评测方案。

[网页备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html?direction=posttraining)

### 校招与实习

1. 跑一次小样本 SFT，检查对话模板、标签遮罩和学习率，保存训前训后的同题答案。
2. 构造几组偏好对或可校验数学题，跑一次 DPO 或小强化学习实验，交代奖励来源和错误样例。
3. 用冻结的测试集记录任务完成、格式遵循、拒答和长度，人工看一批指标与答案不一致的例子。

### 社招

1. 将奖励、数据和优化器变化拆成可比较的实验，固定起点、预算和评测模型版本。
2. 为 KL、奖励方差、响应长度、多样性和线上反馈加可视化监控，写清异常触发的停训规则。
3. 做训练题泄漏和奖励钻空检查，准备人工盲评、任务回归和线上灰度验收阈值。

### 相关资料

- 技术案例 · [InstructGPT 如何用人工偏好调整回答行为](../technology/industrial-cases.md#scale-openai-instruct) · [数学推理怎样比较逐步反馈与结果反馈](../technology/industrial-cases.md#scale-openai-process-supervision) · [FunSearch 怎样用外部判题筛选程序候选](../technology/industrial-cases.md#scale-deepmind-funsearch)
- 开源实战 · [训练微型 SFT 样例并检查模板与监督 token](../technology/open-source-labs.md#lab-build-sft-loss) · [让 DPO 在合成偏好对上跑通一个训练回合](../technology/open-source-labs.md#lab-build-dpo-trainer) · [用可计算的数学小题验证 GRPO 奖励函数](../technology/open-source-labs.md#lab-build-grpo-deterministic-reward)
- 专题练习 · [SFT与参数高效微调](../topics/03-sft-and-peft.md) · [偏好对齐与强化学习](../topics/04-alignment-and-rl.md) · [推理能力与测试时计算](../topics/11-reasoning-and-test-time-compute.md) · [评测与安全](../topics/13-evaluation-and-safety.md)

### 模拟面试

一个小模型做可验证奖励训练后，训练奖励持续上涨，留出数学题准确率持平，回答变长。算力有限，下一轮你只能重训一次。怎样定位原因并决定改动？

#### 追问

- 怎样区分模型真的推理更强、遇到格式奖励，还是评分器误判？
- 怎么控制抽样预算、响应长度和题目难度后再比较？
- 如果留出题有部分来自公开榜单，怎样检查泄漏和模型泛化？

#### 自评要点

- 列出可观测诊断信号与针对性消融，使用原始生成和评分器日志核验。
- 将训练奖励与固定预算下留出任务准确率分开，包含人审和带有反例的评测。
- 给出可执行的单次重训方案与停训线，并解释失败后的回退选项。

<a id="infra"></a>

## LLM Infra 与推理

能把一次推理请求拆成排队、预填充和生成，给出容量预算、压测结果和上线护栏。

[网页备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html?direction=infra)

### 校招与实习

1. 用 CPU 推理或 Gloo 小实验跑通一遍，记下硬件、版本、输入形状和运行命令。
2. 画出请求从入口到 Token 输出的时序图，按层数、KV 头数、字节数和序列长度估算 KV Cache。
3. 固定模型和采样配置，比较短长请求在两档并发下的首 Token 延迟、逐 Token 延迟和吞吐，保留一份原始输出。

### 社招

1. 从真实或脱敏流量抽出长度、到达率和会话复用分布，写明服务等级目标和峰值容量。
2. 区分排队、预填充、解码和网络耗时，把 KV 命中、显存水位、令牌吞吐与 P99 延迟对齐到同一压测阶段。
3. 准备灰度和回滚方案，写明进程崩溃、显存耗尽、长请求扎堆时的限流、隔离和降级条件。

### 相关资料

- 技术案例 · [vLLM 怎样管理在线生成中的 KV Cache](../technology/industrial-cases.md#case-vllm-paged-attention) · [多模态请求为什么要把编码、预填充和生成分别部署](../technology/industrial-cases.md#cn-case-epd-multimodal-stages) · [PyTorch FSDP 怎样切分训练态](../technology/industrial-cases.md#scale-fsdp-shards)
- 开源实战 · [用 vLLM 比较两档并发下的延迟与吞吐](../technology/open-source-labs.md#lab-vllm-serving-latency) · [用两进程 Gloo 检查 all_reduce 和 all_gather](../technology/open-source-labs.md#lab-build-gloo-allreduce) · [用 ONNX Runtime profiling 找到 CPU 推理开销](../technology/open-source-labs.md#lab-build-ort-profile)
- 专题练习 · [推理优化与在线服务](../topics/08-inference-and-serving.md) · [分布式训练与AI Infra](../topics/09-distributed-training.md) · [量化、压缩与蒸馏](../topics/10-compression-and-distillation.md)

### 模拟面试

现有 8 卡在线服务在混入长上下文请求后 P99 首 Token 延迟翻倍。假设权重和总 GPU 数固定，允许调整队列、批处理和缓存策略。请给出定位和灰度方案。

#### 追问

- 怎样用请求长度和阶段耗时区分排队阻塞、预填充饱和与 KV Cache 压力？
- 如果短请求首 Token 延迟改善，长请求超时却变多，下一轮怎么调度和分流？
- 你如何用同一流量回放比较两种方案，并设置触发回滚的条件？

#### 自评要点

- 给出显存和并发的可核验估算，交代 batch、精度以及每条请求的 KV 占用假设。
- 把干预措施与排队、计算或显存瓶颈逐项关联，使用同一输入分布验证。
- 同时报告短长请求的质量、超时和尾延迟，写清阈值、灰度分组与回滚条件。

<a id="agent"></a>

## Agent 与 RAG

能搭出可评测的检索问答或工具调用流程，讲清证据、状态和失败恢复。

[网页备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html?direction=agent)

### 校招与实习

1. 拿一小组可公开文档实现问答，给答案附段落出处，记录召回不到和引用错位的样例。
2. 为一种只读工具定义参数与返回值，覆盖无效参数、超时和空结果，并写一个可重复的离线测试。
3. 用同一批题对照单路检索与重排流程，报告 Recall@K、答案证据一致率和每题耗时。

### 社招

1. 按业务风险划分可自动执行、需审批和交人工的动作，写明工具白名单、授权位置和幂等键。
2. 保留可脱敏的步骤轨迹，指出错误最先发生在哪个阶段，并为召回、工具和最终答案分别设回归门槛。
3. 设计中断后恢复、降级为只读问答和旧策略回退，用回放流量验收成本、耗时和人工接管率。

### 相关资料

- 技术案例 · [切块丢上下文时怎样让 RAG 找对文档](../technology/industrial-cases.md#scale-anthropic-context-retrieval) · [企业知识库怎么回答需要读完整个语料的问题](../technology/industrial-cases.md#case-graph-rag-global) · [跨多个上下文窗口的 Agent 如何交接工程状态](../technology/industrial-cases.md#scale-anthropic-harness)
- 开源实战 · [对照稀疏、稠密召回与 RRF 混合结果](../technology/open-source-labs.md#lab-build-qdrant-rrf) · [用 MCP stdio 校验本地计算工具的输入契约](../technology/open-source-labs.md#lab-build-mcp-tools) · [用 LangGraph 中断模拟审批后恢复](../technology/open-source-labs.md#lab-build-langgraph-approval)
- 专题练习 · [RAG与检索](../topics/06-rag-and-retrieval.md) · [Agent与工具调用](../topics/07-agents-and-tool-use.md) · [评测与安全](../topics/13-evaluation-and-safety.md) · [大模型与客服](../topics/23-llm-service.md)

### 模拟面试

给跨部门知识库设计 IT 工单助手。用户可以查规范和读取工单，关闭工单需要人确认。知识库有版本冲突，接口也会超时。请给出系统设计和验收方法。

#### 追问

- 当检索到过期规范与新版规范时，如何判断应引用哪一份并展示来源？
- 关闭动作超时后，怎样确认执行结果并避免重试重复产生副作用？
- 任务成功率下降时，靠什么记录区分召回失败、工具错误与模型生成错误？

#### 自评要点

- 给出分层评测集，覆盖无答案、版本冲突、越权请求与工具超时。
- 说清状态持久化、审批位置、幂等检查以及失败时给用户看的信息。
- 把正确率、证据质量、成本和耗时置于同一灰度验收方案，并列出接管与回退条件。

<a id="search"></a>

## 搜索与检索

能搭好多路召回与排序的对照，解释查询样本、曝光偏差和线上效果。

[网页备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html?direction=search)

### 校招与实习

1. 用少量有人工相关性标注的查询建立 BM25 基线，保存查询、候选、标注及 Recall@K、nDCG@K。
2. 在同一索引和数据切分下加入语义召回，抽查两路互补结果以及错拼、同名实体和长尾查询。
3. 手算一条查询的 MRR 与 nDCG，解释首个相关结果提前和多条相关结果位置变化分别影响哪个指标。

### 社招

1. 按意图、频次、业务限制和零结果率切片，识别离线数据中的曝光、位置与召回选择偏差。
2. 设计召回、粗排和精排的预算，列出各阶段保留率与延迟，并给出低置信度、库存失效时的回退策略。
3. 提出按用户随机分流的实验，明确相关性、转化口径与 P95 时延护栏，检查跨会话溢出和重复检索。

### 相关资料

- 技术案例 · [预训练语义模型在网页搜索的召回与排序](../technology/industrial-cases.md#commerce-case-websearch) · [商品召回如何把相关性和成交信号一起训练](../technology/industrial-cases.md#cn-case-taobao-moppr-multiobjective) · [用真实点击日志研究搜索排序的曝光偏差](../technology/industrial-cases.md#cn-case-baidu-click-bias)
- 开源实战 · [SQLite FTS5 的标题权重怎样影响排序](../technology/open-source-labs.md#lab-applied-fts5-weighted-bm25) · [用三组手工标注检查 MRR 与 nDCG 的差异](../technology/open-source-labs.md#lab-applied-ir-mrr-ndcg) · [Faiss IVF Flat 检查分桶数与搜索预算](../technology/open-source-labs.md#lab-applied-faiss-ivf-nprobe)
- 专题练习 · [RAG与检索](../topics/06-rag-and-retrieval.md) · [评测与安全](../topics/13-evaluation-and-safety.md) · [大模型与搜索](../topics/16-llm-search.md)

### 模拟面试

电商新增语义召回后，长尾查询离线 Recall@50 上升，线上加购率下降，P95 延迟增加。请用已有日志定位并提出下一次实验证明原因。

#### 追问

- 如何分别检查查询意图变化、候选质量变化和精排截断？
- 点击数据只覆盖历史曝光，如何补足对新候选相关性的判断？
- 若只能增加 10 毫秒预算，如何挑选要启用语义召回的查询并验证覆盖？

#### 自评要点

- 对同一查询追踪召回、去重、过滤与排序，提供可复核的失败样例。
- 给出固定标注、独立流量和按意图切片的对照方案，指标能够解释离线线上分歧。
- 明确触发规则、延迟和零结果护栏、灰度区间及停止条件。

<a id="ads"></a>

## 广告算法

能从曝光和反馈日志把点击、转化估计与投放决策接起来，并说明偏差与对账口径。

[网页备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html?direction=ads)

### 校招与实习

1. 基于按时间切分的曝光样本建立 CTR 基线，核对标签、负采样和特征是否在曝光时可得。
2. 跑一次 ESMM 或 DeepFM，手算曝光到点击再到转化的概率关系，比较 AUC、Log Loss 和校准。
3. 画出召回、粗排、精排、竞价和归因链路，给出点击有提升但转化减少的两种可能原因。

### 社招

1. 拆开点击与转化的观察窗和成熟标签，按版位、流量和出价切片检查校准、归因与延迟反馈。
2. 把预估分数放到预算、出价和曝光的反馈循环中，控制冷启动实验的探索成本。
3. 准备按广告主与用户粒度衡量的灰度，对账消耗、长期转化及用户体验护栏并写出停实验条件。

### 相关资料

- 技术案例 · [让低频转化学习覆盖整个曝光空间](../technology/industrial-cases.md#cn-case-esmm-joint) · [深度广告 CTR 预估如何处理展示导致的概率偏差](../technology/industrial-cases.md#scale-linkedin-ads-calibration) · [点击与转化无法逐条配对时怎么训练预测模型](../technology/industrial-cases.md#scale-google-attribution-sets)
- 开源实战 · [从 PaddleRec ESMM 检查点击与转化概率约束](../technology/open-source-labs.md#lab-applied-paddlerec-esmm-probability) · [DeepFM 检查稀疏字段对广告 CTR 建模的贡献](../technology/open-source-labs.md#lab-applied-paddlerec-deepfm-fields) · [用 PaddleRec DIN 样例检查历史序列掩码](../technology/open-source-labs.md#lab-applied-paddlerec-din-history-mask)
- 专题练习 · [评测与安全](../topics/13-evaluation-and-safety.md) · [大模型与广告](../topics/17-llm-ads.md) · [大模型与增长](../topics/19-llm-growth.md) · [大模型与营销](../topics/20-llm-marketing.md)

### 模拟面试

广告新精排使离线 CTR AUC 上升，第一周点击增长，广告主每次有效转化成本却变高。转化观察窗是七天，曝光预算不变。怎样判断真实影响并安排下一次实验？

#### 追问

- 未成熟的转化与位置偏差会怎样影响你的判断？
- 哪些交叉切片能分辨出更好的预估和变化了的流量结构？
- 校准、出价和竞价响应互相影响时，如何设计隔离实验？

#### 自评要点

- 按曝光和点击口径分别解释 CTR、CVR、CTCVR 与获客成本。
- 核对成熟标签、归因窗、版位及花费，明确区分模型质量和策略联动。
- 给出分组分流、预算与用户护栏，说明等到何种统计信息才能决定扩量。

<a id="recommendation"></a>

## 推荐算法

能给推荐链路建立离线基线，说明数据、召回、排序和目标之间的真实取舍。

[网页备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html?direction=recommendation)

### 校招与实习

1. 按时间切分用户行为，跑热门推荐与双塔召回基线，记录 HR@K、覆盖率和冷启动切片。
2. 把点击、停留或转化拆成各自标签，做一个多任务权重对照并拉出两组失败样例。
3. 写出请求至曝光的链路和各阶段候选量，说明无历史用户如何得到首屏结果。

### 社招

1. 审计整链路样本生成与负采样，检查曝光选择偏差、跨端曝光、标签回传与未来特征泄漏。
2. 按场景拆多目标权重与护栏，分析序列长短、冷门内容和曝光集中度对线上结论的影响。
3. 建立离线回放、实验分流、成本和流量复盘，准备召回失效、排序超时与无候选的恢复措施。

### 相关资料

- 技术案例 · [抖音推荐怎样让万级行为历史进入排序](../technology/industrial-cases.md#douyin-long-sequence-cost) · [腾讯内容推荐中怎样缓解观看次数和时长的目标冲突](../technology/industrial-cases.md#tencent-ple-task-conflict) · [LLM 推荐怎样约束输出为真实片库条目](../technology/industrial-cases.md#scale-netflix-genrec-catalog)
- 开源实战 · [用 KuaiRec 比较热门基线与随机召回](../technology/open-source-labs.md#repro-kuairec-offline) · [用 MovieLens 训练双塔召回并检查冷启动](../technology/open-source-labs.md#lab-applied-tfrs-dual-tower) · [联合训练召回与评分，比较任务权重](../technology/open-source-labs.md#lab-applied-tfrs-multitask-balance)
- 专题练习 · [大模型与搜索](../topics/16-llm-search.md) · [大模型与广告](../topics/17-llm-ads.md) · [大模型与推荐](../topics/18-llm-recommendation.md) · [大模型与增长](../topics/19-llm-growth.md)

### 模拟面试

短视频首页引入长历史后，短期播放时长增长，七日回访率持平且新内容曝光下降。请提出问题定位、对照和后续迭代。

#### 追问

- 如何区分内容结构变化和用户真的更喜欢新模型？
- 时间切分之外，还应如何筛掉重复曝光和未来特征？
- 如何加入多样性或新内容目标，并对播放时长和留存设置护栏？

#### 自评要点

- 按用户、内容和时间解释三项指标差异，能演示同一会话怎样经过各阶段。
- 提供不含未来数据的离线验证与可比线上实验，分析小样本和长期信号问题。
- 说明候选覆盖、多目标权重和实时性取舍，给出遇到负向护栏时的回退阈值。

<a id="growth"></a>

## 用户增长与营销

能把预测响应和评估干预增量分开，设计可执行的实验、投放和长期效果验证。

[网页备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html?direction=growth)

### 校招与实习

1. 画出用户分流、领取和实际转化的漏斗，按随机化单位计算处理组和对照组的转化差。
2. 用公开或合成数据演练一次 Uplift 训练，写清训练集与随机留出，比较同预算下的增量。
3. 检查样本比例异常、置信区间和多指标看数，选一个可量化的投诉、退订或成本护栏。

### 社招

1. 为补贴或消息策略划分同用户重复曝光、同商家竞争、区域传播等干扰，明确随机化与聚类单位。
2. 把可触达、预算、频控和用户滞后反应纳入策略，只在保留随机流量上验收业务增量。
3. 区分净收入、留存与一次性激励效果，提前写判赢条件、样本量、风险阈值及停投策略。

### 相关资料

- 技术案例 · [重尾指标下的增长实验和方差缩减](../technology/industrial-cases.md#commerce-case-state) · [单车会员券怎样在预算约束下实时分配](../technology/industrial-cases.md#cn-case-meituan-coupon-budget) · [补贴把订单从一个商家移到另一个时怎么计算增量](../technology/industrial-cases.md#cn-case-canniuplift-interference)
- 开源实战 · [重算活动 A/B 实验的 SRM 与转化差](../technology/open-source-labs.md#lab-applied-ab-srm-proportions) · [用 Uplift 树画一条预算下的增量曲线](../technology/open-source-labs.md#lab-applied-causalml-uplift-tree) · [用 EconML 找出活动效果不同的两类用户](../technology/open-source-labs.md#lab-applied-econml-dml-heterogeneous)
- 专题练习 · [评测与安全](../topics/13-evaluation-and-safety.md) · [大模型与增长](../topics/19-llm-growth.md) · [大模型与营销](../topics/20-llm-marketing.md)

### 模拟面试

平台准备发放下单券，响应概率模型预估效果很强，但财务只认可增量利润。预算覆盖 10% 用户，同地区商户之间可能存在订单转移。请设计分配与实验。

#### 追问

- 怎样区分本来会买的人和因发券才会买的人？
- 当相邻商户或用户会互相影响时，随机化和置信区间如何改？
- 下单上涨但利润和七日复购变差时，如何决定投放阈值？

#### 自评要点

- 给出增量订单、利润及补贴成本的统一计算口径和处理分配方法。
- 检查干扰、样本比例、停看窗与置信区间，给出足以复核的实验步骤。
- 按预算和频控明确扩量决策，并保留长期留存和风险护栏。

<a id="risk"></a>

## 风控与内容安全

能针对低基率、滞后标签和业务成本建立风控或内容安全评测，并设计审核闭环。

[网页备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html?direction=risk)

### 校招与实习

1. 用时序切分快照建立简单风控基线，核对特征发生时间与标签回传的先后次序。
2. 画 PR 曲线和校准图，按固定复审容量选阈值，留出数据复查漏判、误伤和实际审核量。
3. 做一份分群错误表，包含结论、证据、版本、需要人工看的边界和后续回流方式。

### 社招

1. 定义自动放行、复审和拦截的成本与责任，按风险层级配置信心阈值、备用规则和申诉流程。
2. 围绕成熟标签、规则变化和客群迁移监控基率、得分漂移与分群表现，隔离训练回灌污染。
3. 准备在线影子评估与逐步放量，记录审核队列、延迟、误伤和风险损失，建立复审与回滚权限。

### 相关资料

- 技术案例 · [用账号和设备关系识别恶意账号](../technology/industrial-cases.md#commerce-case-gem) · [模型评分和业务规则如何一起做风控决策](../technology/industrial-cases.md#cn-case-zeus-feature-rule-boundary) · [支付反欺诈如何在极不平衡标签下校验拦截](../technology/industrial-cases.md#scale-stripe-fraud)
- 开源实战 · [用概率校准曲线核对风控分数的可靠性](../technology/open-source-labs.md#lab-applied-risk-calibration) · [按审核容量选风控阈值并做留出验证](../technology/open-source-labs.md#lab-applied-risk-precision-budget) · [CatBoost 检查类别编码与时间泄漏](../technology/open-source-labs.md#lab-applied-catboost-categorical-time)
- 专题练习 · [评测与安全](../topics/13-evaluation-and-safety.md) · [领域模型与研究设计](../topics/15-domain-models-and-research.md) · [大模型与增长](../topics/19-llm-growth.md) · [大模型与风控](../topics/21-llm-risk.md)

### 模拟面试

交易审核新增模型后漏拦减少，误拦增加且人工复核满载。拒付结果通常两周后才回传。请给出阈值调整和在线评估方案。

#### 追问

- 没有完整成熟标签时，哪些指标能先告警，哪些必须等待？
- 高价值用户与新用户的误拦成本差异怎样进入决策？
- 规则和模型同时更新时，如何核对谁引起了变化并保留人工复核？

#### 自评要点

- 明确标签成熟度、数据切分和可比基率，能说清偏差来源。
- 用业务成本和复核容量推导阈值，对不同流量切片同时报告风险与误伤。
- 提出影子或灰度验证、报警门槛和可审计回退，处理申诉与人工复核。

<a id="speech"></a>

## 语音与实时交互

能评估流式语音识别和合成，理解识别误差、对话轮次与端到端时延的关系。

[网页备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html?direction=speech)

### 校招与实习

1. 用公开音频跑一次 ASR 基线，先约定数字和标点的归一方式，再按字错率或词错率记分。
2. 比较整段识别和分段识别，收集切断词、热词识别失败和不同口音的样例。
3. 画出录音、端点检测、识别、生成和播放的时间线，测一次首个转写、最终转写和首段语音延迟。

### 社招

1. 按噪声、口音、网络抖动和短长会话建立离线与线上样本，制定分场景的识别准确率和延迟指标。
2. 明确端点阈值、打断信号与播放取消策略，检查半截转写发给下游时的状态和重复输出。
3. 在回放与真机上验证端到端延迟、重连和中断恢复，界定音频授权、隐私脱敏与日志保留。

### 相关资料

- 技术案例 · [Zipformer 的语音识别效率](../technology/industrial-cases.md#case-xiaomi-zipformer-asr) · [有产品名和方言时怎样评测语音识别](../technology/industrial-cases.md#cn-case-seed-asr-context) · [语音合成如何把内容、音色、时长和情绪拆开](../technology/industrial-cases.md#cn-case-indextts-duration-emotion)
- 开源实战 · [用 Zipformer 在 CPU 转写配套示例音频](../technology/open-source-labs.md#lab-zipformer-cpu-asr) · [用 JiWER 分解语音错误并统一文本规范](../technology/open-source-labs.md#lab-applied-jiwer-wer-cer) · [Vosk 流式识别的输入块与结果延迟](../technology/open-source-labs.md#lab-applied-vosk-streaming-latency)
- 专题练习 · [推理优化与在线服务](../topics/08-inference-and-serving.md) · [多模态理解与生成](../topics/12-multimodal.md) · [大模型与语音](../topics/22-llm-speech.md) · [大模型与客服](../topics/23-llm-service.md)

### 模拟面试

智能电话系统改用流式 ASR 后，整体字错率降低，呼叫方却经常被抢话，首响 P95 改善而投诉增加。怎样用可记录的信号定位并优化？

#### 追问

- 用什么事件区分太早判句末、太迟判开口和合成播放未及时停下？
- 怎样标注自然停顿、重叠说话和弱网络，并分切片验证？
- 兼顾回答时延与抢话率时，如何逐步放量并设置回滚条件？

#### 自评要点

- 时间线包含端点、首个与最终识别、下游响应、播放和取消。
- 检查字错率及切片对话指标，例如误端点、重叠率、打断响应和重连恢复。
- 给出可对照的真机或回放样本、时延分位数与一套可执行的放量阈值。

<a id="support"></a>

## 客服与对话系统

能把意图识别、政策检索、订单工具和转人工串成可核验的客服流程。

[网页备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html?direction=support)

### 校招与实习

1. 拿退款、物流和促销各几条典型对话画分流图，明确何时补问、查政策或转人工。
2. 为查询订单工具准备模拟数据，覆盖无权限、查不到、接口超时和重复请求。
3. 用同一批多轮对话评估意图、引用和解决情况，区分用户主动结束、真正解决与接管。

### 社招

1. 把政策版本、订单状态、会话状态和客服动作对齐，约束权限并为高风险变更加人审。
2. 构建离线多轮回放和人工标注，分别监控分类、检索、工具、接管和最终解决，保留失败轨迹。
3. 制定渠道分流和逐步上线计划，纳入重复咨询率、一次解决、投诉和人工工单积压，并写回退条件。

### 相关资料

- 技术案例 · [电商自助服务怎样把咨询和动作路由到一起](../technology/industrial-cases.md#cn-case-alime-service-intent) · [客服 Agent 怎么只修正会话里最早的错误](../technology/industrial-cases.md#cn-case-keeta-rsi-first-failure) · [订阅客服如何接入账单、订单与人工坐席](../technology/industrial-cases.md#case-evergent-connect)
- 开源实战 · [用 SGLang 跑一组受限枚举的客服路由](../technology/open-source-labs.md#lab-build-sglang-choice) · [检查 LangGraph 能否在进程重启后恢复两个会话](../technology/open-source-labs.md#lab-build-langgraph-reopen) · [用 Pydantic AI 的模型替身测试工具选用](../technology/open-source-labs.md#lab-build-pydantic-test-agent)
- 专题练习 · [RAG与检索](../topics/06-rag-and-retrieval.md) · [Agent与工具调用](../topics/07-agents-and-tool-use.md) · [评测与安全](../topics/13-evaluation-and-safety.md) · [大模型与客服](../topics/23-llm-service.md)

### 模拟面试

电商退款机器人上线后转人工率下降，但重复咨询与投诉上升。日志显示模型有时引用旧政策，也会在订单接口超时后重复提交申请。请给出整改和验证方案。

#### 追问

- 怎么确认转人工率降低是否对应真正的一次解决？
- 如何在政策改版和订单状态变化时保证回答用的是适用版本？
- 超时重试和转人工需要传递哪些信息，如何避免重复操作？

#### 自评要点

- 能把单轮答对与用户问题真正解决分开，提出跨会话追踪口径。
- 给出政策版本匹配、状态校验、幂等处理与人工接管的明确触发条件。
- 离线覆盖正常与失败路径，在线验证一次解决、回访、投诉和人工容量指标。

<a id="multimodal"></a>

## 多模态与生成

能定义图像、文档或视频任务的标注粒度，评估视觉错误怎样传到最终结构化结果。

[网页备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html?direction=multimodal)

### 校招与实习

1. 挑一类文档或图片，做带标注的输入集，分别核对文字、边界框和字段对应关系。
2. 比较一次辨识基线和多模态方案，分辨缩放、裁剪与提示变化导致的错误。
3. 用固定输出格式提交预测文件，手查长页、旋转、空白或遮挡样例并记录成本。

### 社招

1. 按模态、尺寸、清晰度和场景建立评测切片，对输入处理、编码器与生成阶段分别做消融。
2. 设计多图或长视频的裁剪、采样和缓存策略，区分视觉 Token 开销、定位质量与峰值时延。
3. 建立字段或片段级回归集，设置不确定时的人工审核，验收结构化准确率、拒答边界和数据更新可追溯性。

### 相关资料

- 技术案例 · [文档 OCR 怎样同时处理版面、表格和阅读顺序](../technology/industrial-cases.md#cn-case-paddle-layout-parsing) · [轻量 OCR 专用视觉模型怎样兼顾任务覆盖](../technology/industrial-cases.md#cn-case-hunyuan-ocr-vlm) · [CogVideoX 的文本到视频生成](../technology/industrial-cases.md#case-zhipu-cogvideox-video)
- 开源实战 · [PaddleOCR 文档预处理对照](../technology/open-source-labs.md#commerce-lab-paddleocr) · [运行 HunyuanOCR-1.5 单页文档解析](../technology/open-source-labs.md#repro-hunyuan-ocr-doc) · [用手工框重算 COCO AP50 与 AP75](../technology/open-source-labs.md#lab-applied-coco-ap-iou)
- 专题练习 · [推理优化与在线服务](../topics/08-inference-and-serving.md) · [多模态理解与生成](../topics/12-multimodal.md) · [评测与安全](../topics/13-evaluation-and-safety.md) · [代码模型与具身智能](../topics/14-code-and-embodied-models.md)

### 模拟面试

发票和合同抽取从 OCR 规则升级为视觉语言模型。纯文本页效果好，长文档却出现错列、页码引用错误和时延膨胀。如何拆分系统并验证上线？

#### 追问

- 如何衡量文字识别、阅读顺序、表格关系和业务字段各自的问题？
- 将长页裁块后，怎样避免跨块表格行失去上下文？
- 哪些字段应按置信度转人工，如何验证不同格式与扫描清晰度的影响？

#### 自评要点

- 按任务粒度定义正确标准，覆盖字段值、坐标或来源页，以及无答案处理。
- 能把编码、裁块、排序、生成和后处理分别验证并复核失败样本。
- 提出质量、输入 Token、P95 延迟和人工审核成本的共同验收规则。

<a id="applied_ml"></a>

## 应用机器学习

能以业务目标倒推样本、指标和基线，讲清时序泄漏、误差处置与模型上线后的监控。

[网页备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html?direction=applied_ml)

### 校招与实习

1. 画出需求、可获取特征和可验证标签，先写一个简单规则或统计基线。
2. 按时间与业务对象切分样本，组织一次留出评测并保留数据形状、版本和运行命令。
3. 用误差分桶检查弱项，选出至少三例具代表性的失败，说明下一轮优先改数据还是模型。

### 社招

1. 对齐业务动作、训练样本时间点与线上可取特征，引入特征缺失、观察偏差和分布变化的检查。
2. 比较规则、轻量模型和复杂模型的业务效用及资源消耗，分渠道和服务阶段确定启用条件。
3. 同时准备离线回放和线上观察，设业务护栏、数据校验、反馈标签回收与模型降级方案。

### 相关资料

- 技术案例 · [为什么外卖 ETA 不能只预测骑手行驶时间](../technology/industrial-cases.md#cn-case-meituan-delivery-eta) · [DeepETA 如何纠正路线引擎给出的到达时间](../technology/industrial-cases.md#scale-uber-eta) · [如何给训练和线上预测提供一致的特征定义](../technology/industrial-cases.md#scale-uber-feature-platform)
- 开源实战 · [用 MindSpore 在 CPU 训练 MNIST](../technology/open-source-labs.md#lab-mindspore-mnist-cpu) · [CatBoost 检查类别编码与时间泄漏](../technology/open-source-labs.md#lab-applied-catboost-categorical-time) · [用 Ray Data 处理带稳定 ID 的离线预测批次](../technology/open-source-labs.md#lab-build-ray-map-batches)
- 专题练习 · [Transformer与数学基础](../topics/01-transformer-and-math.md) · [评测与安全](../topics/13-evaluation-and-safety.md) · [领域模型与研究设计](../topics/15-domain-models-and-research.md) · [大模型与增长](../topics/19-llm-growth.md)

### 模拟面试

配送 ETA 的整体平均误差下降，晚高峰区域仍有很多严重低估，产品又希望减少反复改动 ETA。请设计数据、损失和上线方案。

#### 追问

- 如何定义需要特别处置的时段与地点，避免样本太少导致误判？
- 训练时可以看最终完成时间，哪些特征在线预测时还未知？
- 怎样评价覆盖率、预测稳定性和业务超时，什么情况下退回原来的规则？

#### 自评要点

- 明示从预测时点到标签成熟的时间定义，能找出与评测结果相关的泄漏风险。
- 同时给出基线、分群尾部误差与稳定性指标，能说明目标函数的业务含义。
- 包含可比较的回放、逐步部署、质量护栏和线上输入异常时的回退。
