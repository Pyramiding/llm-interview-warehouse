# 2026 年 12 月大模型前沿选读

[仓库首页](../../README.md) · [土豆姐的 pstack 教程](lauren-tan-pstack.md) · [来源目录](../source-catalog.md)

[按公司找面经](../interviews/frontier-cases.md#companies) · [跳到 10 个动手实验](#labs) · [网页版筛选全部实验](https://pyramiding.github.io/llm-interview-warehouse/?view=resources&q=%E5%89%8D%E6%B2%BF%E5%AE%9E%E6%88%98#library)

截至 12 月 16 日，选了 24 篇当月首发的预印本，按 10 个面试方向整理。日期取 arXiv 初次提交日，修订日另列。每篇核对了摘要和版本信息，文中的对照实验是复习建议，论文结果尚未独立复现。

按岗位选一条阅读路线。

- **Agent 开发** · 先用 [pstack 动手练习](lauren-tan-pstack.md#pstack-lab) 复现一次竞态，再看[行为验收](#coding)、[长期记忆](#memory)和[搜索 Agent](#search)。
- **模型训练与 Infra** · 从[强化学习](#agent-rl)梳理训练信号，再看[解码](#decoding)和[显存与调度](#infra)里的计算预算。
- **语音与多模态** · 先画[全双工语音](#voice)的事件时间线，再看[流式视频](#multimodal)和[世界模型](#world)怎样对齐观测与动作。

| 方向 | 适合带进面试的问题 | 题解 |
| --- | --- | --- |
| [编程智能体的行为验收](#coding) | 代码能跑，离交付还差几步？ | [B19](../topics/14-code-and-embodied-models.md#b19) |
| [长期记忆与多智能体通信](#memory) | 少调用工具，能证明 Agent 学会了经验吗？ | [G93](../topics/07-agents-and-tool-use.md#g93) |
| [搜索 Agent 与检索评测](#search) | 一次搜索涨分，改进来自检索、规划还是评测环境？ | [R19](../topics/06-rag-and-retrieval.md#r19) |
| [长任务强化学习与规划](#agent-rl) | 判题反馈失去区分度时，先改题、改技能还是改模型？ | [A19](../topics/04-alignment-and-rl.md#a19) |
| [测试时搜索与扩散语言模型](#decoding) | 一次生成已经出错，还能在哪里保留其他选择？ | [T19](../topics/11-reasoning-and-test-time-compute.md#t19) |
| [训练显存、循环调度与投机解码](#infra) | 算力相同，瓶颈怎样从显存转到数据搬运和调度？ | [I19](../topics/08-inference-and-serving.md#i19) |
| [全双工语音与表达力蒸馏](#voice) | 一边说话一边办事，怎样量出体验和执行的差别？ | [SP19](../topics/22-llm-speech.md#sp19) |
| [流式视频、可编辑生成与电商视觉](#multimodal) | 同一个多模态模型，为什么换个场景就要换验收指标？ | [V19](../topics/12-multimodal.md#v19) |
| [具身智能与动作条件世界模型](#world) | 画面看着合理，是否真的响应了动作？ | [B20](../topics/14-code-and-embodied-models.md#b20) |
| [自主科研与自我改进评测](#science) | 一次超过已知结果，怎样确认有新的研究贡献？ | [X19](../topics/15-domain-models-and-research.md#x19) |

<a id="labs"></a>

## 前沿实战

10 个小实验各配两道面试题和两篇延伸阅读。新增的 20 篇预印本里，17 篇在 12 月首发，另外 3 篇补充验证器和语音交互的研究背景。下表的代码均使用合成输入，适合检查计算方法和反例，不能用来比较真实模型的性能。

把任一篇里的 Python 代码复制到空文件 `lab.py`，执行 `python3 lab.py` 即可核对文中的输出。使用 Python 3.10 或更高版本，无需下载模型或安装依赖。

| 动手主题 | 先猜结果，再跑代码 | 新题与解析 |
| --- | --- | --- |
| [编程 Agent 的补丁预算](frontiers/coding.md) | 两次测试机会，先跑哪两个补丁？ | [B21](../topics/14-code-and-embodied-models.md#b21) · [B22](../topics/14-code-and-embodied-models.md#b22) |
| [长期记忆里的更正与撤回](frontiers/memory.md) | 迟到的旧消息会覆盖新偏好吗？ | [G94](../topics/07-agents-and-tool-use.md#g94) · [G95](../topics/07-agents-and-tool-use.md#g95) |
| [搜索 Agent 的自进化与归因](frontiers/search.md) | 搜索策略改了两处，哪一处真正有用？ | [R20](../topics/06-rag-and-retrieval.md#r20) · [R21](../topics/06-rag-and-retrieval.md#r21) |
| [Agentic RL 的有效采样与动作奖励](frontiers/agent-rl.md) | 成功率相同，哪批轨迹更值得训练？ | [A20](../topics/04-alignment-and-rl.md#a20) · [A21](../topics/04-alignment-and-rl.md#a21) |
| [测试时搜索与验证器选优](frontiers/decoding.md) | 一次采四个候选，答案是谁选对的？ | [T20](../topics/11-reasoning-and-test-time-compute.md#t20) · [T21](../topics/11-reasoning-and-test-time-compute.md#t21) |
| [LLM Infra 的 KV 分页与预取](frontiers/infra.md) | 共享 30 个 token，究竟能省多少显存？ | [I20](../topics/08-inference-and-serving.md#i20) · [I21](../topics/08-inference-and-serving.md#i21) |
| [全双工语音的打断与恢复](frontiers/voice.md) | 服务端已经停了，用户怎么还听到旧回复？ | [SP20](../topics/22-llm-speech.md#sp20) · [SP21](../topics/22-llm-speech.md#sp21) |
| [流式视频的短事件评测](frontiers/multimodal.md) | 三次闪烁报了四次，召回率怎么算？ | [V20](../topics/12-multimodal.md#v20) · [V21](../topics/12-multimodal.md#v21) |
| [动作条件世界模型的反事实测试](frontiers/world.md) | 画面很准，为什么换了动作也不动？ | [B23](../topics/14-code-and-embodied-models.md#b23) · [B24](../topics/14-code-and-embodied-models.md#b24) |
| [自主科研中的筛选偏差](frontiers/science.md) | 连试 20 个方案，最好的那个可信吗？ | [X20](../topics/15-domain-models-and-research.md#x20) · [X21](../topics/15-domain-models-and-research.md#x21) |

想集中练 Agent 系统，可以连做四题。先用[长期记忆](frontiers/memory.md)排查时间泄漏，再用[搜索自进化](frontiers/search.md)验证策略改动，接着算 [Agentic RL](frontiers/agent-rl.md) 的有效采样，最后用 [LLM Infra](frontiers/infra.md) 估一次缓存开销。

<a id="coding"></a>

## 编程智能体的行为验收

**代码能跑，离交付还差几步？**

- [Spec2Repo](https://arxiv.org/abs/2612.13254)（12 月 8 日，9 日修订）从行为规格和空目录开始，按公开接口检验每项能力。跨组件交接处即使只漏一个条件，也可能让整项任务失败。
- [Dragstrip](https://arxiv.org/abs/2612.21036)（12 月 13 日）把 OpenMP 程序改写为 CUDA 后，在隐藏输入上检查正确性。计时范围包括主机计算和数据搬运，并统计达到目标加速比的任务占比。

论文里有两个容易混用的分母。Spec2Repo 的 150 个任务覆盖五种语言，作者报告最佳模型完成了 73.2% 的能力项，整题解决率只有 8.7%。Dragstrip 在 H100 上测 258 个程序，通过率最高的四种配置都能做对 95% 至 97% 的题，达到十倍加速的题目占比却从 29% 到 59% 不等。

把一个需求拆成三项对外承诺，提前写好每项必须通过的检查。先看一共有多少任务全部过关，再看通过且达到速度目标的任务占比。换成更快的实现后，要把数据搬运时间也算进去。

[对照题解与追问 · B19](../topics/14-code-and-embodied-models.md#b19) · [动手实验 · 两次测试机会，先跑哪两个补丁？](frontiers/coding.md)

<a id="memory"></a>

## 长期记忆与多智能体通信

**少调用工具，能证明 Agent 学会了经验吗？**

- [DejaVuBench](https://arxiv.org/abs/2612.10884)（12 月 7 日）用跨任务迁移和同一任务反复尝试两种设置，观察记忆在规则改变、无关打断和不同随机种子下是否仍有效。
- [Trainium 代码记忆实验](https://arxiv.org/abs/2612.04978)（12 月 3 日）固定形式化验收条件，用求解消耗的输出 token 衡量搜索成本。任务相关示例的收益要连同读入示例的开销一起算。
- [LatentCommBench](https://arxiv.org/abs/2612.03355)（12 月 2 日，12 日修订）比较传文本和传隐藏状态或 KV 缓存。将共享输入与各自掌握独立证据两类任务分开，统一核算正确率、延迟和通信量。

两项结果可以放在一起看。DejaVuBench 的长期任务流中，外部记忆降低了探索成本，成功率却没有稳定提高。Trainium 实验固定了验收条件，关注找到合格实现需要生成多少 token。面试时先确认对方更关心哪一个目标。

用同一组新任务比较无记忆、相关记忆和等长无关记忆。再把部分旧规则改掉，观察失败是否集中在规则切换后。若采用多智能体，把发出的消息打乱，查看接收方还能答对多少。

[对照题解与追问 · G93](../topics/07-agents-and-tool-use.md#g93) · [动手实验 · 迟到的旧消息会覆盖新偏好吗？](frontiers/memory.md) · [相关面经](../interviews/frontier-cases.md#memory)

<a id="search"></a>

## 搜索 Agent 与检索评测

**一次搜索涨分，改进来自检索、规划还是评测环境？**

- [SearchEvo](https://arxiv.org/abs/2612.15230)（12 月 9 日）固定评测端，依次检查检索工具、证据记忆、循环控制和研究规划。只在练习任务上改动执行流程，减少对评测集的适配。
- [Search-Engine Bench](https://arxiv.org/abs/2612.16984)（12 月 10 日）让编程智能体构建检索系统。公开验证查询供调试，私有查询检验泛化，同时测量检索效果、延迟和资源消耗。

冻结查询与语料快照，做两组替换实验。一组固定规划只换召回，一组回放同一批召回结果只换规划。最后看新查询上的引用正确率、延迟和成本。

[对照题解与追问 · R19](../topics/06-rag-and-retrieval.md#r19) · [动手实验 · 搜索策略改了两处，哪一处真正有用？](frontiers/search.md) · [相关面经](../interviews/frontier-cases.md#evolution)

<a id="agent-rl"></a>

## 长任务强化学习与规划

**判题反馈失去区分度时，先改题、改技能还是改模型？**

- [ArtRL](https://arxiv.org/abs/2612.21970)（12 月 14 日）利用执行轨迹改写过难或过易的训练任务，另由看不到参考解的智能体编写验证器，检查改写后的任务能否可靠评分。
- [CoGrow](https://arxiv.org/abs/2612.18192)（12 月 11 日，14 日修订）规划器拆任务，控制器执行技能。先定位瓶颈并训练控制器，局部学习停滞时再修改规划流程和技能划分。
- [CoWISE](https://arxiv.org/abs/2612.18226)（12 月 11 日）让世界模型预测动作后果，智能体据此修正动作。用任务结果学习应该表达的环境信息及表达形式。

在 Terminal-Bench 2.1 上，ArtRL 作者报告 Qwen3.5-9B 的起点为 22.2%，固定任务强化学习后为 31.0%，在线改写任务后为 40.2%。评估改写带来的额外增益，应比较后两组，相差 9.2 个百分点。

从一条失败轨迹找出第一次偏离目标的位置。分别问任务是否清楚、规划器是否给出了可执行的子目标、执行器是否看到了关键信息。保留原题和未见题，检验修正后能否迁移。

[对照题解与追问 · A19](../topics/04-alignment-and-rl.md#a19) · [动手实验 · 成功率相同，哪批轨迹更值得训练？](frontiers/agent-rl.md) · [相关面经](../interviews/frontier-cases.md#agent-rl)

<a id="decoding"></a>

## 测试时搜索与扩散语言模型

**一次生成已经出错，还能在哪里保留其他选择？**

- [FLEx](https://arxiv.org/abs/2612.21487)（12 月 14 日）结合独立采样与参考失败尝试的两组 logits 做对比解码，研究如何利用错误线索并保持候选多样性。
- [SC-dLLM](https://arxiv.org/abs/2612.16310)（12 月 10 日）把自回归模型转换为分块去噪模型。高置信位置提交离散 token，仍有疑问的位置保留连续状态，下一轮继续修正。

FLEx 在多次尝试之间使用失败信息，SC-dLLM 在一个生成块内延后部分位置的决定。两项工作的计算单位不同。比较时同时记录完整前向次数、生成耗时、验证成本和最终正确率。

[对照题解与追问 · T19](../topics/11-reasoning-and-test-time-compute.md#t19) · [动手实验 · 一次采四个候选，答案是谁选对的？](frontiers/decoding.md)

<a id="infra"></a>

## 训练显存、循环调度与投机解码

**算力相同，瓶颈怎样从显存转到数据搬运和调度？**

- [NexTron](https://arxiv.org/abs/2612.20313)（12 月 12 日）把持久训练状态放在主机内存，GPU 高带宽显存容纳当前计算集。用搬运与计算重叠减少等待，需同时测量主机带宽与重计算开销。
- [LoopServe](https://arxiv.org/abs/2612.20507)（12 月 13 日）在 token 内按循环步调度共享权重的 Transformer。深度可变时，调度器要跟踪每个请求走到哪一步及对应的 KV 状态。
- [VistaSpec](https://arxiv.org/abs/2612.14598)（12 月 9 日）研究长程图文交互中投机解码越跑越慢的问题，分别处理草稿模型缓存的位置间隙和历史图像带来的特征偏移。

准备三张图。训练看主机传输与 GPU 计算是否重叠，循环模型看不同计算深度请求的排队时间，多模态对话按轮次看草稿接受率和缓存长度。每张图都要标明硬件、负载与精度。

[对照题解与追问 · I19](../topics/08-inference-and-serving.md#i19) · [动手实验 · 共享 30 个 token，究竟能省多少显存？](frontiers/infra.md) · [相关面经](../interviews/frontier-cases.md#infra)

<a id="voice"></a>

## 全双工语音与表达力蒸馏

**一边说话一边办事，怎样量出体验和执行的差别？**

- [X-Live](https://arxiv.org/abs/2612.14829)（12 月 9 日）用两个分支并行生成语音回复和工具控制信号。异步任务执行期间还要能接受追问、继续对话并跟踪任务结果。
- [WaveRL](https://arxiv.org/abs/2612.18324)（12 月 11 日）让语音教师模型对学生生成的波形重新编码并评分，绕开语音词表不一致的问题，再联合语义与质量约束做强化学习。

X-Live 作者在自建的 AsyncVoiceBench 上报告，异步任务一次成功率为 47.0%，其比较中最高的外部基线为 23.0%。这个数字衡量的是该基准中的任务表现，听感和响应时间仍要单列。

给同一段话加一次改口和一次后台延迟。逐项记录用户说完到首音的时间、打断是否生效、任务最终状态和听感。语气再自然，也要检查关键内容有没有说错。

[对照题解与追问 · SP19](../topics/22-llm-speech.md#sp19) · [动手实验 · 服务端已经停了，用户怎么还听到旧回复？](frontiers/voice.md)

<a id="multimodal"></a>

## 流式视频、可编辑生成与电商视觉

**同一个多模态模型，为什么换个场景就要换验收指标？**

- [StreamJIT](https://arxiv.org/abs/2612.15490)（12 月 9 日）连续观察时提前准备候选答案，另行决定何时提醒。评测覆盖重复事件、提醒过密和目标事件始终没有发生的情况。
- [Qwen-SVG](https://arxiv.org/abs/2612.15631)（12 月 9 日）用可执行代码描述文字、图形、运动和音频，再通过渲染器还原内容。可分开检查代码能否执行、语义是否正确和局部修改的影响。
- [JoyAI-Retail-VL](https://arxiv.org/abs/2612.16321)（12 月 10 日）在商品图文场景里联合训练视觉搜索、购物辅助与质量检查等能力。多种模型规格对应不同的时延和并发预算。

视频提醒按整条请求检查时机和次数。可执行表示要测局部修改后无关部分是否保持稳定。商品图文可用外观接近、规格不同的样本检验属性识别，再按延迟预算选择模型。

[对照题解与追问 · V19](../topics/12-multimodal.md#v19) · [动手实验 · 三次闪烁报了四次，召回率怎么算？](frontiers/multimodal.md)

<a id="world"></a>

## 具身智能与动作条件世界模型

**画面看着合理，是否真的响应了动作？**

- [Echo-RoboWorld](https://arxiv.org/abs/2612.18985)（12 月 11 日）生成视频保留原始动作指令和来源。利用固定、反转动作等反事实对照，检查画面是否随动作变化，任务成功须另行验证。
- [WM4VLA](https://arxiv.org/abs/2612.17132)（12 月 10 日，11 日修订）先预测动作开始执行时的观测，再让视觉语言动作模型规划下一段动作。预测本身也耗时，因此会改变需要预测的时间跨度。

同一初始画面下改变动作，记录生成结果变化。随后画出采集、预测、规划和执行的时间线。假设预测花 30 毫秒、规划花 70 毫秒，且两步串行无其他延迟，目标观测应对齐 100 毫秒后的执行时刻。

[对照题解与追问 · B20](../topics/14-code-and-embodied-models.md#b20) · [动手实验 · 画面很准，为什么换了动作也不动？](frontiers/world.md)

<a id="science"></a>

## 自主科研与自我改进评测

**一次超过已知结果，怎样确认有新的研究贡献？**

- [OpenPhysics-Bench](https://arxiv.org/abs/2612.18501)（12 月 11 日）把开放物理问题已有的文献结果作为参照，以程序检查、专家复核和实验轨迹审计衡量新结果，区分达到已知水平和推进边界。
- [RSI-Compass](https://arxiv.org/abs/2612.18769)（12 月 11 日）分开测量独立研究、从经验改进，以及改进机制能否继续改进。评测特别关注任务泄漏、迁移和跨轮次增益。

OpenPhysics-Bench 的 50 个任务中有 41 个开放问题。论文在每题 6 小时的预算下评估多种模型与执行环境组合，报告其中 30 个开放问题出现超越既有参考值的进展。“超过参考值”和“完整解决开放问题”是两种不同的结论。

分别列出原始条件、文献里的已知结果、程序能确认的命题和仍需专家判断的部分。把每一轮学到的策略拿到未接触的任务上比较，才有证据讨论迁移。

[对照题解与追问 · X19](../topics/15-domain-models-and-research.md#x19) · [动手实验 · 连试 20 个方案，最好的那个可信吗？](frontiers/science.md)

## 把论文讲成一次实验

选一个指标，先说清分母。比如 100 个编程任务中有 90 个结果正确，其中 45 个同时满足时延目标。正确率为 90%，全部任务中满足正确性和时延两项要求的比例为 45%，在正确任务中达标的比例为 50%。面试时把三者分开，接着说明你会优先分析哪一批失败。

更多练习见 [Skill 盲评](../topics/07-agents-and-tool-use.md#g91) 和 [夜间任务的停止条件](../topics/07-agents-and-tool-use.md#g92)。
