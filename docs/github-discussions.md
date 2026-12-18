# GitHub 话题索引

[GitHub Trending 项目与涨星记录](github-trending.md)

[在网页筛选这 50 条话题](https://pyramiding.github.io/llm-interview-warehouse/?view=discussions&platform=GitHub#library) · [全部来源](discussions.md) · [仓库首页](../README.md)

点标题读中文摘要和讨论焦点，点来源看原帖。日期按发帖或创建 PR 的时间排列，合并时间见条目备注。
提案记录的是作者的建议。PR 已合并只说明代码进入了目标分支，具体版本是否包含该改动还要查发布记录。

[模型与评测（6）](#github-models) · [Agent 与编程（11）](#github-agents) · [算力与推理（10）](#github-infra) · [产品与业务（1）](#github-applications) · [算法与研究（10）](#github-research) · [开源与协作（12）](#github-opensource)

<a id="github-models"></a>

## 模型与评测

[在网页看这一组](https://pyramiding.github.io/llm-interview-warehouse/?view=discussions&platform=GitHub&discussion_category=models#library)

| 日期 | 话题 | 来源 | 相关链接 |
|---|---|---|---|
| 2026-12-14 | [补丁行为对了，却没猜中测试指定的函数名，该扣分吗？](discussions.md#disc197) | [SWE-bench/SWE-bench · 评测复核 #744](https://github.com/SWE-bench/SWE-bench/issues/744) | — |
| 2026-12-07 | [推理时放开采样，写最终答案时再收紧，有用吗？](discussions.md#disc201) | [sgl-project/sglang · 采样实验 #55926](https://github.com/sgl-project/sglang/issues/55926) | — |
| 2026-09-25 | [长期记忆系统怎么比，才能看出到底是谁找得准？](discussions.md#disc200) | [mem0ai/mem0 · 评测提案 #7453](https://github.com/mem0ai/mem0/issues/7453) | — |
| 2026-09-23 | [MBPP+ 的公开示例，会不会恰好也是唯一的评分用例？](discussions.md#disc199) | [EleutherAI/lm-evaluation-harness · 评测复核 #4212](https://github.com/EleutherAI/lm-evaluation-harness/issues/4212) | [讨论中 PR #4228](https://github.com/EleutherAI/lm-evaluation-harness/pull/4228) |
| 2026-08-29 | [模型拒答了，准确率的分母也跟着变小？](discussions.md#disc198) | [EleutherAI/lm-evaluation-harness · 评测复核 #4062](https://github.com/EleutherAI/lm-evaluation-harness/issues/4062) | [讨论中 PR #4092](https://github.com/EleutherAI/lm-evaluation-harness/pull/4092) |
| 2026-07-19 | [SWE-bench Verified 差几个百分点，能排出高下吗？](discussions.md#disc196) | [SWE-bench/SWE-bench · 榜单讨论 #621](https://github.com/SWE-bench/SWE-bench/issues/621) | [讨论中 PR #60](https://github.com/SWE-bench/swe-bench.github.io/pull/60) |

<a id="github-agents"></a>

## Agent 与编程

[在网页看这一组](https://pyramiding.github.io/llm-interview-warehouse/?view=discussions&platform=GitHub&discussion_category=agents#library)

| 日期 | 话题 | 来源 | 相关链接 |
|---|---|---|---|
| 2026-12-17 | [Codex 搜长期记忆，怎样用一次扫描筛掉多余的命中区间？](discussions.md#disc172) | [openai/codex · 已合并 PR #68822](https://github.com/openai/codex/pull/68822) | — |
| 2026-12-15 | [Codex 导入其他 Agent 的记忆，没读到文件等于项目被删了吗？](discussions.md#disc173) | [openai/codex · 已合并 PR #68286](https://github.com/openai/codex/pull/68286) | — |
| 2026-12-13 | [OpenClaw 日记里写着上周的事，长期记忆该记哪一天？](discussions.md#disc174) | [openclaw/openclaw · 已合并 PR #221786](https://github.com/openclaw/openclaw/pull/221786) | — |
| 2026-12-13 | [Hermes 按名字找一个 Skill，为什么要反复解析整套技能库？](discussions.md#disc171) | [NousResearch/hermes-agent · 已合并 PR #169495](https://github.com/NousResearch/hermes-agent/pull/169495) | — |
| 2026-12-09 | [一次工具调用塞满上下文，OpenClaw 还来得及写记忆吗？](discussions.md#disc175) | [openclaw/openclaw · 已合并 PR #216648](https://github.com/openclaw/openclaw/pull/216648) | [关联 Issue #216412](https://github.com/openclaw/openclaw/issues/216412) |
| 2026-12-07 | [换了一个仓库，为什么又得教 Claude Code 同一件事？](discussions.md#disc178) | [anthropics/claude-code · 使用反馈 #114946](https://github.com/anthropics/claude-code/issues/114946) | — |
| 2026-12-07 | [OpenClaw 自进化，怎么把「这次先等等」学成了永久规则？](discussions.md#disc169) | [openclaw/openclaw · 已合并 PR #215245](https://github.com/openclaw/openclaw/pull/215245) | [关联 Issue #202693](https://github.com/openclaw/openclaw/issues/202693) |
| 2026-11-27 | [Copilot CLI 为什么在上下文还很空时就开始压缩？](discussions.md#disc179) | [github/copilot-cli · 使用反馈 #5607](https://github.com/github/copilot-cli/issues/5607) | — |
| 2026-11-15 | [Hermes 的后台复盘和主会话一起改 Skill，最后听谁的？](discussions.md#disc170) | [NousResearch/hermes-agent · 功能请求 #156124](https://github.com/NousResearch/hermes-agent/issues/156124) | — |
| 2026-10-03 | [Mem0 为什么把已经过期的回答排在新事实前面？](discussions.md#disc177) | [mem0ai/mem0 · 检索实测 #7535](https://github.com/mem0ai/mem0/issues/7535) | [已关闭未合并 PR #7538](https://github.com/mem0ai/mem0/pull/7538) |
| 2026-09-11 | [Mem0 记住了职业，却把亲属的职业记到了用户头上](discussions.md#disc176) | [mem0ai/mem0 · 设计提案 #7283](https://github.com/mem0ai/mem0/issues/7283) | — |

<a id="github-infra"></a>

## 算力与推理

[在网页看这一组](https://pyramiding.github.io/llm-interview-warehouse/?view=discussions&platform=GitHub&discussion_category=infra#library)

| 日期 | 话题 | 来源 | 相关链接 |
|---|---|---|---|
| 2026-12-16 | [vLLM 动态投机解码，哪些 CUDA 图根本用不上？](discussions.md#disc195) | [vllm-project/vllm · 已合并 PR #74881](https://github.com/vllm-project/vllm/pull/74881) | — |
| 2026-12-14 | [JSON 的下一个字段名已经确定，还要模型逐字猜吗？](discussions.md#disc190) | [sgl-project/sglang · 设计提案 #57870](https://github.com/sgl-project/sglang/issues/57870) | — |
| 2026-12-09 | [调一次 KV 缓存就重启整个 vLLM，时间花在哪儿了？](discussions.md#disc193) | [vllm-project/vllm · 设计提案 #73184](https://github.com/vllm-project/vllm/issues/73184) | — |
| 2026-12-08 | [vLLM 0.35.0 发布，镜像与运行时依赖有变化](discussions.md#disc151) | [vllm-project/vllm · 版本发布](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) | [PyPI 发布记录](https://pypi.org/project/vllm/0.35.0/) |
| 2026-12-07 | [MoE 推理把常用同一批专家的请求凑在一起，值得吗？](discussions.md#disc191) | [sgl-project/sglang · 调度提案 #55997](https://github.com/sgl-project/sglang/issues/55997) | — |
| 2026-12-07 | [MiniMax 开源 MFlashKV，SSD 上的 KV 怎样跟上稀疏注意力？](discussions.md#disc150) | [MiniMax-AI/MFlashKV · 开源发布](https://github.com/MiniMax-AI/MFlashKV) | [MFlashKV 论文](https://arxiv.org/abs/2612.09588) |
| 2026-12-03 | [多模态推理先卡在 CPU，缩图和切块要搬到 GPU 吗？](discussions.md#disc194) | [vllm-project/vllm · 设计提案 #71462](https://github.com/vllm-project/vllm/issues/71462) | — |
| 2026-12-03 | [同一套 EAGLE-3，换种语言怎么就快不起来了？](discussions.md#disc192) | [vllm-project/vllm · 多语种实测 #71515](https://github.com/vllm-project/vllm/issues/71515) | [关联 Issue #72243](https://github.com/vllm-project/vllm/issues/72243) |
| 2026-11-20 | [多模态推理拆开跑，编码器和生成器之间交接什么？](discussions.md#disc091) | [vllm-project/vllm · 开源提案](https://github.com/vllm-project/vllm/issues/68891) | — |
| 2026-11-20 | [一张 48GB 的 4090 跑 256K 代码审查，四个推理引擎怎么比？](discussions.md#disc090) | [ggml-org/llama.cpp · 社区实测](https://github.com/ggml-org/llama.cpp/issues/32640) | — |

<a id="github-applications"></a>

## 产品与业务

[在网页看这一组](https://pyramiding.github.io/llm-interview-warehouse/?view=discussions&platform=GitHub&discussion_category=applications#library)

| 日期 | 话题 | 来源 | 相关链接 |
|---|---|---|---|
| 2026-11-24 | [腾讯混元开源 Hy-MT3，游戏翻译怎样保住术语和占位符？](discussions.md#disc142) | [Tencent-Hunyuan/Hy-MT3 · 开源发布](https://github.com/Tencent-Hunyuan/Hy-MT3) | [看王者荣耀团队的游戏翻译工具链](https://github.com/Tencent/TiMiHOKGameTranslator) |

<a id="github-research"></a>

## 算法与研究

[在网页看这一组](https://pyramiding.github.io/llm-interview-warehouse/?view=discussions&platform=GitHub&discussion_category=research#library)

| 日期 | 话题 | 来源 | 相关链接 |
|---|---|---|---|
| 2026-12-16 | [ms-swift 的 GRPO 训练里，策略动了，KL 为什么还显示为零？](discussions.md#disc186) | [modelscope/ms-swift · 已合并 PR #10826](https://github.com/modelscope/ms-swift/pull/10826) | [关联 Issue #10823](https://github.com/modelscope/ms-swift/issues/10823) |
| 2026-12-14 | [同组奖励完全一样，GRPO 怎么算出了非零优势？](discussions.md#disc187) | [modelscope/ms-swift · 已合并 PR #10804](https://github.com/modelscope/ms-swift/pull/10804) | [关联 Issue #10803](https://github.com/modelscope/ms-swift/issues/10803) |
| 2026-12-13 | [工具调用跑完了，Agentic RL 的环境奖励却不见了](discussions.md#disc188) | [modelscope/ms-swift · 已合并 PR #10787](https://github.com/modelscope/ms-swift/pull/10787) | [关联 Issue #10786](https://github.com/modelscope/ms-swift/issues/10786) |
| 2026-11-30 | [GRPO 权重没变，为什么日志里还有训练和推理偏差？](discussions.md#disc184) | [modelscope/ms-swift · 问题复现 #10649](https://github.com/modelscope/ms-swift/issues/10649) | — |
| 2026-11-30 | [verl 的训练端发完权重就往下跑，采样端怎样跟上？](discussions.md#disc180) | [verl-project/verl · 设计提案 #8919](https://github.com/verl-project/verl/issues/8919) | — |
| 2026-11-28 | [verl 接上 SGLang 后，训练端拿到的是截断前还是截断后的概率？](discussions.md#disc183) | [verl-project/verl · 已合并 PR #8899](https://github.com/verl-project/verl/pull/8899) | — |
| 2026-11-18 | [同一张图做八次 GRPO 采样，需要预处理八遍吗？](discussions.md#disc181) | [verl-project/verl · 设计提案 #8738](https://github.com/verl-project/verl/issues/8738) | [讨论中 PR #8578](https://github.com/verl-project/verl/pull/8578) |
| 2026-11-04 | [只算高概率词的 KL，低概率那一截怎么办？](discussions.md#disc189) | [verl-project/verl · 设计提案 #8536](https://github.com/verl-project/verl/issues/8536) | — |
| 2026-11-03 | [明明限制了输入长度，为什么一到 GRPO 更新就显存溢出？](discussions.md#disc185) | [modelscope/ms-swift · 问题复现 #10504](https://github.com/modelscope/ms-swift/issues/10504) | [已合并 PR #10549](https://github.com/modelscope/ms-swift/pull/10549) |
| 2026-11-01 | [Agent 第一个 token 都没生成，为什么答案里有整段提示词？](discussions.md#disc182) | [verl-project/verl · 问题复现 #8478](https://github.com/verl-project/verl/issues/8478) | [已关闭未合并 PR #8479](https://github.com/verl-project/verl/pull/8479) |

<a id="github-opensource"></a>

## 开源与协作

[在网页看这一组](https://pyramiding.github.io/llm-interview-warehouse/?view=discussions&platform=GitHub&discussion_category=opensource#library)

| 日期 | 话题 | 来源 | 相关链接 |
|---|---|---|---|
| 2026-12-17 | [Copilot 审查选了 Max，仓库上限又是 Balanced，界面该显示什么？](discussions.md#disc161) | [GitHub Community · 社区建议 #215806](https://github.com/orgs/community/discussions/215806) | [功能公告 #215301](https://github.com/orgs/community/discussions/215301) |
| 2026-12-16 | [有人下载、有新 Star，GitHub Traffic 怎么还是零？](discussions.md#disc158) | [GitHub Community · 社区提问 #215694](https://github.com/orgs/community/discussions/215694) | — |
| 2026-12-14 | [自动更新分支失败，为什么连原来的 PR 都关了？](discussions.md#disc166) | [github/gh-aw · 已合并 PR #88724](https://github.com/github/gh-aw/pull/88724) | [关联 Issue #88240](https://github.com/github/gh-aw/issues/88240) |
| 2026-12-08 | [同一个 Skill，Copilot 写代码时会用，审 PR 时为什么没用？](discussions.md#disc162) | [GitHub Community · 社区实测 #215058](https://github.com/orgs/community/discussions/215058) | — |
| 2026-12-02 | [换一个编程 Agent 接手，光读 AGENTS.md 够吗？](discussions.md#disc168) | [openai/codex · 设计提案 #65305](https://github.com/openai/codex/issues/65305) | — |
| 2026-11-17 | [Copilot 能跨仓库共享，给 Issue 打标签后触发的流程也能吗？](discussions.md#disc163) | [GitHub Community · 社区建议 #213400](https://github.com/orgs/community/discussions/213400) | — |
| 2026-11-16 | [GitHub MCP 能查 Copilot 任务了，任务分组又解决了什么？](discussions.md#disc164) | [github/github-mcp-server · 已合并 PR #3859](https://github.com/github/github-mcp-server/pull/3859) | — |
| 2026-11-13 | [让 Agent 把评测报告挂在 PR 上，怎么知道它测的是哪版代码？](discussions.md#disc165) | [github/github-mcp-server · 已合并 PR #3843](https://github.com/github/github-mcp-server/pull/3843) | — |
| 2026-11-11 | [Copilot 的代码审查要不要等 GitHub Actions 跑完？](discussions.md#disc160) | [GitHub Community · 社区建议 #212717](https://github.com/orgs/community/discussions/212717) | — |
| 2026-11-02 | [Copilot CLI 每轮都留检查点，提交图快看不清了](discussions.md#disc167) | [github/copilot-cli · 功能请求 #5323](https://github.com/github/copilot-cli/issues/5323) | — |
| 2026-09-26 | [一天涨了 93 颗 Star，为什么没上 GitHub Trending？](discussions.md#disc157) | [GitHub Community · 社区提问 #208864](https://github.com/orgs/community/discussions/208864) | — |
| 2026-06-12 | [给外部贡献者设 PR 上限，能帮维护者省多少时间？](discussions.md#disc159) | [GitHub Community · 社区公告 #198851](https://github.com/orgs/community/discussions/198851) | — |
