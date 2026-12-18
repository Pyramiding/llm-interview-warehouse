# 热点人物

[在网页看讨论](https://pyramiding.github.io/llm-interview-warehouse/?view=discussions&discussion_category=spotlight#library) · [研究者目录](people.md) · [话题索引](discussions.md) · [仓库首页](../README.md)

核对日期为 2026 年 12 月 18 日。以下按事件梳理，研究成果看论文与实验，创业进展看产品和已披露的事实。

<a id="junhan-sun"></a>

## 孙俊涵的 JEPA 声明，公开实验能解释什么？

[个人主页](https://davidsunok.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=CoqxbcUAAAAJ) · [GitHub](https://github.com/DavidSunok) · [研究者档案](people.md#ppl6182) · [讨论焦点](discussions.md#disc202)

孙俊涵（Junhan Sun）在个人主页介绍自己是浙江大学计算机方向博士生，研究预测表征、世界模型和具身控制。[浙大团队项目页](https://zju3dv.github.io/SADL/)也将他列为 SADL 第一作者。

| 时间 | 公开材料 | 能核对到的内容 |
|---|---|---|
| 11 月 16 日 | [SADL 预印本首版](https://arxiv.org/abs/2611.21596v1) | 这项研究在热点发言前已提交，关注 JEPA 的表征坍塌。 |
| 12 月 13 日 | [本人 X 发言](https://x.com/DavidSunok47/status/2132123317746499813) · [公开镜像](https://teapawt.net/DavidSunok47/status/2132123317746499813) · [IT 之家报道](https://www.ithome.com/1/042/206.htm) | 他表示自己已解决 JEPA，计划开源。X 直页访问受限，发言据镜像与报道核对。 |
| 12 月 17 日 | [SADL 修订版](https://arxiv.org/abs/2611.21596v2) · [实验代码](https://github.com/zju3dv/SADL) | 作者报告，在论文列出的 LeWM 和 INTACT 实验里，十个随机种子的坍塌率从 50% 降至 0%。这是预印本报告的实验结果。 |

**争议点在于“解决”的范围。** JEPA 在表征空间预测缺失或未来的信息。如果不同输入的表征过于接近，模型即便预测误差很小，也可能没学会区分不同场景。SADL 针对这个训练问题提出约束。能否在未见环境中选对动作，还得另测跨环境的规划成功率。

截至核对日，尚未确认 SADL 就是这条发言预告的工作。论文中的结果也不足以验证对整个 JEPA 方向的概括。本页未独立复现实验。

<a id="zhang-lin"></a>

## 交嵘智能张林的机器人计划，哪些进展有据可查？

[讨论焦点](discussions.md#disc203) · [红星新闻采访](https://weibo.com/2/detail/5377234036591151) · [澎湃号·湃客文章](https://www.thepaper.cn/newsDetail_forward_34726203?commTag=true)

- **12 月 17 日**，红星新闻以“张某”称呼当事人，核对了上海交嵘智能科技有限公司的登记信息，采访了曾帮忙接洽投资人的人士。报道写明发稿前未获公司回复。
- **12 月 18 日**，澎湃号入驻作者点名交嵘智能创始人张林，转述了网上流传的群聊内容，包括半年内推出万亿参数人形机器人的设想，以及筹集千亿元资金的目标。

**目前能确认的是上述报道的内容。** 未独立核实聊天记录全貌，也没有找到能确认上述融资到账、相关人士已参与或产品已发布的公开凭据。上海交通大学校友身份见于媒体转述，未见校方材料确认，故不关联该校同名作者、论文或学术主页。

判断这类项目的技术进展，可以先看三项公开证据。

1. **模型**。公布的参数量指整个模型，还是每次决策实际用到的部分？视觉、语言和控制各占多少？
2. **执行**。推理在机器人本地还是云端完成？从接收画面到下发动作耗时多少，断网时表现如何？
3. **验证**。能否看到连续多次、不剪辑的任务测试？总尝试次数、成功次数和人工接管次数是否一起披露？
