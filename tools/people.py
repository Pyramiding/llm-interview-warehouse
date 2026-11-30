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
        assert is_https(url) and url not in urls, f'Invalid or duplicate homepage: {key}'
        assert person['summary'].strip() and person['keywords'] and all(word.strip() for word in person['keywords']), f'Missing profile text: {key}'
        assert person['evidence_label'].strip() and is_https(person['evidence_url']), f'Missing work or biography link: {key}'
        scholar = person.get('scholar_url')
        if scholar:
            assert re.fullmatch(r'https://scholar\.google\.com/citations\?user=[A-Za-z0-9_-]+', scholar), f'Invalid Scholar profile: {key}'
            assert scholar not in scholars, f'Duplicate Scholar profile: {key}'
            scholars.add(scholar)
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


def people_url(area='', *, team=''):
    filters = {'view': 'people'}
    if area:
        filters['people_area'] = area
    if team:
        filters['people_team'] = team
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
        f'[打开网页版]({people_url()}) · [按研究方向](people.md)', '',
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


def build_people_index():
    data = load_people()
    areas, people = data['areas'], data['people']
    llm_count = sum(areas[person['area']]['section'] == 'llm' for person in people)
    lines = [
        '# 人物目录', '',
        f'[打开网页版]({people_url()}) · [只看大模型人物]({people_url("llm")}) · [按公司或实验室](people-by-team.md) · [回到仓库首页](../README.md)', '',
        f'共收录 {len(people)} 位，其中大模型专题 {llm_count} 位。简介从有代表性的研究、系统或项目切入。个人维护的网站、机构档案和学术作者页各有标注。', '',
        '[大模型人物](#llm) · [计算机、人工智能与机器学习](#foundations)', '',
    ]
    for section, heading in SECTION_LABELS.items():
        section_areas = [(key, area['label']) for key, area in areas.items() if area['section'] == section]
        lines.extend([f'<a id="{section}"></a>', '', f'## {heading}', '',
                      ' · '.join(f'[{label}](#{key})' for key, label in section_areas), ''])
        for key, label in section_areas:
            lines.extend([f'<a id="{key}"></a>', '', f'### {label}', ''])
            for person in people:
                if person['area'] != key:
                    continue
                lines.append(
                    f'- <a id="{person["id"].lower()}"></a>**{person["title"]}**。{person["summary"]} {person_links(person)}'
                )
            lines.append('')
    (ROOT / 'docs/people.md').write_text('\n'.join(lines).rstrip() + '\n')
    build_team_index(data.get('teams', {}), people)
