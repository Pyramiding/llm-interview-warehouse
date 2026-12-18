# 网页版

[打开网页](https://pyramiding.github.io/llm-interview-warehouse/) · [返回仓库](../README.md)

| 想查什么 | 入口 |
|---|---|
| 按方向看 GitHub Trending 新增 Star | [项目榜](https://pyramiding.github.io/llm-interview-warehouse/trending.html) · [Markdown 快照](../docs/github-trending.md) |
| 面经、题解、岗位、人物和行业动态 | [首页资料库](https://pyramiding.github.io/llm-interview-warehouse/#library) |
| 按岗位方向或一条 JD 准备 | [岗位备战路线](https://pyramiding.github.io/llm-interview-warehouse/preparation.html) |
| 公司与团队、工业案例、技能与开源实验 | [团队与技术](https://pyramiding.github.io/llm-interview-warehouse/technology.html) |
| 模拟面试、基准实测、27 届校招、项目或竞赛 | [面试实战与选型](https://pyramiding.github.io/llm-interview-warehouse/career.html) · [算法竞赛清单](https://pyramiding.github.io/llm-interview-warehouse/career.html?module=competitions) |

## 浏览与阅读

- 首页搜索可同时查面经、题解、参考资料、岗位、人物、话题和裁员动态。点击顶部搜索或按 `Cmd/Ctrl + K` 打开，用上下键选择，按 Enter 查看详情，按 Esc 关闭。团队案例、模拟题和竞赛可在对应页面筛选。
- 进入「找岗位」后可以按发布时间排序，或筛「只看官网可投」。岗位详情附核验日期，也能直接打开这条 JD 的备战路线。
- 资料详情会标明已读正文、仅搜索摘要或付费截断等情况。阅读时可沿当前筛选结果查看上一条或下一条，也可以复制单条链接。
- 列表可切换详细卡片和紧凑显示。布局和收藏保存在当前浏览器。粒子动效可暂停，并遵循系统的减少动态效果设置。

## 本地预览

在仓库根目录运行下面两条命令，需要 Python 3.10 或更高版本。

```sh
python3 tools/build_site.py
python3 -m http.server 8876 --directory _site
```

然后在浏览器打开 `http://localhost:8876/`。构建结果会写入 `_site/`，提交时保留源码和资料文件即可。

## 更新与发布

面经和岗位资料在 `data/` 中维护，题解编辑 `docs/topics/` 与 `docs/preparation/`。本目录是网页的 HTML、CSS 和 JavaScript 源码。构建脚本会打包页面所需资料和题解正文。

`main` 分支更新后，Pages 工作流通过检查即发布。PR 会构建并运行检查。迁移仓库时，检查 `SITE_URL`、`REPO_URL` 和入口链接。 [Pages 工作流](../.github/workflows/pages.yml) · [GitHub Pages 发布设置](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

下面的 JavaScript 检查需要 Node.js 18 或更高版本。

```sh
python3 tools/build_site.py
python3 tools/check_site.py
node --check _site/app.js
node tools/check_site.mjs
```

这组检查覆盖源记录、日期、题目编号、生成结果、组合筛选、分页、分享参数、HTML 转义和链接协议。页面使用原生 HTML、CSS 和 JavaScript。 [Linear 层级整理](https://linear.app/now/behind-the-latest-design-refresh) · [Hugging Face 分类筛选](https://huggingface.co/models) · [shadcn/ui Command 交互](https://ui.shadcn.com/docs/components/command)

## 真实浏览器端到端测试

浏览器测试需要 Node.js 20 或更高版本，测试时请留出 8876 端口。

```sh
npm ci
npx playwright install --with-deps chromium
npm run test:e2e
```

Playwright 会在 `127.0.0.1:8876` 自动构建并启动站点，运行桌面与移动视口两组 Chromium 测试。使用本机 Chromium 时可设置 `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` 为可执行文件的绝对路径。

测试覆盖搜索与筛选、链接分享、历史导航、详情阅读、收藏同步、加载恢复、主题和移动布局。第三方请求在测试环境被拦截。移动项目模拟触摸与视口。失败时可以在工作流产物或本地 `playwright-report/` 查截图、trace 和 HTML 报告。 [浏览器测试工作流](../.github/workflows/browser-tests.yml)

## 访问统计

首页页尾显示访问次数。受保护的后台供管理员核查 IP 明细。 [统计说明](../analytics/README.md) · [管理员后台](https://llm-interview-analytics.givingalder513.chatgpt.site/)
