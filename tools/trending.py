"""One dated GitHub Trending sample, shared by the Markdown and Pages views."""
import json
import re
from datetime import date
from html import escape

from recruiting import ROOT, SITE_URL

DIRECTIONS = {'model': '大模型与应用', 'agent': 'Agent', 'infra': 'LLM Infra'}
PERIODS = {'monthly': '月榜', 'weekly': '周榜', 'daily': '日榜'}
BOARDS = {'all': '全站', 'python': 'Python', 'jupyter-notebook': 'Jupyter Notebook',
          'go': 'Go', 'typescript': 'TypeScript', 'rust': 'Rust', 'swift': 'Swift',
          'c++': 'C++', 'cuda': 'CUDA'}
METHOD = ('总数和新增均取自 GitHub Trending。点击新增数看对应的全站或语言榜，名次按采集时的页面顺序记录，原榜会滚动更新。'
          '同一项目在同一周期只取一条，优先全站榜。不同周期分别展示，不能相加。')
GROWTH = ('“—”表示本次未在该周期的采集榜单中看到该项目。百分比按新增 ÷（总数 − 新增）估算，'
          '未计入取消 Star 等变化，实际净增率可能不同。')


def load_trending():
    snapshot = json.loads((ROOT / 'data/github-trending.json').read_text())
    date.fromisoformat(snapshot['date'])
    assert re.fullmatch(r'\d\d:\d\d–\d\d:\d\d', snapshot['window'])
    repos, positions = set(), set()
    for row in snapshot['projects']:
        key = row['repo']
        assert re.fullmatch(r'[\w.-]+/[\w.-]+', key, re.ASCII) and key.casefold() not in repos, key
        repos.add(key.casefold())
        assert row['direction'] in DIRECTIONS and row['tag'].strip() and row['summary'].strip(), key
        assert type(row['stars']) is int and row['stars'] > 0 and row['placements'], key
        for period, point in row['placements'].items():
            assert period in PERIODS and point['board'] in BOARDS, key
            assert type(point['rank']) is int and point['rank'] > 0, key
            assert type(point['added']) is int and 0 <= point['added'] <= row['stars'], key
            position = (period, point['board'], point['rank'])
            assert position not in positions, position
            positions.add(position)
    assert set(row['direction'] for row in snapshot['projects']) == set(DIRECTIONS)
    return snapshot


def board_url(board, period):
    path = '' if board == 'all' else '/' + board
    return 'https://github.com/trending' + path + ('' if period == 'daily' else '?since=' + period)


def metric(row, period):
    point = row['placements'].get(period)
    if not point:
        return None
    n = point['added']
    base = row['stars'] - n
    rate = f'≈{100 * n / base:,.2f}%' if base else ''
    if base and 0 < 100 * n / base < .01:
        rate = '不足 0.01%'
    origin = f'{BOARDS[point["board"]]} #{point["rank"]}'
    return board_url(point['board'], period), origin, f'+{n:,}', rate


def build_trending_index():
    data = load_trending()
    rows = data['projects']
    lines = ['# GitHub Trending · 大模型、Agent 与 LLM Infra', '',
             f'[筛选项目与排序]({SITE_URL}trending.html) · [GitHub 话题](github-discussions.md) · [仓库首页](../README.md)', '',
             f'北京时间 {data["date"]} {data["window"]} 采集，共 {len(rows)} 个项目。'
             '各方向内按总 Star 数排列，项目名直达仓库。', '', METHOD + data.get('note', ''), '', GROWTH, '',
             ' · '.join(f'[{label}（{sum(r["direction"] == key for r in rows)}）](#trending-{key})'
                        for key, label in DIRECTIONS.items()), '']
    for direction, label in DIRECTIONS.items():
        lines.extend([f'<a id="trending-{direction}"></a>', '', '## ' + label, '',
                      f'[只看这个方向]({SITE_URL}trending.html?direction={direction})', '',
                      '| 项目与方向 | 总 Star | 月榜新增 | 周榜新增 | 日榜新增 | 项目介绍 |',
                      '|---|---:|---|---|---|---|'])
        for row in sorted(rows, key=lambda r: -r['stars']):
            if row['direction'] != direction:
                continue
            key = row['repo']
            cells = [f'[{key}](https://github.com/{key})<br>{row["tag"]}', f'{row["stars"]:,}']
            for period in PERIODS:
                item = metric(row, period)
                if not item:
                    cells.append('—')
                    continue
                url, origin, count, rate = item
                cells.append(f'[{count}]({url}) {rate}<br>{origin}')
            cells.append(row['summary'].replace('|', r'\|'))
            lines.append('| ' + ' | '.join(cells) + ' |')
        lines.append('')
    (ROOT / 'docs/github-trending.md').write_text('\n'.join(lines).rstrip() + '\n')


def project_html(row):
    key = row['repo']
    cells = []
    for period, label in PERIODS.items():
        item = metric(row, period)
        text = '<span class="missing">—</span>'
        if item:
            url, origin, count, rate = item
            text = (f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer" '
                    f'aria-label="{label}新增 {count}，{rate}，来源 {origin}">'
                    f'<b>{count}</b> <span>{rate}</span><small>{origin}</small></a>')
        cells.append(f'<div><dt>{label}新增</dt><dd>{text}</dd></div>')
    gains = ' '.join(f'data-{p}="{v["added"]}"' for p, v in row['placements'].items())
    return (f'<li data-direction="{row["direction"]}" data-stars="{row["stars"]}" {gains}>'
            f'<div class="project"><div class="topic">{DIRECTIONS[row["direction"]]} · {escape(row["tag"])}</div>'
            f'<h2><a href="https://github.com/{key}" target="_blank" rel="noopener noreferrer">{key} ↗</a></h2>'
            f'<p>{escape(row["summary"])}</p></div><dl><div><dt>总 Star</dt><dd><b>{row["stars"]:,}</b></dd></div>'
            + ''.join(cells) + '</dl></li>')


def trending_replacements(snapshot):
    rows = sorted(snapshot['projects'], key=lambda r: -r['stars'])
    return {'TRENDING_DATE': snapshot['date'], 'TRENDING_WINDOW': snapshot['window'],
            'TRENDING_COUNT': str(len(rows)), 'TRENDING_METHOD': escape(METHOD + snapshot.get('note', '') + GROWTH),
            'TRENDING_ROWS': '\n'.join(map(project_html, rows))}
