"""Validate the career modules and generate their GitHub Markdown indexes."""
from __future__ import annotations

import json
import re
from datetime import date
from pathlib import PurePosixPath

from campus_history import STATUSES, cohort_jobs
from recruiting import ROOT, SITE_URL, STATUS_LABELS, is_https, recruiting_url

MODULES = {
    'mock': ('模拟面试与评分', 'mock-interviews.md'),
    'benchmarks': ('技术选型与实测', 'benchmarks.md'),
    'campus': ('27 届校招与招聘趋势', 'campus-2027.md'),
    'portfolio': ('项目作品集与面试复盘', 'portfolio.md'),
    'competitions': ('算法竞赛清单', 'competitions.md'),
}
CAMPAIGN_STAGES = {'秋招', '春招', '提前批', '实习专项', '校招'}
CAMPAIGN_LABELS = {'open': '在公开网申窗口内', 'check': '网申待确认', 'closed': '已过所列截止日期'}
QUESTIONS = ('基础', '项目深挖', '系统设计')
CAMPUS_JOB_FIELDS = ('id', 'title', 'company', 'company_key', 'direction', 'accessed', 'job_status', 'url', 'cities')
REPO_URL = 'https://github.com/Pyramiding/llm-interview-warehouse'

CONTEST_SERIES = {
    'kdd': 'KDD Cup', 'kaggle': 'Kaggle', 'tianchi': '阿里云天池',
    'tencent-bigdata': '腾讯大数据竞赛', 'tencent-ads': '腾讯广告大赛',
    'recsys': 'ACM RecSys Challenge', 'other-china': '国内其他赛事', 'other-global': '国际其他赛事',
}
CONTEST_DIRECTIONS = {
    'retrieval': '搜索与检索', 'recsys': '推荐系统', 'ads': '计算广告',
    'nlp': 'NLP', 'llm': '大模型', 'vision': '计算机视觉', 'speech': '语音与音频',
    'forecast': '时间序列与预测', 'graph': '图学习', 'tabular': '表格机器学习',
    'science': '科学计算', 'optimization': '优化与强化学习', 'security': '风控与安全',
    'other': '其他',
}



def read_source(slug):
    return json.loads((ROOT / 'data' / f'career-{slug}.json').read_text())


def check_fields(row, required, other=()):
    expected = set(required) | set(other)
    assert isinstance(row, dict) and row.keys() == expected, (row, expected)
    assert all(isinstance(row[key], str) and row[key].strip() for key in required), required


def check_lines(items, exact=None):
    assert isinstance(items, list) and items, items
    assert exact is None or len(items) == exact, items
    assert all(isinstance(item, str) and item.strip() for item in items), items
    assert len(set(items)) == len(items), items


def check_ids(rows):
    assert isinstance(rows, list) and rows, rows
    ids = [row['id'] for row in rows]
    assert all(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', key) for key in ids), ids
    assert len(set(ids)) == len(ids), ids


def check_date(value):
    assert isinstance(value, str) and date.fromisoformat(value).isoformat() == value, value


def check_public_links(refs):
    assert isinstance(refs, list) and refs, refs
    for ref in refs:
        check_fields(ref, ('title', 'url'))
        assert is_https(ref['url']), ref['url']
    assert len({ref['url'] for ref in refs}) == len(refs), refs


def check_repo_file(reference, directory):
    path = reference.partition('#')[0]
    parts = PurePosixPath(path).parts
    assert parts[:len(directory)] == directory and '..' not in parts, path
    assert (ROOT / path).is_file(), path


def check_mock_rounds(rows, directions):
    check_ids(rows)
    assert {row['direction'] for row in rows} == directions.keys() and len(rows) == len(directions)
    seen = set()
    for row in rows:
        check_fields(row, ('id', 'direction'), ('minutes', 'questions'))
        assert type(row['minutes']) is int and row['minutes'] > 0, row['id']
        assert [question['title'] for question in row['questions']] == list(QUESTIONS), row['id']
        for question in row['questions']:
            check_fields(question, ('title', 'prompt'), ('followups', 'criteria'))
            assert question['prompt'] not in seen, row['id']
            seen.add(question['prompt'])
            check_lines(question['followups'], 2)
            check_lines(question['criteria'], 3)


def check_benchmarks(rows):
    check_ids(rows)
    check_repo_file('tools/benchmarks/career.py', ('tools', 'benchmarks'))
    for row in rows:
        check_fields(
            row,
            ('id', 'title', 'question', 'environment', 'data', 'method', 'finding', 'limits', 'command'),
            ('columns', 'rows', 'refs'),
        )
        check_lines(row['columns'])
        assert isinstance(row['rows'], list) and row['rows'], row['id']
        for result in row['rows']:
            assert isinstance(result, list) and len(result) == len(row['columns']), row['id']
            assert all(isinstance(value, str) and value.strip() for value in result), row['id']
        assert 'tools/benchmarks/career.py' in row['command'], row['id']
        check_public_links(row['refs'])


def check_projects(rows):
    check_ids(rows)
    for row in rows:
        check_fields(
            row,
            ('id', 'title', 'area', 'brief', 'data', 'architecture', 'baseline',
             'deployment', 'cost', 'observed', 'command', 'script'),
            ('acceptance', 'failures', 'material', 'review', 'links'),
        )
        for key in ('acceptance', 'failures', 'material', 'review'):
            check_lines(row[key])
        check_repo_file(row['script'], ('tools',))
        assert row['script'] in row['command']
        assert isinstance(row['links'], list) and row['links'], row['id']
        for link in row['links']:
            check_fields(link, ('title', 'path'))
            check_repo_file(link['path'], ('docs',))


def check_campus(campus):
    check_fields(campus, ('checked',), ('entries',))
    check_date(campus['checked'])
    check_ids(campus['entries'])
    for row in campus['entries']:
        check_fields(
            row, ('id', 'company', 'stage', 'title', 'summary', 'status', 'observed'),
            ('due', 'source'),
        )
        assert row['stage'] in CAMPAIGN_STAGES and row['status'] in CAMPAIGN_LABELS, row['id']
        assert isinstance(row['due'], str), row['id']
        if row['due']:
            check_date(row['due'])
        check_public_links([row['source']])


def check_history(history):
    assert isinstance(history, list) and history, history
    previous = None
    for row in history:
        check_fields(row, ('date', 'commit'), ('total', 'status', 'added', 'removed', 'companies'))
        check_date(row['date'])
        assert re.fullmatch(r'[a-f0-9]{40}', row['commit']), row
        assert type(row['total']) is int and row['total'] >= 0, row
        assert row['status'].keys() == set(STATUSES), row
        assert all(type(value) is int and value >= 0 for value in row['status'].values()), row
        assert all(
            isinstance(key, str) and key.strip() and type(value) is int and value > 0
            for key, value in row['companies'].items()
        ), row
        assert sum(row['status'].values()) == sum(row['companies'].values()) == row['total'], row
        if previous is None:
            assert row['added'] is None and row['removed'] is None, row
        else:
            assert row['date'] > previous['date'], row
            assert all(type(row[key]) is int and row[key] >= 0 for key in ('added', 'removed')), row
            assert row['added'] <= row['total'] and row['removed'] <= previous['total'], row
            assert previous['total'] + row['added'] - row['removed'] == row['total'], row
        previous = row


def competition_catalog():
    rows = read_source('competitions')
    check_ids(rows)
    titles = set()
    for row in rows:
        fields = ('year', 'metric', 'source')
        if 'also_series' in row:
            fields += ('also_series',)
        check_fields(row, ('id', 'series', 'title', 'direction', 'task'), fields)
        assert row['series'] in CONTEST_SERIES and row['direction'] in CONTEST_DIRECTIONS, row['id']
        aliases = row.get('also_series', [])
        assert isinstance(aliases, list) and len(set(aliases)) == len(aliases), row['id']
        assert set(aliases) <= CONTEST_SERIES.keys() - {row['series']}, row['id']
        assert type(row['year']) is int and 1997 <= row['year'], row['id']
        assert isinstance(row['metric'], str), row['id']
        key = row['title'].casefold(), row['year']
        assert key not in titles, key
        titles.add(key)
        check_public_links([row['source']])
    entries = sorted(rows, key=lambda row: (-row['year'], row['title'].casefold(), row['id']))
    return {'entries': entries, 'series': CONTEST_SERIES, 'directions': CONTEST_DIRECTIONS}


def career_catalog(recruiting):
    directions = recruiting['directions']
    mocks = read_source('mocks')
    benchmarks = read_source('benchmarks')
    projects = read_source('projects')
    campus = read_source('campus')
    history = read_source('campus-history')
    check_mock_rounds(mocks, directions)
    check_benchmarks(benchmarks)
    check_projects(projects)
    check_campus(campus)
    check_history(history)
    jobs = [{key: job[key] for key in CAMPUS_JOB_FIELDS} for job in cohort_jobs(recruiting)]
    return {
        'mocks': mocks,
        'benchmarks': benchmarks,
        'projects': projects,
        'campus': {**campus, 'jobs': jobs},
        'history': history,
        'directions': directions,
        'competitions': competition_catalog(),
    }


def linked(title, url):
    return f'[{title}]({url})'


def document(module, blurb):
    title, _ = MODULES[module]
    tabs = ' · '.join(linked(label, path) for label, path in MODULES.values())
    return [
        f'# {title}', '',
        f'[打开网页版]({SITE_URL}career.html?module={module}) · [返回首页](../../README.md)', '',
        tabs, '', blurb, '',
    ]


def heading(level, title, key=None):
    lines = [f'{"#" * level} {title}', '']
    return [f'<a id="{key}"></a>', '', *lines] if key else lines


def bullets(items):
    return [*(f'- {item}' for item in items), '']


def command_line(command):
    return ['~~~sh', command, '~~~', '']


def table(columns, rows):
    def line(cells):
        escaped = [str(cell).replace('|', r'\|').replace('\n', '<br>') for cell in cells]
        return '| ' + ' | '.join(escaped) + ' |'

    return [line(columns), line(['---'] * len(columns)), *(line(row) for row in rows), '']


def mock_index(catalog):
    lines = document(
        'mock',
        '13 套独立编写的模拟面试，覆盖现有岗位方向。每套包含基础、项目深挖和系统设计。'
        '先口述自己的解法，再对照 2 个追问和 3 个可核对评分点。每满足一项得 1 分，每套满分 9 分。'
        '分数用于自评。场景和数值均为练习用的虚构内容。',
    )
    for mock in catalog['mocks']:
        lines.extend(heading(2, catalog['directions'][mock['direction']], mock['id']))
        lines.extend([f'建议用时 {mock["minutes"]} 分钟。', ''])
        for question in mock['questions']:
            lines.extend(heading(3, question['title']))
            lines.extend([question['prompt'], ''])
            lines.extend(heading(4, '追问'))
            lines.extend(bullets(question['followups']))
            lines.extend(heading(4, '评分点'))
            lines.extend(bullets(question['criteria']))
    return lines


def benchmarks_index(catalog):
    lines = document(
        'benchmarks',
        '固定随机种子生成全部输入，在相同口径下对比检索和 CPU 批处理方案。'
        '计时结果对应表中记录的设备与实现。用附带命令可以重跑。',
    )
    lines.extend(['[运行脚本](../../tools/benchmarks/career.py)', ''])
    for row in catalog['benchmarks']:
        lines.extend(heading(2, row['title'], row['id']))
        lines.extend([row['question'], ''])
        lines.extend(bullets([f'**环境** · {row["environment"]}', f'**数据** · {row["data"]}', f'**方法** · {row["method"]}']))
        lines.extend(table(row['columns'], row['rows']))
        lines.extend([row['finding'], '', f'**适用范围** · {row["limits"]}', ''])
        lines.extend(command_line(row['command']))
        lines.extend([' · '.join(linked(ref['title'], ref['url']) for ref in row['refs']), ''])
    return lines


def campus_index(catalog):
    campus = catalog['campus']
    lines = document(
        'campus',
        f'公开招聘活动核验于 {campus["checked"]}。同时提供符合 27 届条件的站内岗位档案和历史快照。'
        '活动状态以核验时的来源页为准，投递前请打开来源确认最新安排。',
    )
    lines.extend(heading(2, '公开招聘活动'))
    for row in campus['entries']:
        lines.extend(heading(3, f'{row["company"]} · {row["title"]}', row['id']))
        due = row['due'] or '公开页面未说明'
        lines.extend([
            f'{row["stage"]} · {CAMPAIGN_LABELS[row["status"]]} · 截止 {due}', '',
            row['summary'], '', row['observed'], '',
            linked(row['source']['title'], row['source']['url']), '',
        ])
    lines.extend(heading(2, '仓库历史快照'))
    lines.extend([
        '每个快照只统计站内标记为校招、来源为招聘官网、已读公开 JD 且标题明确写 27 届或 2027 届的记录。'
        '新增与移出通过相邻快照的岗位来源 URL 比对，反映仓库收录变化。'
        '表中的有投递入口沿用旧档案里的当时状态。快照数量有限，适合查看样本变化。', '',
    ])
    history_rows = []
    for row in catalog['history']:
        history_rows.append([
            linked(row['date'], f'{REPO_URL}/blob/{row["commit"]}/data/jobs.json'),
            row['total'],
            *(row['status'][key] for key in STATUSES),
            row['added'] if row['added'] is not None else '—',
            row['removed'] if row['removed'] is not None else '—',
            '、'.join(f'{name} {count}' for name, count in row['companies'].items()) or '—',
        ])
    lines.extend(table(
        ['快照日期', '站内样本', *(STATUS_LABELS[key] for key in STATUSES), '新增收录', '移出样本', '公司样本'],
        history_rows,
    ))
    lines.extend(['[历史统计脚本](../../tools/campus_history.py)', ''])
    lines.extend(heading(2, '符合条件的站内岗位档案'))
    lines.extend([f'以下 {len(campus["jobs"])} 条记录来自站内该口径的公开档案，状态随旧核验日期一同显示。', ''])
    lines.extend(table(
        ['公司', '岗位档案', '方向', '城市', '档案核验日', '档案状态', '招聘官网'],
        [
            [
                job['company'], linked(job['title'], recruiting_url(record=job['id'])),
                catalog['directions'][job['direction']], '、'.join(job['cities']) or '未说明', job['accessed'],
                STATUS_LABELS[job['job_status']], linked('官网来源', job['url']),
            ]
            for job in campus['jobs']
        ],
    ))
    return lines


def portfolio_index(catalog):
    lines = document(
        'portfolio',
        '从零生成的数据和演示脚本可直接用于练习。每个项目提供做完的标准、适合放进作品集的材料和面试复盘问题。'
        '成本估算按条目所写的假设理解。',
    )
    for row in catalog['projects']:
        lines.extend(heading(2, row['title'], row['id']))
        lines.extend([f'**{row["area"]}** · {row["brief"]}', ''])
        lines.extend(bullets([
            f'**数据** · {row["data"]}', f'**架构** · {row["architecture"]}',
            f'**基线** · {row["baseline"]}', f'**实跑** · {row["observed"]}',
            f'**部署** · {row["deployment"]}', f'**成本** · {row["cost"]}',
        ]))
        lines.extend(command_line(row['command']))
        lines.extend([linked('运行脚本', '../../' + row['script']), ''])
        for label, field in (
            ('验收', 'acceptance'), ('典型失败', 'failures'),
            ('作品集材料', 'material'), ('面试复盘', 'review'),
        ):
            lines.extend(heading(3, label))
            lines.extend(bullets(row[field]))
        lines.extend([' · '.join(linked(link['title'], '../../' + link['path']) for link in row['links']), ''])
    return lines


def competitions_index(catalog):
    contests = catalog['competitions']
    entries = contests['entries']
    groups = {
        series: [entry for entry in entries if entry['series'] == series]
        for series in contests['series']
    }
    lines = document(
        'competitions',
        f'收录 {len(entries)} 条有公开出处的赛事或赛题，年份按届次或开赛年份。'
        '同届有独立任务的赛道分别列出。联办赛事归入一个主分组，网页版也可检索关联平台。'
        '清单可用于找题或复盘，参赛和数据使用条件以原页为准。'
        '评测栏中的「见赛题页」表示此处未收录确切指标。',
    )
    lines.extend([' · '.join(
        linked(f'{contests["series"][key]}（{len(group)}）', f'#series-{key}')
        for key, group in groups.items() if group
    ), ''])
    for key, group in groups.items():
        if not group:
            continue
        lines.extend(heading(2, contests['series'][key], f'series-{key}'))
        lines.extend(table(['年份', '赛事或赛题', '方向', '任务', '评测', '原始来源'], [
            [
                row['year'], row['title'], contests['directions'][row['direction']],
                row['task'] + (' 同时可从 ' + '、'.join(contests['series'][key] for key in row['also_series']) + ' 筛选。'
                               if row.get('also_series') else ''),
                row['metric'] or '见赛题页', linked(row['source']['title'], row['source']['url']),
            ]
            for row in group
        ]))
    return lines


def build_career_indexes(recruiting):
    catalog = career_catalog(recruiting)
    output = ROOT / 'docs' / 'career'
    output.mkdir(parents=True, exist_ok=True)
    for module, renderer in (
        ('mock', mock_index), ('benchmarks', benchmarks_index),
        ('campus', campus_index), ('portfolio', portfolio_index), ('competitions', competitions_index),
    ):
        _, name = MODULES[module]
        (output / name).write_text('\n'.join(renderer(catalog)).rstrip() + '\n')
