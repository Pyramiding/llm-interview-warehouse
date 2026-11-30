"""Validate researcher profiles and render the GitHub directory."""
from __future__ import annotations

import json
import re
from urllib.parse import urlencode

from recruiting import ROOT, SITE_URL, is_https

SECTION_LABELS = {
    'llm': '大模型人物',
    'foundations': '计算机、人工智能与机器学习',
}
TEAM_GROUPS = {
    'domestic': '国内 AI 公司与实验室',
    'international': '海外 AI 公司与实验室',
}
FOCUS_LABELS = {
    'new-generation': '新一代大模型人物',
    'nineties': '90 后（出生年份已核实）',
    'leaders': 'AI 领军人物',
}
HOMEPAGE_LABELS = {
    'personal': '个人主页',
    'institution': '机构人物页',
    'archive': '历史档案',
    'developer': '个人开发主页',
    'professional': '职业主页',
    'bibliography': '学术作者页',
}


def load_people():
    data = json.loads((ROOT / 'data/people.json').read_text())
    areas, teams, people = data['areas'], data.get('teams', {}), data['people']
    assert all(re.fullmatch(r'[a-z]+(?:-[a-z]+)*', key) and key not in SECTION_LABELS for key in areas)
    assert {area['section'] for area in areas.values()} == set(SECTION_LABELS)
    assert all(area['label'].strip() for area in areas.values())
    for key, team in teams.items():
        assert re.fullmatch(r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*', key), f'Invalid team ID: {key}'
        assert team['label'].strip() and team['group'] in TEAM_GROUPS and is_https(team['url']), f'Invalid team: {key}'
    ids, names, urls, scholars = set(), set(), set(), set()
    for person in people:
        key, name, url = person['id'], person['title'].strip(), person['url']
        assert re.fullmatch(r'PPL\d{3,4}', key) and key not in ids, f'Invalid or duplicate ID: {key}'
        assert name and name.casefold() not in names, f'Missing or duplicate name: {key}'
        assert person['area'] in areas and person['homepage_kind'] in HOMEPAGE_LABELS, f'Invalid section or homepage type: {key}'
        related = person.get('related_areas', [])
        assert isinstance(related, list) and all(
            isinstance(area, str) and area in areas and area != person['area'] for area in related
        ) and len(related) == len(set(related)), f'Invalid related research areas: {key}'
        assert is_https(url) and url not in urls, f'Invalid or duplicate homepage: {key}'
        assert person['summary'].strip() and person['keywords'] and all(word.strip() for word in person['keywords']), f'Missing profile text: {key}'
        assert person['evidence_label'].strip() and is_https(person['evidence_url']), f'Missing work or biography link: {key}'
        scholar = person.get('scholar_url')
        if scholar:
            assert re.fullmatch(r'https://scholar\.google\.com/citations\?user=[A-Za-z0-9_-]+', scholar), f'Invalid Scholar profile: {key}'
            assert scholar not in scholars, f'Duplicate Scholar profile: {key}'
            scholars.add(scholar)
        if 'leadership' in person:
            role = person['leadership']
            assert role['credit'].strip() and is_https(role['url']), f'Missing leadership source: {key}'
        if 'born_1990s' in person:
            birth = person['born_1990s']
            assert type(birth['year']) is int and 1990 <= birth['year'] <= 1999, f'Invalid birth year: {key}'
            assert is_https(birth['url']), f'Missing birth year source: {key}'
        assert isinstance(person.get('new_generation', False), bool), f'Invalid spotlight flag: {key}'
        for team, affiliation in person.get('affiliations', {}).items():
            assert team in teams and affiliation['credit'].strip(), f'Invalid team credit: {key}, {team}'
            if 'url' in affiliation:
                assert is_https(affiliation['url']), f'Invalid team credit link: {key}, {team}'
        ids.add(key)
        names.add(name.casefold())
        urls.add(url)
    assert {person['area'] for person in people} == set(areas), 'Empty area in people directory'
    assert {team for person in people for team in person.get('affiliations', {})} == set(teams), 'Empty team in people directory'
    return data


def person_focuses(person):
    return [
        focus for focus, field in (
            ('new-generation', 'new_generation'), ('nineties', 'born_1990s'), ('leaders', 'leadership'),
        ) if person.get(field)
    ]


def people_url(area='', *, team='', focus=''):
    filters = {'view': 'people'}
    if area:
        filters['people_area'] = area
    if team:
        filters['people_team'] = team
    if focus:
        filters['people_focus'] = focus
    return f'{SITE_URL}?{urlencode(filters)}#library'


def person_links(person):
    homepage = HOMEPAGE_LABELS[person['homepage_kind']]
    links = [f'[{homepage}]({person["url"]})']
    if person.get('scholar_url'):
        links.append(f'[Google Scholar]({person["scholar_url"]})')
    links.append(f'[{person["evidence_label"]}]({person["evidence_url"]})')
    return ' · '.join(links)


def build_team_index(teams, people):
    lines = [
        '# 按公司或实验室查人物', '',
        f'[打开网页版]({people_url()}) · [按研究方向](people.md) · [领军人物与新一代](people-highlights.md)', '',
        ' · '.join(f'[{label}](#teams-{group})' for group, label in TEAM_GROUPS.items()
                   if any(team['group'] == group for team in teams.values())), '',
        '名单按公开的项目署名和任职经历整理。同一人可以出现在多个团队，研究分工和任职时间以各条所附资料为准。', '',
        '个人站与机构资料分别标注。找到并核对公开 Google Scholar 作者页的条目附有直达链接。', '',
    ]
    for group, label in TEAM_GROUPS.items():
        members = [(key, team) for key, team in teams.items() if team['group'] == group]
        if not members:
            continue
        lines.extend([f'<a id="teams-{group}"></a>', '', f'## {label}', '',
                      ' · '.join(f'[{team["label"]}](#team-{key})' for key, team in members), ''])
        for key, team in members:
            rows = [(person, person['affiliations'][key]) for person in people if key in person.get('affiliations', {})]
            lines.extend([f'<a id="team-{key}"></a>', '', f'### {team["label"]}（{len(rows)} 位）', '',
                          f'[在网页筛选]({people_url(team=key)}) · [团队官网或项目]({team["url"]})', ''])
            for person, affiliation in rows:
                name = f'[{person["title"]}](people.md#{person["id"].lower()})'
                source = affiliation.get('url')
                extra = f' · [团队或任职出处]({source})' if source and source not in {person['url'], person['evidence_url']} else ''
                lines.append(f'- **{name}** · {affiliation["credit"]} {person_links(person)}{extra}')
            lines.append('')
    (ROOT / 'docs/people-by-team.md').write_text('\n'.join(lines).rstrip() + '\n')


def build_people_highlights(teams, people):
    lines = [
        '# AI 领军人物与新一代大模型人物', '',
        '[人物目录](people.md) · [按公司或实验室](people-by-team.md)', '',
        ' · '.join(f'[{label}](#{focus})' for focus, label in FOCUS_LABELS.items()), '',
        '新一代人物按公开项目贡献收录。90 后入口按公开资料明确写出的 1990—1999 年出生年份整理。领军人物附已公开的技术职责、研究领导经历或创业出处。', '',
    ]
    for focus, label in FOCUS_LABELS.items():
        selected = [person for person in people if focus in person_focuses(person)]
        lines.extend([f'<a id="{focus}"></a>', '', f'## {label}（{len(selected)} 位）', '',
                      f'[在网页筛选]({people_url(focus=focus)})', ''])
        for person in selected:
            name = f'[{person["title"]}](people.md#{person["id"].lower()})'
            links = person_links(person)
            summary = person['summary']
            if focus == 'leaders':
                role = person['leadership']
                summary = role['credit']
                links += f' · [角色出处]({role["url"]})'
            if focus == 'nineties':
                birth = person['born_1990s']
                links += f' · [{birth["year"]} 年出生]({birth["url"]})'
            team_links = ' / '.join(f'[{teams[key]["label"]}](people-by-team.md#team-{key})'
                                    for key in person.get('affiliations', {}))
            lines.append(f'- **{name}**。{summary} {links}' + (f' · {team_links}' if team_links else ''))
        lines.append('')
    (ROOT / 'docs/people-highlights.md').write_text('\n'.join(lines).rstrip() + '\n')


def build_people_index():
    data = load_people()
    areas, people = data['areas'], data['people']
    llm_count = sum(areas[person['area']]['section'] == 'llm' for person in people)
    lines = [
        '# 人物目录', '',
        f'[打开网页版]({people_url()}) · [只看大模型人物]({people_url("llm")}) · [按公司或实验室](people-by-team.md) · [领军人物与新一代](people-highlights.md) · [回到仓库首页](../README.md)', '',
        f'共收录 {len(people)} 位，其中大模型专题 {llm_count} 位。简介从有代表性的研究、系统或项目切入。个人维护的网站、机构档案和学术作者页各有标注。', '',
        '[大模型人物](#llm) · [计算机、人工智能与机器学习](#foundations)', '',
    ]
    for section, heading in SECTION_LABELS.items():
        section_areas = [(key, area['label']) for key, area in areas.items() if area['section'] == section]
        lines.extend([f'<a id="{section}"></a>', '', f'## {heading}', '',
                      ' · '.join(f'[{label}](#{key})' for key, label in section_areas), ''])
        for key, label in section_areas:
            lines.extend([f'<a id="{key}"></a>', '', f'### {label}', ''])
            lines.extend([f'[在网页筛选此方向]({people_url(key)})', ''])
            for person in people:
                if person['area'] != key:
                    continue
                lines.append(
                    f'- <a id="{person["id"].lower()}"></a>**{person["title"]}**。{person["summary"]} {person_links(person)}'
                )
            related = [person for person in people if key in person.get('related_areas', [])]
            if related:
                lines.extend(['', '**跨领域人物**', ''])
                for person in related:
                    lines.append(f'- [{person["title"]}](#{person["id"].lower()})')
            lines.append('')
    (ROOT / 'docs/people.md').write_text('\n'.join(lines).rstrip() + '\n')
    build_team_index(data.get('teams', {}), people)
    build_people_highlights(data.get('teams', {}), people)
