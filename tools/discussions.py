"""Load curated community posts and render their GitHub index."""
from __future__ import annotations

import json
import re
from datetime import date
from urllib.parse import urlencode, urlsplit

from recruiting import ROOT, SITE_URL, is_https

PLATFORM_HOSTS = {
    '知乎': ('zhihu.com',),
    '脉脉': ('maimai.cn',),
    '大厂观察': ('innews.site',),
    '凤凰网科技': ('ifeng.com',),
    '澎湃新闻': ('thepaper.cn',),
    'IT之家': ('ithome.com',),
    '36氪': ('36kr.com',),
    '新浪财经': ('sina.com.cn',),
    '雷峰网': ('leiphone.com',),
    '第一财经': ('yicai.com',),
    '美团技术团队': ('tech.meituan.com',),
    '路透社': ('reuters.com',),
    '公司官网': ('anthropic.com', 'microsoft.com', 'openrouter.ai', 'google.com', 'langchain.com', 'zyphra.com'),
    'Hugging Face': ('huggingface.co',),
    'Engadget': ('engadget.com',),
    'TechCrunch': ('techcrunch.com',),
    '小红书': ('xiaohongshu.com', 'xhslink.com', 'xhslink.cn'),
    '牛客网': ('nowcoder.com',),
    '微信公众号': ('mp.weixin.qq.com',),
    'X': ('x.com', 'twitter.com'),
    'V2EX': ('v2ex.com',),
    'Hacker News': ('news.ycombinator.com',),
    'LINUX DO': ('linux.do',),
    'Reddit': ('reddit.com',),
    'GitHub': ('github.com',),
}
VERIFICATION_LABELS = {'opened': '已读原帖', 'excerpt': '已读公开摘录'}


def load_discussions():
    data = json.loads((ROOT / 'data/discussions.json').read_text())
    categories = data['categories']
    assert categories and all(re.fullmatch(r'[a-z]+', key) and label.strip() for key, label in categories.items())
    ids, urls = set(), set()
    for row in data['discussions']:
        key = row['id']
        url = row['url']
        assert re.fullmatch(r'DISC\d{3,4}', key) and key not in ids, f'Invalid or duplicate ID: {key}'
        assert is_https(url) and url not in urls, f'Invalid or duplicate original link: {key}'
        host = urlsplit(url).hostname
        assert any(host == domain or host.endswith('.' + domain)
                   for domain in PLATFORM_HOSTS[row['platform']]), f'Platform must match the original link: {key}'
        assert row['category'] in categories, f'Unknown discussion category: {key}'
        assert row['verification'] in VERIFICATION_LABELS, f'Unknown verification status: {key}'
        assert all(row[field].strip() for field in ('title', 'post_type', 'summary', 'angle')), f'Missing discussion text: {key}'
        checked = date.fromisoformat(row['accessed'])
        if row['published'] is not None:
            assert date.fromisoformat(row['published']) <= checked, f'Future publication: {key}'
        if row['verification'] == 'excerpt':
            assert row['note'].strip(), f'Missing note about partial access: {key}'
        if row.get('evidence_url'):
            assert is_https(row['evidence_url']) and row['evidence_label'].strip(), f'Invalid evidence link: {key}'
        related = {url, row.get('evidence_url')}
        for source in row.get('related_sources', []):
            link = source['url']
            assert is_https(link) and source['label'].strip(), f'Invalid related source: {key}'
            assert link not in related, f'Duplicate related source: {key}'
            related.add(link)
        ids.add(key)
        urls.add(url)
    return data


def build_github_index(rows, categories):
    """Link GitHub threads to the full discussion notes without copying their summaries."""
    github = [row for row in rows if row['platform'] == 'GitHub']
    query = urlencode({'view': 'discussions', 'platform': 'GitHub'})
    groups = {key: [row for row in github if row['category'] == key] for key in categories}
    lines = [
        '# GitHub 话题索引', '',
        '[GitHub Trending 项目与涨星记录](github-trending.md)', '',
        f'[在网页筛选这 {len(github)} 条话题]({SITE_URL}?{query}#library) · [全部来源](discussions.md) · [仓库首页](../README.md)', '',
        '点标题读中文摘要和讨论焦点，点来源看原帖。日期按发帖或创建 PR 的时间排列，合并时间见条目备注。',
        '提案记录的是作者的建议。PR 已合并只说明代码进入了目标分支，具体版本是否包含该改动还要查发布记录。', '',
        ' · '.join(f'[{categories[key]}（{len(group)}）](#github-{key})' for key, group in groups.items() if group), '',
    ]
    for key, group in groups.items():
        if not group:
            continue
        lines.extend([
            f'<a id="github-{key}"></a>', '', f'## {categories[key]}', '',
            f'[在网页看这一组]({SITE_URL}?{query}&discussion_category={key}#library)', '',
            '| 日期 | 话题 | 来源 | 相关链接 |', '|---|---|---|---|',
        ])
        for row in group:
            path = urlsplit(row['url']).path.strip('/').split('/')
            project = 'GitHub Community' if path[:2] == ['orgs', 'community'] else '/'.join(path[:2])
            title = row['title'].replace('|', r'\|')
            detail = f'[{title}](discussions.md#{row["id"].lower()})'
            source = f'[{project} · {row["post_type"]}]({row["url"]})'
            related = f'[{row["evidence_label"]}]({row["evidence_url"]})' if row.get('evidence_url') else '—'
            lines.append(f'| {row["published"] or "日期未确认"} | {detail} | {source} | {related} |')
        lines.append('')
    (ROOT / 'docs/github-discussions.md').write_text('\n'.join(lines).rstrip() + '\n')


def build_discussion_index():
    data = load_discussions()
    rows = sorted(data['discussions'], key=lambda row: (row['published'] or '', row['id']), reverse=True)
    lines = [
        '# 算法圈话题', '', f'[打开网页话题区]({SITE_URL}?view=discussions#library) · [返回仓库首页](../README.md)', '',
        '收录算法和大模型相关的大厂动态、职场讨论、公开观点与实测。标题为整理稿，正文和评论见原帖。',
        '大厂动态收录日报、人事报道和社区观点。有对应的公司回应、公告或报道时，附在条目下方。',
        '日期为原帖发布时间。部分页面需登录或在 App 里继续阅读，已知限制见各条备注。', '',
        f'共 {len(rows)} 条，按话题分组，组内按发帖日期倒序。', '',
    ]
    by_category = {key: [row for row in rows if row['category'] == key] for key in data['categories']}
    lines.extend([' · '.join(f'[{label}（{len(by_category[key])}）](#discussions-{key})'
                             for key, label in data['categories'].items() if by_category[key]), ''])
    channel_links = []
    for platform in ('GitHub', '脉脉', '小红书', '知乎', 'X'):
        count = sum(row['platform'] == platform for row in rows)
        if count:
            query = urlencode({'view': 'discussions', 'platform': platform})
            channel_links.append(f'[{platform}（{count}）]({SITE_URL}?{query}#library)')
    if channel_links:
        lines.extend(['在网页按来源浏览 ' + ' · '.join(channel_links), ''])
    build_github_index(rows, data['categories'])
    lines.extend(['[X 前沿文章与讨论](x-frontier.md) · [GitHub 话题索引](github-discussions.md) · [GitHub Trending 项目榜](github-trending.md) · [热点人物与资料核对](people-in-the-news.md)', ''])
    for category, label in data['categories'].items():
        selected = by_category[category]
        if not selected:
            continue
        lines.extend([f'<a id="discussions-{category}"></a>', '', f'## {label}', ''])
        for row in selected:
            published = row['published'] or ('发帖日未确认' if category == 'spotlight' else '日期未确认')
            verification = VERIFICATION_LABELS[row['verification']]
            links = [f'[看原帖]({row["url"]})']
            if row.get('evidence_url'):
                links.append(f'[{row["evidence_label"]}]({row["evidence_url"]})')
            links.extend(f'[{source["label"]}]({source["url"]})' for source in row.get('related_sources', []))
            lines.extend([
                f'<a id="{row["id"].lower()}"></a>', '', f'### {row["title"]}', '',
                f'{row["platform"]} · {row["post_type"]} · {published} · {verification}', '', row['summary'], '',
                f'**讨论焦点** {row["angle"]}', '',
            ])
            if row.get('note'):
                lines.extend([row['note'], ''])
            lines.extend([f'查阅于 {row["accessed"]} · ' + ' · '.join(links), ''])
    (ROOT / 'docs/discussions.md').write_text('\n'.join(lines).rstrip() + '\n')
