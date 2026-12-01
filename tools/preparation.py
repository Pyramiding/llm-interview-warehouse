"""Build the role preparation routes and the public lab run log."""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import date

from recruiting import ROOT, SITE_URL

RUN_LABELS = {
    'passed': '实跑通过',
    'partial': '部分验证',
    'failed': '实跑未通过',
    'unverified': '暂无实跑记录',
}
STAGES = {'campus': '校招与实习', 'experienced': '社招'}


def text_fields(row, *fields):
    assert all(isinstance(row.get(key), str) and row[key].strip() for key in fields), fields


def checklist(items):
    assert len(items) >= 3 and all(isinstance(item, str) and item.strip() for item in items)


def load_routes(directions, topic_codes, technology):
    rows = json.loads((ROOT / 'data/preparation-routes.json').read_text())
    routes = {row['direction']: row for row in rows}
    assert len(rows) == len(routes) and routes.keys() == directions.keys()
    case_ids = {row['id'] for row in technology['cases']}
    lab_ids = {row['id'] for row in technology['labs']}
    for direction, row in routes.items():
        text_fields(row, 'goal')
        for stage in STAGES:
            checklist(row[stage])
        drill = row['drill']
        text_fields(drill, 'prompt')
        checklist(drill['followups'])
        checklist(drill['rubric'])
        for field, choices, minimum in (
            ('cases', case_ids, 3), ('labs', lab_ids, 3),
            ('interview_topics', topic_codes, 2), ('practice', topic_codes, 2),
        ):
            values = row[field]
            assert len(set(values)) == len(values) >= minimum and set(values) <= choices, (direction, field)
    return routes


def load_runs(labs):
    rows = json.loads((ROOT / 'data/reproduction.json').read_text())
    lab_ids = {row['id'] for row in labs}
    seen = set()
    history = defaultdict(list)
    for row in rows:
        text_fields(row, 'lab', 'date', 'status', 'environment', 'command', 'result', 'scope')
        assert row['lab'] in lab_ids and row['status'] in {'passed', 'partial', 'failed'}, row
        assert date.fromisoformat(row['date']).isoformat() == row['date'], row
        key = row['lab'], row['date'], row['environment'], row['command']
        assert key not in seen, key
        seen.add(key)
        history[row['lab']].append(row)
    return {
        lab_id: sorted(runs, key=lambda run: run['date'], reverse=True)
        for lab_id, runs in history.items()
    }


def route_catalog(technology, interviews, topics):
    chapters = {topic['id']: topic for topic in topics}
    routes = load_routes(technology['job_directions'], chapters.keys(), technology)
    opened = [row for row in interviews if row['verification'] == 'opened']
    cases = {row['id']: row['title'] for row in technology['cases']}
    labs = {row['id']: row['title'] for row in technology['labs']}
    enriched = {}
    for direction, route in routes.items():
        topic_order = route['interview_topics']
        weights = {code: len(topic_order) - index for index, code in enumerate(topic_order)}
        matches = []
        for row in opened:
            overlap = sum(weights.get(code, 0) for code in row['topic_ids'])
            if overlap:
                matches.append(dict(id=row['id'], title=row['title'], companies=row['company_keys'],
                                    date=row.get('published') or '', overlap=overlap,
                                    primary=topic_order[0] in row['topic_ids']))
        enriched[direction] = dict(
            route,
            cases=[{'id': item, 'title': cases[item]} for item in route['cases']],
            labs=[{'id': item, 'title': labs[item]} for item in route['labs']],
            practice=[chapters[code] for code in route['practice']],
            interviews=matches,
        )
    return dict(
        routes=enriched, stages=STAGES, directions=technology['job_directions'],
        companies=technology['job_companies'], jobs=technology['jobs'],
        skills={row['id']: row['label'] for row in technology['skills']},
        run_status={lab_id: runs[0]['status'] for lab_id, runs in technology['runs'].items()},
        run_labels=RUN_LABELS,
    )


def build_preparation_index(recruiting, topics, technology):
    topic_docs = {code: (title, filename) for code, title, filename, _ in topics}
    directions = recruiting['directions']
    routes = load_routes(directions, topic_docs.keys(), technology)
    cases = {row['id']: row['title'] for row in technology['cases']}
    labs = {row['id']: row['title'] for row in technology['labs']}
    lines = [
        '# 岗位备战路线', '',
        f'[打开网页版]({SITE_URL}preparation.html) · [返回首页](../../README.md)', '',
        f'为 {len(routes)} 个岗位方向提供校招与实习、社招两套准备清单。'
        '网页版可以选一条现有 JD，查看命中的技能和同方向面经。模拟题用于练习。', '',
        ' · '.join(f'[{label}](#{key})' for key, label in directions.items()), '',
    ]
    for direction, label in directions.items():
        route = routes[direction]
        lines.extend([f'<a id="{direction}"></a>', '', f'## {label}', '', route['goal'], '',
                      f'[网页备战路线]({SITE_URL}preparation.html?direction={direction})', ''])
        for stage, stage_label in STAGES.items():
            lines.extend([f'### {stage_label}', '', *[f'{i}. {step}' for i, step in enumerate(route[stage], 1)], ''])
        lines.extend([
            '### 相关资料', '',
            '- 技术案例 · ' + ' · '.join(f'[{cases[key]}](../technology/industrial-cases.md#{key})' for key in route['cases']),
            '- 开源实战 · ' + ' · '.join(f'[{labs[key]}](../technology/open-source-labs.md#{key})' for key in route['labs']),
            '- 专题练习 · ' + ' · '.join(f'[{topic_docs[key][0]}](../topics/{topic_docs[key][1]})' for key in route['practice']), '',
            '### 模拟面试', '', route['drill']['prompt'], '', '#### 追问', '',
            *[f'- {question}' for question in route['drill']['followups']], '', '#### 自评要点', '',
            *[f'- {criterion}' for criterion in route['drill']['rubric']], '',
        ])
    (ROOT / 'docs/preparation/role-preparation.md').write_text('\n'.join(lines).rstrip() + '\n')


def build_reproduction_index(labs, history):
    known = [lab for lab in labs if lab['id'] in history]
    counts = Counter(runs[0]['status'] for runs in history.values())
    counts['unverified'] = len(labs) - len(known)
    lines = [
        '# 复现记录与踩坑索引', '',
        f'[打开网页筛选]({SITE_URL}technology.html?module=repro) · [实验目录](open-source-labs.md)', '',
        f'覆盖 {len(labs)} 个实战实验，其中 {len(known)} 个有公开的运行记录。下表按最近一次记录标注状态。', '',
        ' · '.join(f'{label} {counts[key]}' for key, label in RUN_LABELS.items()), '',
        '实跑通过表示在记录的环境和范围内达到了验收条件。部分验证表示只检查了部分步骤或最小样本。', '',
        '[提交复现记录](#submit-record)', '', '## 实验状态', '',
        '| 实验 | 最近记录 |', '|---|---|',
    ]
    for lab in known + [row for row in labs if row['id'] not in history]:
        key = lab['id']
        runs = history.get(key, [])
        label = RUN_LABELS[runs[0]['status']] if runs else RUN_LABELS['unverified']
        state = f'[{label} · {runs[0]["date"]}](#{key})' if runs else label
        lines.append(f'| [{lab["title"]}](open-source-labs.md#{key}) | {state} |')
    lines.extend(['', '## 运行记录', ''])
    for lab in known:
        key = lab['id']
        lines.extend([f'<a id="{key}"></a>', '', f'### {lab["title"]}', ''])
        for run in history[key]:
            lines.extend([
                f'**{run["date"]} · {RUN_LABELS[run["status"]]}**', '',
                f'- 环境 · {run["environment"]}',
                f'- 结果 · {run["result"]}',
                f'- 验证范围与踩坑 · {run["scope"]}', '',
                '~~~text', run['command'], '~~~', '',
            ])
    lines.extend([
        '<a id="submit-record"></a>', '', '## 提交复现记录', '',
        '在 [data/reproduction.json](../../data/reproduction.json) 追加一次实际运行的记录并发起 Pull Request。'
        '带上实验 ID、运行日期、状态、操作系统与依赖版本、可重跑的命令、观测结果和验证范围。'
        '可以用去除敏感信息的最小输出说明现象。失败或只验证部分步骤也可以提交。', '',
        '| 字段 | 填写内容 |', '|---|---|',
        '| lab | 使用实验目录的条目 ID |',
        '| date | 运行日期，格式为 YYYY-MM-DD |',
        '| status | 实跑通过用 passed，部分验证用 partial，实跑未通过用 failed |',
        '| environment | 操作系统、架构、CPU 或 GPU、运行时和依赖版本 |',
        '| command | 运行命令及必要的安装、数据准备步骤 |',
        '| result | 实际输出或可核对的指标 |',
        '| scope | 跑过的步骤、与原路线不同的地方和遇到的问题 |', '',
    ])
    (ROOT / 'docs/technology/reproduction.md').write_text('\n'.join(lines))
