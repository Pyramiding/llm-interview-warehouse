# 土豆姐的 AI 编程课 · 从一次失败开始学 pstack

[仓库首页](../../README.md) · [十章原文](#pstack-chapters) · [动手练习](#pstack-lab) · [演讲与访谈](#pstack-media) · [面试自测](#pstack-interview)

Lauren Tan（[@poteto](https://github.com/poteto)，中文社区常称“土豆姐”）把自己使用编程智能体的工作方法做成了 [pstack](https://github.com/cursor/plugins/tree/main/pstack)。这份中文导读按 2026 年 12 月 16 日的公开版整理。原文和视频可直接点开，下面的书目检索案例和练习由本站编写。

**第一次读，先试这道题。** 搜索两次，第二次的结果先回来，屏幕最后却显示第一次的结果。你怎么让 Agent 证明它修好了？先把“最后”说清楚，再选工具。这里需要满足的条件是**最近一次发起的查询决定展示内容**，响应到达顺序可以任意变化。

- **只留 15 分钟** · 看 [02 交代目标](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/02-poteto-mode.md) 和 [06 验收](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/06-verify-and-ship.md)，手推下方三组事件。
- **准备做项目** · 从 03 追查状态写入点，按 05 先写失败用例，最后用 09 检验把这套流程写成 Skill 是否有帮助。
- **准备面试** · 讲清一条失败轨迹、一条可重复的验收规则和一个容易漏掉的反例。末尾有两道带参考答案的练习。

<a id="pstack-chapters"></a>

## 十章原文，按手头的问题选

[官方教程目录](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/README.md) · [本次核对的版本](https://github.com/cursor/plugins/tree/ddb8f8d2a0ba1b73f23431b5f03c80a3dfc6a108/pstack/docs/guide)

| 遇到的问题 | 原文章节 | 读完试一件事 |
| --- | --- | --- |
| 第一次配置 | [01 · Set up pstack](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/01-setup.md) | 确认能用的模型、推理预算和项目验证方式。 |
| 任务有点含糊 | [02 · Route work](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/02-poteto-mode.md) | 用 `/poteto-mode` 写出观察到的现象和完成条件。 |
| 不知道从哪查 | [03 · Understand the code](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/03-understand.md) | 用 `/how` 追到状态写入点，用 `/why` 查当初引入它的原因。 |
| 有两种修法 | [04 · Design](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/04-design.md) | 比较取消旧请求和校验请求序号各能处理哪些失败。 |
| 代码看似修好了 | [05 · Build and clean](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/05-build-and-clean.md) | 用 `/tdd` 先稳定复现，检查失败原因是否确实命中问题。 |
| 怎么证明改对了 | [06 · Verify and ship](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/06-verify-and-ship.md) | 从真实入口复测，保留改动前后同一条输入序列的输出。 |
| 想让 Agent 独立跑很久 | [07 · Overnight](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/07-overnight.md) | 写下允许修改的范围、停止条件、最大预算和待复核的决定。 |
| 总要重复同一种反馈 | [08 · Principles](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/08-principles.md) | 找出可以由类型系统、静态检查或测试执行的一条规则。 |
| 想改自己的 Skill | [09 · Make it yours](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md) | 把同一批任务分给新旧版本，隐藏版本名后评分。 |
| 想找相似例子 | [10 · Recipes and pitfalls](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/10-recipes-and-pitfalls.md) | 挑一个相近的例子，替换成自己项目的输入、约束和验收标准。 |

在 Cursor 对话框中按第 01 章依次输入 `/add-plugin pstack` 和 `/setup-pstack`。下面的练习只用 Python 标准库，也适合在其他编程助手里手动跑一遍。

<a id="pstack-lab"></a>

## 动手练习 · 修复乱序返回的搜索结果

假设一个书目检索页面，每次输入都会发出新请求。用请求序号标记用户意图，响应里只有请求序号和结果。先看三组虚构事件，试着猜哪组会让“谁最后返回就显示谁”出错。

| 事件按发生顺序排列 | 最终应显示 | 检查点 |
| --- | --- | --- |
| 发出 1，收到 1，发出 2，收到 2 | 2 的结果 | 正常顺序 |
| 发出 1，发出 2，收到 2，收到 1 | 2 的结果 | 旧响应晚到 |
| 发出 1，发出 2，收到 2 的空列表，收到 1 | 空列表 | 空结果也要覆盖旧内容 |

### 第一步 · 让 Agent 把失败说清楚

> 先只读分析。列出请求发出、响应返回、页面写入这三个事件的顺序。给出一条能稳定复现的最短序列，指出错误首次出现在哪次写入，再说明用什么断言判定修复成功。

固定事件顺序可以重复触发竞态。随机加延时的测试偶尔会通过，难以判断修复是否生效。

### 第二步 · 用同一批输入跑两个版本

把下面的代码保存成 `search_race.py`，执行 `python3 search_race.py`。其中 `guarded=False` 模拟所有响应都能写入，`True` 只接受最新请求的响应。

```python
def replay(events, guarded):
    latest = None
    visible = None
    for event, request, value in events:
        if event == "send":
            latest = request
        elif event == "reply" and (not guarded or request == latest):
            visible = value
    return visible


send1, send2 = ("send", 1, None), ("send", 2, None)
old = ("reply", 1, ["旧书"])
new = ("reply", 2, ["新书"])
empty = ("reply", 2, [])
cases = [
    ([send1, old, send2, new], ["新书"]),
    ([send1, send2, new, old], ["新书"]),
    ([send1, send2, empty, old], []),
]

for guarded in (False, True):
    passed = sum(replay(events, guarded) == want for events, want in cases)
    print(f"guarded={guarded}  {passed}/{len(cases)}")
```

运行结果如下。

```text
guarded=False  1/3
guarded=True  3/3
```

第二组里，请求 2 的结果已经写入，旧响应 1 又覆盖了它。第三组专门抓“新结果为空就沿用旧值”这个缺陷。这里验证的是事件模型，实际页面还要检查错误提示、加载状态以及从页面离开时的处理。

### 第三步 · 给修复增加一个没见过的反例

> 把同一关键词连搜两次。第一次读到旧版本，第二次读到新版本，让旧响应最后返回。禁止用关键词相等判断请求是否过期。给出改前失败、改后通过的记录，并说明旧请求返回错误时，哪个请求有权关闭加载状态。

只校验关键词的方案会放过同词重搜。取消旧请求可以减少浪费，已经进入回调的响应仍需在写入时检查序号。序号应限定在同一个结果视图内，避免两个独立搜索框互相覆盖。

### 第四步 · 判断这条规则值不值得写进 Skill

固定模型、工具、预算和初始版本。在相互独立的会话里比较“原先的提示”和“先给可复现事件，再改代码”。两组都拿到相同任务，留出同词重搜、旧请求报错、清空输入等用例供最后评分。

| 评估项 | 怎么记 |
| --- | --- |
| 功能正确 | 通过全部隐藏行为检查的任务数除以任务总数，超时计失败。 |
| 回归 | 原本通过、改后失败的用例数，单列具体用例。 |
| 花费 | 每个任务记录耗时、模型调用量和人工接管次数，失败任务也纳入。 |
| 盲评 | 打乱两组顺序，隐藏版本名，用同一评分表复核有分歧的结果。 |

假设新版少一次人工接管，却经常把“最新请求失败”吞掉，你会保留哪部分？先把“旧请求不得改变新请求的错误状态”写成测试，再用未参与调试的任务复测。上面的 1/3 和 3/3 只描述这段 Python 示例，两组 Skill 的表现需要另行测量。

<a id="pstack-media"></a>

## 演讲与访谈，看这几个时间点

| 入口 | 片段 | 带着什么问题看 |
| --- | --- | --- |
| [AI Engineer 演讲与逐页讲稿](https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine) | [02:07](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=127s) · [02:43](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=163s) · [12:20](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=740s) | 哪些错误可以靠接口设计消除？哪些只能在程序运行时发现？ |
| [Latent Space 访谈与文字稿](https://latent.space/p/deep_dive_on_grok_bot_1_0_lauren_tan_matt_palmer_spacexsi/) | [17:22](https://www.youtube.com/watch?v=wyM8cSv85hk&t=1042s) · [26:56](https://www.youtube.com/watch?v=wyM8cSv85hk&t=1616s) · [31:32](https://www.youtube.com/watch?v=wyM8cSv85hk&t=1892s) | 复述任务、盲评 Skill、模型和执行环境分别承担什么？ |
| [YC · The Rise of AI Coworkers](https://www.ycombinator.com/library/n0-the-rise-of-ai-coworkers) | [节目原片](https://www.youtube.com/watch?v=y1-9yeYLJUo) | 看协作情境时，记下由谁确定目标、交接信息和最终验收。 |

**X 原文索引** · [Loops You Can Trust](https://x.com/poteto/status/2069824386283319343) · [pstack 上篇](https://x.com/poteto/status/2094457600259842065) · [pstack 下篇](https://x.com/poteto/status/2097732320606507506) · [Automate Anything with Grok Bot](https://x.com/poteto/status/2123159537016533493) · [精简 Agent 指令的实验](https://x.com/poteto/status/2128595523787431957)。这五个地址据[社区整理的来源清单](https://poteto.fyi/en/sources/)收录，原帖可能需要登录，本次仅核对目录。上面的练习依据官方教程、公开演讲和访谈整理。

<a id="pstack-interview"></a>

## 面试自测

1. 新版 Skill 多花了一倍算力，任务成功率也高了，如何判断是指令起作用？[G91 · Skill 盲评](../topics/07-agents-and-tool-use.md#g91)
2. 让 Agent 夜间独立做一轮维护，怎样避免它重复做无效工作？[G92 · 循环与停止条件](../topics/07-agents-and-tool-use.md#g92)
3. 生成的程序大部分用例通过，为什么完整任务仍然失败？[B19 · 行为验收和性能](../topics/14-code-and-embodied-models.md#b19)

继续读 [12 月前沿论文 · 编程智能体验收](frontiers-2026-12.md#coding)。
