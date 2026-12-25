# X 前沿文章与讨论

[网页筛选与收藏](https://pyramiding.github.io/llm-interview-warehouse/?view=discussions&discussion_category=frontier#library) · [查看全部中文笔记](discussions.md#discussions-frontier) · [回到仓库首页](../README.md)

2026 年 12 月选读，共 34 条。点作者看 X 原帖，点问题看中文笔记、跟帖和来源备注。日期按 UTC 记到发帖日，查阅于 12 月 25 日。

[长期记忆与自进化（5）](#x-memory) · [编程 Agent 与工具设计（7）](#x-coding) · [Agentic RL 与预训练（5）](#x-training) · [模型与产品争论（4）](#x-debates) · [LLM Infra 与推理成本（5）](#x-infra) · [具身智能、视频与世界模型（8）](#x-world)

## 三条阅读路线

- **老系统只有 API，还要接 MCP 吗？** [yan5xu 的文章](https://x.com/yan5xu/status/2134976432480944478) → [Jeff 追问谁来做适配](https://x.com/midshipman/status/2135471334255722924) → [作者答复](https://x.com/yan5xu/status/2135560888568730081)。再读[规范](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)，看看哪些是协议要求，哪些可以由团队自己选。
- **模型写下笔记到底有没有用？** [Chasen 讲记忆整理](discussions.md#disc268) → [Noeri 举了一个测试漏检的例子](discussions.md#disc271) → [DejaVuBench 换成连续任务](discussions.md#disc269)。对照看两项结果，重复探索少了多少，最终又多做对了多少题。
- **推理速度的数字能照搬吗？** [Kimi 的两种配置](discussions.md#disc291) → [DeepSeek 的前缀缓存](discussions.md#disc289) → [GLM 的循环层](discussions.md#disc290)。如果应用里每个会话的前缀都不同，哪些结果得重新测？

## 怎么看来源

本期 26 条已读 X 主帖。另有 8 条的 X 公开页只显示导语或限制阅读全文，标为「已读公开摘录」。遇到登录提示时，可以先读论文、团队博客或公开文字版。转载与原文按同一来源处理。

署名提问可在对应回帖中查到。笔记中的复测建议由本目录整理，所列实验数字沿用作者或团队公布的条件，未经本仓库独立复跑。

<a id="x-memory"></a>

## 长期记忆与自进化

先区分三件事。记住上次的办法、这次做得更好、下次更会改进自己，各自需要什么证据？

| 日期 | X 原帖 | 中文笔记与讨论 | 延伸阅读 |
|---|---|---|---|
| 12-19 | [samsja · 研究发布](https://x.com/samsja19/status/2134162201263099965) | [INTELLECT-4 的收益，有多少来自 Prime Agent？](discussions.md#disc272) | [INTELLECT-4 报告 PDF](https://www.primeintellect.ai/papers/intellect-4.pdf) |
| 12-18 | [Pan Lu · 案例复盘](https://x.com/lupantech/status/2134002479260127273) | [1390 项测试全过，Noeri 的 Agent 为什么还要启动服务？](discussions.md#disc271) | [Noeri 案例与评测](https://noeri.ai/blog/self-improvement-unlocks-continual-learning/) |
| 12-14 | [Chasen · 中文长文](https://x.com/chasen_liao/status/2132405033723379929) | [Agent 的记忆过期了，谁来提醒它忘掉？](discussions.md#disc268) | [Anthropic 原文](https://www.anthropic.com/research/components-of-agent-memory) |
| 12-08 | [Dongyang Fan · 论文串帖](https://x.com/dyfan22/status/2130322811558170949) | [DejaVuBench 里，少走弯路为什么不一定能多做对题？](discussions.md#disc269) | [DejaVuBench 论文](https://arxiv.org/abs/2612.10884) |
| 12-04 | [Anja Šurina · 论文串帖](https://x.com/AnjaSurina/status/2128872532161814638) | [Waiting for Gödel 怎样测出 Agent 更会改进自己了？](discussions.md#disc270) | [Waiting for Gödel 论文](https://arxiv.org/abs/2612.06167) |

<a id="x-coding"></a>

## 编程 Agent 与工具设计

从一次真实失败出发，顺着复现、验收、成本和工具接口读下去。

| 日期 | X 原帖 | 中文笔记与讨论 | 延伸阅读 |
|---|---|---|---|
| 12-23 | [Boris Cherny · 实践串帖](https://x.com/bcherny/status/2135821781680509089) | [Boris Cherny 把哪些维护任务交给 Claude Code 定时跑？](discussions.md#disc277) | [第一帖 · 云端项目](https://x.com/bcherny/status/2135821783450460597) |
| 12-22 | [MiniMax Code · 团队问答](https://x.com/MiniMax_Code/status/2135337260170268823) | [MiniMax Code 压缩上下文时，为什么要尽量保住前缀？](discussions.md#disc278) | [MiniMax Code 论文](https://arxiv.org/abs/2612.13801) |
| 12-21 | [yan5xu · 中文长文](https://x.com/yan5xu/status/2134976432480944478) | [从 CLI 回到 MCP，参数检查和轮询交给谁做？](discussions.md#disc300) | [Jeff 的追问](https://x.com/midshipman/status/2135471334255722924) |
| 12-18 | [Ben Holmes · 工程长文](https://x.com/BHolmesDev/status/2133925534094491979) | [Warp 怎么从失败会话里找出该改的配置？](discussions.md#disc273) | [Warp 实作教程](https://www.warp.dev/blog/build-self-improving-software-factory) |
| 12-16 | [Uber Engineering · 工程长文](https://x.com/UberEng/status/2133247173173408237) | [Uber 的 Go 榜上七个模型并列，成本为何差出五倍多？](discussions.md#disc275) | [UberBench 评分说明](https://www.uber.com/bb/en/blog/uber-swe-benchmark/) |
| 12-15 | [Addy Osmani · 工程长文](https://x.com/addyosmani/status/2132737146096353512) | [10 秒跑完 36 场滑雪，Claude Code 怎么发现玩法漏洞？](discussions.md#disc274) | [Claude Code 团队谈验证](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) |
| 12-07 | [Andrew Ng · 课程讨论](https://x.com/AndrewYNg/status/2130005290460541181) | [模型升级后，哪些工具和提示词可以删掉？](discussions.md#disc276) | [课程说明](https://community.deeplearning.ai/t/new-course-agent-harness-engineering-build-an-agent-by-wrapping-an-llm-with-a-harness/896782) |

<a id="x-training"></a>

## Agentic RL 与预训练

沿着一道训练题检查题面、奖励和评测。参考解通过以后，仍要想办法找出能骗过打分器的反例。

| 日期 | X 原帖 | 中文笔记与讨论 | 延伸阅读 |
|---|---|---|---|
| 12-20 | [Reflection · 实验复盘](https://x.com/reflection_ai/status/2134699959396204627) | [Beam 通过了测试，怎样知道它真的学会修代码？](discussions.md#disc280) | [Beam 1.0 实验记录](https://reflection.ai/blog/customize-beam-codebase) |
| 12-15 | [Base Labs · 技术串帖](https://x.com/baselabs/status/2132951518064378317) | [Nibbling 训练时，为什么给长任务单开一条队列？](discussions.md#disc281) | [Nibbling 训练长文](https://labs.baseten.co/articles/nibbling-open-source-post-training) |
| 12-13 | [Guohao Li · 研究复盘](https://x.com/guohao_li/status/2132047396985037154) | [SETA 怎么把一条技术问答变成可打分的终端任务？](discussions.md#disc279) | [SETA 任务生成流程](https://camel-ai.org/blogs/seta-scaling-environments-for-terminal-agents) |
| 12-07 | [Reflection · 技术串帖](https://x.com/reflection_ai/status/2130038467321380880) | [只改代码怎么排版，Beam 2.0 和 Amazon Ergo 就会换位？](discussions.md#disc282) | [Beam 2.0 预训练报告](https://reflection.ai/blog/pretraining-beam2) |
| 12-01 | [Sebastian Raschka · 架构点评](https://x.com/rasbt/status/2127808898597900493) | [Olmicro 放出 1707 个训练检查点，能用来研究什么？](discussions.md#disc283) | [Ai2 模型与检查点](https://allenai.org/blog/olmicro) |

<a id="x-debates"></a>

## 模型与产品争论

把作者、回应者和各自的比较条件放在一起。投产成本、模型成本和用户感受到的质量是三个不同的问题。

| 日期 | X 原帖 | 中文笔记与讨论 | 延伸阅读 |
|---|---|---|---|
| 12-23 | [François Chollet · 观点交锋](https://x.com/fchollet/status/2135569365575844226) | [直接读字节要多花多少算力？Chollet 和 Ponti 的比较条件不同](discussions.md#disc284) | [Ponti 的反例](https://x.com/PontiEdoardo/status/2135574863410499922) |
| 12-21 | [Jarrod Watts · 产品讨论](https://x.com/jarrodwatts/status/2134843440236302581) | [Astra 能提示刚才哪里做错了，第一遍为什么没改好？](discussions.md#disc285) | [Sam Altman 直接回复](https://x.com/sama/status/2134874877882703913) |
| 12-19 | [Raymond × 王铁震 · 中文访谈](https://x.com/gentlemanzhao/status/2134278664464544018) | [开放权重给谁带来了收益？王铁震谈模型、部署和授权](discussions.md#disc286) | [访谈公开文字版](https://digest.hustwj.com/articles/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%B9%B4%E7%BB%88%EF%BC%9A%E4%B8%AD%E7%BE%8E%E6%A8%A1%E5%9E%8B%E5%B7%AE%E8%B7%9D%E5%8F%98%E5%A4%A7%EF%BC%9F%E5%BC%80%E6%BA%90%E7%AD%96%E7%95%A5%E5%A4%B1%E6%95%88%EF%BC%9F%E8%87%B3%E6%9A%97%E6%97%B6%E5%88%BB%EF%BC%9F) |
| 12-02 | [Addy Osmani · 观点长文](https://x.com/addyosmani/status/2128026328871952420) | [如果实现便宜了十倍，团队应该多写十倍功能吗？](discussions.md#disc287) | [Semanalia 逐项核对](https://semanalia.com/posts/002-osmani/) |

<a id="x-infra"></a>

## LLM Infra 与推理成本

看数字之前先找分母。每人、每卡、每美元分别对应交互速度、资源吞吐和预算。

| 日期 | X 原帖 | 中文笔记与讨论 | 延伸阅读 |
|---|---|---|---|
| 12-23 | [vLLM · 技术串帖](https://x.com/vllm_project/status/2135740619331125483) | [GLM-5.4 中间 28 层跑两遍，KV 缓存也要存两份吗？](discussions.md#disc290) | [vLLM 缓存设计与实测](https://vllm.ai/blog/2026-12-23-glm54-day0) |
| 12-23 | [Michelle Chen · 工程实测](https://x.com/michellechen/status/2135836649556681213) | [Cloudflare 把推理拆成四段，省下的时间去了哪里？](discussions.md#disc288) | [Cloudflare 架构与结果](https://blog.cloudflare.com/tepd-disaggregation/) |
| 12-23 | [LMSYS · 工程实测](https://x.com/lmsysorg/status/2135823645364933104) | [DeepSeek 前缀命中率设在 93%，混入新会话后还快吗？](discussions.md#disc289) | [LMSYS 完整实验](https://www.lmsys.org/blog/2026-12-23-deepseek-v41-flash-h200-1p1d) |
| 12-16 | [vLLM · 成本实测](https://x.com/vllm_project/status/2133278991218065489) | [Kimi K3.1 Pro 每人每秒 335 token，和每美元 6308 万 token 能同时拿到吗？](discussions.md#disc291) | [MI355X 配置对照表](https://vllm.ai/blog/2026-12-16-kimi-k31-pro-di-mi355x) |
| 12-04 | [Sebastian Raschka · 个人实测](https://x.com/rasbt/status/2128877203689521377) | [Qwen4 在 DGX Spark 上生成快了 4.8 倍，读提示词呢？](discussions.md#disc292) | [作者测试表](https://sebastianraschka.com/blog/2026/good-morning-qwen4.html) |

<a id="x-world"></a>

## 具身智能、视频与世界模型

先看演示，再查计时方式、训练分布和失败条件。涉及控制和生成的条目都附了可以复测的问题。

| 日期 | X 原帖 | 中文笔记与讨论 | 延伸阅读 |
|---|---|---|---|
| 12-23 | [Nick Blauch · 论文解读](https://x.com/nmblauch/status/2135789613675676006) | [FOVI-Dex 把画面边缘看得更粗，会不会漏掉运动物体？](discussions.md#disc295) | [FOVI-Dex 论文](https://arxiv.org/abs/2612.35975) |
| 12-22 | [Irmak Guzey · 论文解读](https://x.com/irmakkguzey/status/2135446169710968987) | [SlotWorld 怎样用少量物体表示向前预测几百步？](discussions.md#disc301) | [SlotWorld 论文](https://arxiv.org/abs/2612.32619) |
| 12-22 | [Bo Ai · 论文串帖](https://x.com/BoAi0110/status/2135446165957292231) | [CORES 换了夹爪，策略会从抓取改成推吗？](discussions.md#disc296) | [CORES 论文](https://arxiv.org/abs/2612.31577) |
| 12-16 | [Physical Intelligence · 研究发布](https://x.com/physical_int/status/2133217799464165405) | [π₁ 所说的近七分钟，到底是谁在计时？](discussions.md#disc293) | [π₁ 评测方法](https://www.pi.website/blog/pi1) |
| 12-16 | [AI at Meta · 产品讨论](https://x.com/AIatMeta/status/2133323393197887676) | [Muse Video 2 能续接镜头，人物能一直保持一致吗？](discussions.md#disc297) | [Meta 生成示例](https://research.meta.ai/blog/muse-video2-and-image2) |
| 12-15 | [Josh Gruenstein · 原型讨论](https://x.com/joshgruenstein/status/2132690652102037679) | [Skydive 隔着界面操作机械臂，换个视角还能做吗？](discussions.md#disc294) | [OpenAI 产品说明](https://openai.com/index/meet-skydive/) |
| 12-14 | [SenseTime · 产品发布](https://x.com/SenseTime_AI/status/2132476772667343016) | [商汤 Code2Video 能不能只改镜头，保留物体原来的运动？](discussions.md#disc298) | [商汤中文发布说明](https://www.sensetime.com/cn/news/sensenova-6-9-flash-launch-20261214-1902) |
| 12-07 | [Minhyuk Hwang · 论文串帖](https://x.com/sisyphm/status/2129857002142851312) | [PokéWorld 如何判断模型真的记得很早以前的选择？](discussions.md#disc299) | [PokéWorld 论文](https://arxiv.org/abs/2612.07628) |
