# 大厂面经选读 · Agent 与 LLM Infra

[仓库首页](../../README.md) · [按公司找](#companies) · [全部面经](README.md) · [论文与动手实验](../technology/frontiers-2026-12.md#labs)

2026 年 12 月 16 日按主题回补 **51 篇**牛客面经，整理了 153 个原帖问题。原帖发布于 2025-12-31 至 2026-12-15，含往期回顾。按网站公司筛选口径覆盖 13 家企业，表中将阿里云、淘天单独列出。

公司表中的题目跳到本站整理的面经卡片。按方向看时，点「原帖」可直达牛客。时间列用首发日，面试日和编辑时间另见卡片。

| 方向 | 本次收录 | 先读哪两篇 | 全库筛选 |
|---|---:|---|---|
| [Agent 自进化](#evolution) | 10 | [自进化产物如何验收](README.md#int595) · [自进化的触发条件与产物](README.md#int616) | [继续筛公司](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&specialty=eng-evolution#library) |
| [长期记忆与上下文](#memory) | 20 | [个人记忆的写入与多路召回](README.md#int626) · [短期记忆如何转为长期记忆](README.md#int587) | [继续筛公司](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&specialty=eng-memory#library) |
| [Agentic RL](#agent-rl) | 10 | [多轮 rollout 何时算损失](README.md#int613) · [SWE Agent 的失败组与信用分配](README.md#int617) | [继续筛公司](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&specialty=eng-agent-rl#library) |
| [LLM Infra](#infra) | 21 | [张量切分与通信量](README.md#int624) · [vLLM 如何搬运 KV](README.md#int580) | [继续筛公司](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&collection=infra#library) |

同一篇可以跨方向，合计按链接和内容去重。本批有 26 篇带现场经历的自述和 25 篇按岗位或轮次列题的记录。后者没有足够依据确认发帖人亲历。51 篇均核对了原帖的公开正文，其中 4 篇只读到付费前的节选。公司与问题均据发帖内容，未经企业确认。

<a id="companies"></a>

## 按公司找

同一家公司在不同岗位上的问法可能差很多。横向看各栏，选中题目可查看岗位、轮次、问题和阅读建议。破折号表示本批未选入相应帖子。

| 公司 | [自进化](#evolution) | [记忆](#memory) | [Agentic RL](#agent-rl) | [LLM Infra](#infra) |
|---|---|---|---|---|
| [字节](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=%E5%AD%97%E8%8A%82#library) | [会议纪要如何利用失败反馈](README.md#int620)<br>[自进化产物如何验收](README.md#int595)<br>[AutoSkill 与技能内化](README.md#int584) | [记忆设计和工具失败](README.md#int629)<br>[记忆优化与接口延迟](README.md#int628)<br>[跨会话偏好与当前指令](README.md#int625)<br>[上下文压缩后的记忆保留率](README.md#int623)<br>[Coding Agent 如何记住初始需求](README.md#int600)<br>[工具记录该留在哪一层](README.md#int594)<br>[逐轮写入与记忆膨胀](README.md#int591) | [长任务训练失稳](README.md#int604) | [FlashAttention 和分页缓存](README.md#int614)<br>[多机通信与性能排查](README.md#int608)<br>[搜索流量与全零采样](README.md#int583)<br>[量化对象和前缀缓存](README.md#int581) |
| [腾讯](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=%E8%85%BE%E8%AE%AF#library) | [自进化的数据与任务恢复](README.md#int609)<br>[自进化是否需要训练](README.md#int601) | — | [多轮 rollout 何时算损失](README.md#int613)<br>[过程奖励如何进入优势估计](README.md#int610)<br>[上下文压缩后的信用分配](README.md#int601) | [张量切分与通信量](README.md#int624)<br>[缓存感知路由与热点实例](README.md#int619)<br>[工具等待与组批](README.md#int613)<br>[MoE 换专家的成本](README.md#int589) |
| [阿里](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=%E9%98%BF%E9%87%8C#library) | [进化指标的来源](README.md#int602) | [长期记忆出错如何修正](README.md#int602) | [序列奖励如何分到 token](README.md#int586) | [训练与推理的缓存差异](README.md#int588) |
| [阿里云](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=%E9%98%BF%E9%87%8C&q=%E9%98%BF%E9%87%8C%E4%BA%91#library) | [自进化和模型训练的区别](README.md#int615) | — | — | — |
| [淘天](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=%E9%98%BF%E9%87%8C&q=%E6%B7%98%E5%A4%A9#library) | — | [新旧经验如何取舍](README.md#int593) | [工具轨迹的信用分配](README.md#int593) | — |
| [蚂蚁集团](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=%E8%9A%82%E8%9A%81%E9%9B%86%E5%9B%A2#library) | — | [长期记忆与 RAG 的分工](README.md#int627) | — | [KV Cache 的延迟与成本](README.md#int627) |
| [百度](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=%E7%99%BE%E5%BA%A6#library) | — | [三级记忆与写入校验](README.md#int611) | [Agentic GRPO 的奖励与数据](README.md#int622)<br>[为什么给工具型 Agent 做 RL](README.md#int599) | [注意力头数与分页显存](README.md#int618)<br>[DCU 上的 GEMM 切分](README.md#int606)<br>[预填充与解码资源配比](README.md#int598) |
| [美团](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=%E7%BE%8E%E5%9B%A2#library) | [自进化的触发条件与产物](README.md#int616) | [记忆更新匹配错了怎么办](README.md#int621)<br>[历史会话压缩与读回](README.md#int616)<br>[Memory 和 RAG 的区别](README.md#int592)<br>[上下文截断与跨轮检索](README.md#int590) | — | [7B 模型做 GRPO 的显存预算](README.md#int592) |
| [快手](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=%E5%BF%AB%E6%89%8B#library) | [相似 Skill 如何避免误选](README.md#int603) | [短期记忆如何转为长期记忆](README.md#int587)<br>[RAG 属于哪一种记忆](README.md#int585) | — | [长上下文的缓存复用](README.md#int579) |
| [小红书](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=%E5%B0%8F%E7%BA%A2%E4%B9%A6#library) | [投放策略如何自我迭代](README.md#int597) | [个人记忆的写入与多路召回](README.md#int626)<br>[长短期记忆的底层实现](README.md#int597)<br>[触发记忆的时机](README.md#int596) | — | — |
| [滴滴](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=%E6%BB%B4%E6%BB%B4#library) | — | — | [verl 的 Agent Loop 如何对接训练](README.md#int607) | [KV 估算与分块预填充](README.md#int612)<br>[采样与更新如何交接](README.md#int607) |
| [小米](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=%E5%B0%8F%E7%B1%B3#library) | — | — | — | [vLLM 如何搬运 KV](README.md#int580) |
| [华为](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=%E5%8D%8E%E4%B8%BA#library) | — | — | — | [Roofline 与动态形状](README.md#int605) |
| [Shopee](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=Shopee#library) | — | — | [SWE Agent 的失败组与信用分配](README.md#int617) | [双卡训练 7B 的预算](README.md#int617) |
| [Apple](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&company=Apple#library) | — | — | — | [推理框架对照与 GRPO 并行](README.md#int582) |

<a id="evolution"></a>

## Agent 自进化

从[字节 Agent 开发实习一面](https://www.nowcoder.com/feed/main/detail/617d30ab75dc40db81b291b8b98dfb13)看经验提取标准和沙箱快照，再看[美团 全栈开发日常实习一面](https://www.nowcoder.com/feed/main/detail/95e9fc44397d4118ba3946ef0d33b6da)如何区分原始轨迹与可复用知识。[小红书 Agent 开发一面](https://www.nowcoder.com/feed/main/detail/f1ed02bfdae04730837753b62e0d58b9)问的是如何调整广告投放策略，和修改模型权重需要的证据不同。

[按公司筛选](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&specialty=eng-evolution#library) · [配套实验](../technology/frontiers/search.md) · 往期面经 [得物三面 11.3](README.md#int410) · [腾讯算法面经](README.md#int556)

| 首发 | 公司与岗位 | 问到了什么 | 原帖与阅读范围 |
|---|---|---|---|
| 2026-10-20 | 字节 中国交易与广告后端秋招二面 | [会议纪要如何利用失败反馈](README.md#int620) | [原帖](https://www.nowcoder.com/feed/main/detail/fa2f72d801044dc0b15750bc67a94197) · 自述 |
| 2026-10-12 | 美团 全栈开发日常实习一面 | [自进化的触发条件与产物](README.md#int616) | [原帖](https://www.nowcoder.com/feed/main/detail/95e9fc44397d4118ba3946ef0d33b6da) · 自述 |
| 2026-10-05 | 阿里云 Agent 开发一、二面 | [自进化和模型训练的区别](README.md#int615) | [原帖](https://www.nowcoder.com/feed/main/detail/fee780e1140147fbbad0f23a74e265c6) · 自述 |
| 2026-09-22 | 腾讯 Agent Infra 面试 | [自进化的数据与任务恢复](README.md#int609) | [原帖](https://www.nowcoder.com/discuss/931894895701159936) · 自述 · 节选 |
| 2026-08-30 | 快手 客户端开发一面 | [相似 Skill 如何避免误选](README.md#int603) | [原帖](https://www.nowcoder.com/feed/main/detail/5684736c73084ee2a7323bf6e1b05f85) · 列题 |
| 2026-08-28 | 阿里控股 Agent Infra 秋招一面 | [进化指标的来源](README.md#int602) | [原帖](https://www.nowcoder.com/feed/main/detail/0354c1c8f1164c8aaf0e3bb796b535c8) · 自述 |
| 2026-08-22 | 腾讯 大模型算法一、二面 | [自进化是否需要训练](README.md#int601) | [原帖](https://www.nowcoder.com/feed/main/detail/7e01eb07510241b8b2cbe7dea6c7d7f8) · 列题 |
| 2026-08-12 | 小红书 Agent 开发一面 | [投放策略如何自我迭代](README.md#int597) | [原帖](https://www.nowcoder.com/feed/main/detail/f1ed02bfdae04730837753b62e0d58b9) · 自述 |
| 2026-07-31 | 字节 Agent 开发实习一面 | [自进化产物如何验收](README.md#int595) | [原帖](https://www.nowcoder.com/feed/main/detail/617d30ab75dc40db81b291b8b98dfb13) · 自述 |
| 2026-04-11 | 字节 AIGC 算法暑期实习一面 | [AutoSkill 与技能内化](README.md#int584) | [原帖](https://www.nowcoder.com/feed/main/detail/cd59994bdcc840ec93745dc32850739f) · 自述 |

<a id="memory"></a>

## 长期记忆与上下文

把[快手 AI 应用开发一面](https://www.nowcoder.com/feed/main/detail/daa06f995ea74445a13de42d67f66265)的短期转长期、[小红书 Agent 二面](https://www.nowcoder.com/feed/main/detail/37a6706cba234b39a5725d5f7a1cc61b)的候选排序、[字节 后端日常实习一面](https://www.nowcoder.com/feed/main/detail/c8b607223c6444dc93ad1a22357ee177)的压缩验收串起来。读完应能说清一条信息为什么被写入、在哪一轮被选中，又在什么条件下失效。少数帖子只问了记忆模块的一般设计，卡片中单独注明。

[按公司筛选](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&specialty=eng-memory#library) · [配套实验](../technology/frontiers/memory.md) · 往期面经 [百度后端（agent）](README.md#int317) · [科大讯飞 Agent 一面](README.md#int536)

| 首发 | 公司与岗位 | 问到了什么 | 原帖与阅读范围 |
|---|---|---|---|
| 2026-12-15 | 字节 Agent 应用开发技术面 | [记忆设计和工具失败](README.md#int629) | [原帖](https://www.nowcoder.com/discuss/962406026928463872) · 自述 |
| 2026-12-14 | 字节 Agent 二面 | [记忆优化与接口延迟](README.md#int628) | [原帖](https://www.nowcoder.com/feed/main/detail/5b3c7915e9974c42b759064156aa3013) · 列题 |
| 2026-12-05 | 蚂蚁集团 Agent 一面 | [长期记忆与 RAG 的分工](README.md#int627) | [原帖](https://www.nowcoder.com/feed/main/detail/f8e19f0ec3aa4143a6bcf2ced44a3ae2) · 列题 |
| 2026-12-04 | 小红书 Agent 二面 | [个人记忆的写入与多路召回](README.md#int626) | [原帖](https://www.nowcoder.com/feed/main/detail/37a6706cba234b39a5725d5f7a1cc61b) · 列题 |
| 2026-11-27 | 字节 Agent 一面 | [跨会话偏好与当前指令](README.md#int625) | [原帖](https://www.nowcoder.com/feed/main/detail/15088f2c0fd545b9bc37bd9becf58c90) · 列题 |
| 2026-11-05 | 字节 后端日常实习一面 | [上下文压缩后的记忆保留率](README.md#int623) | [原帖](https://www.nowcoder.com/feed/main/detail/c8b607223c6444dc93ad1a22357ee177) · 自述 |
| 2026-10-20 | 美团 AI Agent 开发秋招一面 | [记忆更新匹配错了怎么办](README.md#int621) | [原帖](https://www.nowcoder.com/feed/main/detail/a826dc9c857e4351bde7dc1d43840072) · 自述 |
| 2026-10-12 | 美团 全栈开发日常实习一面 | [历史会话压缩与读回](README.md#int616) | [原帖](https://www.nowcoder.com/feed/main/detail/95e9fc44397d4118ba3946ef0d33b6da) · 自述 |
| 2026-09-23 | 百度 Agent 算法秋招一、二面 | [三级记忆与写入校验](README.md#int611) | [原帖](https://www.nowcoder.com/feed/main/detail/8a52d4f70093426fb8fc32e6825466e3) · 列题 |
| 2026-08-28 | 阿里控股 Agent Infra 秋招一面 | [长期记忆出错如何修正](README.md#int602) | [原帖](https://www.nowcoder.com/feed/main/detail/0354c1c8f1164c8aaf0e3bb796b535c8) · 自述 |
| 2026-08-18 | 字节 AI Agent 日常实习一、二面 | [Coding Agent 如何记住初始需求](README.md#int600) | [原帖](https://www.nowcoder.com/feed/main/detail/8a553bb6ea8445d0b0abe11e87614cea) · 自述 |
| 2026-08-12 | 小红书 Agent 开发一面 | [长短期记忆的底层实现](README.md#int597) | [原帖](https://www.nowcoder.com/feed/main/detail/f1ed02bfdae04730837753b62e0d58b9) · 自述 |
| 2026-08-06 | 小红书 AI 后端开发实习一面 | [触发记忆的时机](README.md#int596) | [原帖](https://www.nowcoder.com/feed/main/detail/e07702037462474596f83b57f0d0ce72) · 自述 |
| 2026-07-24 | 字节 Agent 开发二面 | [工具记录该留在哪一层](README.md#int594) | [原帖](https://www.nowcoder.com/feed/main/detail/eccea78e38b447c9a3ae73570c5d00b6) · 自述 |
| 2026-07-22 | 淘天 Agent 社招一面 | [新旧经验如何取舍](README.md#int593) | [原帖](https://www.nowcoder.com/feed/main/detail/90afe4cd751f4bd38b1e48bcec35263f) · 列题 |
| 2026-07-05 | 美团 大模型算法一、二面 | [Memory 和 RAG 的区别](README.md#int592) | [原帖](https://www.nowcoder.com/feed/main/detail/b264abf14d4d4c44bc022c9ea1dce981) · 列题 |
| 2026-06-23 | 字节 Agent 二面 | [逐轮写入与记忆膨胀](README.md#int591) | [原帖](https://www.nowcoder.com/feed/main/detail/675f834ce9fa4a29b2c413d87241e6bb) · 列题 |
| 2026-05-26 | 美团 本地核心暑期实习一面 | [上下文截断与跨轮检索](README.md#int590) | [原帖](https://www.nowcoder.com/feed/main/detail/f93993443fa543e5ad8d2d14d533db6e) · 列题 |
| 2026-04-25 | 快手 AI 应用开发一面 | [短期记忆如何转为长期记忆](README.md#int587) | [原帖](https://www.nowcoder.com/feed/main/detail/daa06f995ea74445a13de42d67f66265) · 自述 |
| 2026-04-16 | 快手 日常实习一面 | [RAG 属于哪一种记忆](README.md#int585) | [原帖](https://www.nowcoder.com/feed/main/detail/0ded903f3c2c4f3ba049f1e12a984349) · 自述 |

<a id="agent-rl"></a>

## Agentic RL

[淘天 Agent 社招一面](https://www.nowcoder.com/feed/main/detail/90afe4cd751f4bd38b1e48bcec35263f)从最终结果能否代表中间动作问起，[腾讯 混元大模型算法一面](https://www.nowcoder.com/feed/main/detail/bc65bb6416874d358bbe20ba079b401a)继续问过程奖励如何用于训练，[腾讯 大模型算法一、二面](https://www.nowcoder.com/feed/main/detail/21495a0c52c74f5bac93ae94129de7f6)把问题落到了评分时点和工具返回值。阿里国际把序列奖励与多轮调用分开问，适合先补基础。

[按公司筛选](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&specialty=eng-agent-rl#library) · [配套实验](../technology/frontiers/agent-rl.md) · 往期面经 [阿里云 AI Infer 一面](README.md#int218) · [腾讯算法面经](README.md#int556)

| 首发 | 公司与岗位 | 问到了什么 | 原帖与阅读范围 |
|---|---|---|---|
| 2026-10-21 | 百度 大模型算法一面 | [Agentic GRPO 的奖励与数据](README.md#int622) | [原帖](https://www.nowcoder.com/feed/main/detail/f2572e2cb00144458b7605876c763603) · 列题 |
| 2026-10-12 | Shopee 虾皮大模型后训练日常实习一、二面 | [SWE Agent 的失败组与信用分配](README.md#int617) | [原帖](https://www.nowcoder.com/feed/main/detail/6585532318ba4570bf16f72c22427bad) · 列题 |
| 2026-10-02 | 腾讯 大模型算法一、二面 | [多轮 rollout 何时算损失](README.md#int613) | [原帖](https://www.nowcoder.com/feed/main/detail/21495a0c52c74f5bac93ae94129de7f6) · 自述 |
| 2026-09-22 | 腾讯 混元大模型算法一面 | [过程奖励如何进入优势估计](README.md#int610) | [原帖](https://www.nowcoder.com/feed/main/detail/bc65bb6416874d358bbe20ba079b401a) · 列题 |
| 2026-09-10 | 滴滴 大模型算法强化学习实习一面 | [verl 的 Agent Loop 如何对接训练](README.md#int607) | [原帖](https://www.nowcoder.com/discuss/927686406854438912) · 列题 · 节选 |
| 2026-09-04 | 字节 强化学习岗一面 | [长任务训练失稳](README.md#int604) | [原帖](https://www.nowcoder.com/discuss/925525133706432512) · 自述 · 节选 |
| 2026-08-22 | 腾讯 大模型算法一、二面 | [上下文压缩后的信用分配](README.md#int601) | [原帖](https://www.nowcoder.com/feed/main/detail/7e01eb07510241b8b2cbe7dea6c7d7f8) · 列题 |
| 2026-08-14 | 百度 Agent 算法一、二面 | [为什么给工具型 Agent 做 RL](README.md#int599) | [原帖](https://www.nowcoder.com/feed/main/detail/b439e604612a4269b1d2f9405070951e) · 列题 |
| 2026-07-22 | 淘天 Agent 社招一面 | [工具轨迹的信用分配](README.md#int593) | [原帖](https://www.nowcoder.com/feed/main/detail/90afe4cd751f4bd38b1e48bcec35263f) · 列题 |
| 2026-04-23 | 阿里国际大模型算法实习一面 | [序列奖励如何分到 token](README.md#int586) | [原帖](https://www.nowcoder.com/feed/main/detail/ad57f960fd8943febe317f995cf8b2a8) · 自述 |

<a id="infra"></a>

## LLM Infra

[小米 大模型推理框架开发一、二面](https://www.nowcoder.com/feed/main/detail/205bf109de1843c8850d028fa8e29a05)沿一次请求追问缓存搬运，[腾讯 混元 AI Infra 一面](https://www.nowcoder.com/feed/main/detail/f465c867e1a44dbe94bd6379a465d278)从单层权重追到多卡通信，[滴滴 AI Infra 算法一、二面](https://www.nowcoder.com/feed/main/detail/8b715101d4e64dec8bb2ea742861fdbf)再讨论不同长度请求的调度和首个 token 的等待时间。本栏也收录应用算法岗中明确涉及推理或训练系统的题目。

[按公司筛选](https://pyramiding.github.io/llm-interview-warehouse/?view=interviews&collection=infra#library) · [配套实验](../technology/frontiers/infra.md) · 往期面经 [阿里AI Infra 二面 面经](README.md#int502) · [快手 AI Platform 面经](README.md#int548)

| 首发 | 公司与岗位 | 问到了什么 | 原帖与阅读范围 |
|---|---|---|---|
| 2026-12-05 | 蚂蚁集团 Agent 一面 | [KV Cache 的延迟与成本](README.md#int627) | [原帖](https://www.nowcoder.com/feed/main/detail/f8e19f0ec3aa4143a6bcf2ced44a3ae2) · 列题 |
| 2026-11-09 | 腾讯 混元 AI Infra 一面 | [张量切分与通信量](README.md#int624) | [原帖](https://www.nowcoder.com/feed/main/detail/f465c867e1a44dbe94bd6379a465d278) · 列题 |
| 2026-10-15 | 腾讯 混元 AI Infra 二面 | [缓存感知路由与热点实例](README.md#int619) | [原帖](https://www.nowcoder.com/feed/main/detail/c90e13bc30a4485d930808c2e7196e5c) · 列题 |
| 2026-10-13 | 百度 大模型算法面试 | [注意力头数与分页显存](README.md#int618) | [原帖](https://www.nowcoder.com/feed/main/detail/8eabfefc27d845f9ab6d6e147849aad3) · 列题 |
| 2026-10-12 | Shopee 虾皮大模型后训练日常实习一、二面 | [双卡训练 7B 的预算](README.md#int617) | [原帖](https://www.nowcoder.com/feed/main/detail/6585532318ba4570bf16f72c22427bad) · 列题 |
| 2026-10-02 | 字节 大模型算法秋招一面 | [FlashAttention 和分页缓存](README.md#int614) | [原帖](https://www.nowcoder.com/feed/main/detail/ef1c94ea060f4dfdbb2b8e28ed40c489) · 列题 |
| 2026-10-02 | 腾讯 大模型算法一、二面 | [工具等待与组批](README.md#int613) | [原帖](https://www.nowcoder.com/feed/main/detail/21495a0c52c74f5bac93ae94129de7f6) · 自述 |
| 2026-10-01 | 滴滴 AI Infra 算法一、二面 | [KV 估算与分块预填充](README.md#int612) | [原帖](https://www.nowcoder.com/feed/main/detail/8b715101d4e64dec8bb2ea742861fdbf) · 列题 |
| 2026-09-14 | 字节 AI Infra 后端一面 | [多机通信与性能排查](README.md#int608) | [原帖](https://www.nowcoder.com/feed/main/detail/a1ce24c561874141abe6ba18a466f982) · 自述 |
| 2026-09-10 | 滴滴 大模型算法强化学习实习一面 | [采样与更新如何交接](README.md#int607) | [原帖](https://www.nowcoder.com/discuss/927686406854438912) · 列题 · 节选 |
| 2026-09-07 | 百度 AI Infra 一面 | [DCU 上的 GEMM 切分](README.md#int606) | [原帖](https://www.nowcoder.com/feed/main/detail/91f5187146864de5878349a2ecf497ce) · 自述 |
| 2026-09-04 | 华为 AI Infra 与大模型部署技术面 | [Roofline 与动态形状](README.md#int605) | [原帖](https://www.nowcoder.com/discuss/925527349217562624) · 自述 · 节选 |
| 2026-08-13 | 百度 AI Infra 提前批一面 | [预填充与解码资源配比](README.md#int598) | [原帖](https://www.nowcoder.com/feed/main/detail/09c161adbf1f459f8e2799d908321420) · 列题 |
| 2026-07-05 | 美团 大模型算法一、二面 | [7B 模型做 GRPO 的显存预算](README.md#int592) | [原帖](https://www.nowcoder.com/feed/main/detail/b264abf14d4d4c44bc022c9ea1dce981) · 列题 |
| 2026-05-05 | 腾讯 TEG 大模型算法暑期实习三面 | [MoE 换专家的成本](README.md#int589) | [原帖](https://www.nowcoder.com/feed/main/detail/1cb38292bb8e44059159f1b72149b813) · 自述 |
| 2026-05-02 | 阿里巴巴 AI Infra 校招一面 | [训练与推理的缓存差异](README.md#int588) | [原帖](https://www.nowcoder.com/feed/main/detail/84dc13404a6048c7b0f8431179d33623) · 自述 |
| 2026-03-31 | 字节 TT 搜索大模型算法日常实习 | [搜索流量与全零采样](README.md#int583) | [原帖](https://www.nowcoder.com/feed/main/detail/b896ad65e4834636ba8a5c1fbbc0571b) · 自述 |
| 2026-03-25 | Apple 大模型算法面试 | [推理框架对照与 GRPO 并行](README.md#int582) | [原帖](https://www.nowcoder.com/feed/main/detail/6790299dba2544d8a25611b268863dd6) · 列题 |
| 2026-03-03 | 字节 AI Infra 校招后端面试 | [量化对象和前缀缓存](README.md#int581) | [原帖](https://www.nowcoder.com/feed/main/detail/45814e935b894c4fb13d5a72c81e23a6) · 列题 |
| 2026-02-06 | 小米 大模型推理框架开发一、二面 | [vLLM 如何搬运 KV](README.md#int580) | [原帖](https://www.nowcoder.com/feed/main/detail/205bf109de1843c8850d028fa8e29a05) · 自述 |
| 2025-12-31 | 快手 大模型应用算法一面 | [长上下文的缓存复用](README.md#int579) | [原帖](https://www.nowcoder.com/feed/main/detail/af505a03f332446685a8489d02ccdfea) · 列题 |

## 本次复核

- 混元 AI Infra 的[一面](https://www.nowcoder.com/feed/main/detail/f465c867e1a44dbe94bd6379a465d278)和[二面](https://www.nowcoder.com/feed/main/detail/c90e13bc30a4485d930808c2e7196e5c)各有原帖，未确认是否同一人。已有的[二面解析](resources.md#res610)作为延伸资料保留。
- [腾讯算法面经 INT556](README.md#int556)原先只见摘录。这次核对了[牛客原帖](https://www.nowcoder.com/feed/main/detail/85e0b157870e4b5bb3fafd5efc422ea6)的一面、二面和 HR 部分，在原编号下补齐二面题目。同文动态没有计入新增数。
- 重复出现的题目清单只保留一条记录。能确认同文的其他链接放在对应卡片下，如[滴滴 AI Infra](README.md#int612)和[混元算法一面](README.md#int610)。
- 面经卡片里的问题按原帖简写。阅读建议与配套实验由本站编写，不能据此推断企业实际使用的技术或录用标准。
