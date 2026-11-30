"""Validate researcher profiles and render the GitHub directory."""
from __future__ import annotations

import json
import re
from collections import Counter
from urllib.parse import urlencode

from recruiting import ROOT, SITE_URL, is_https

SECTION_LABELS = {
    'llm': '大模型人物',
    'foundations': '计算机、人工智能与机器学习',
}
ACADEMIC_TEAM_GROUP = 'academic-domestic'
TEAM_GROUPS = {
    'domestic': '国内 AI 公司与实验室',
    ACADEMIC_TEAM_GROUP: '国内高校与科研院所',
    'international': '海外 AI 公司与实验室',
}
HIGHLIGHT_LABELS = {
    'new-generation': '新一代大模型人物',
    'nineties': '90 后（出生年份已核实）',
    'leaders': 'AI 领军人物',
}
INDUSTRY_FOCUS = 'domestic-industry'
ACADEMIC_FOCUS = 'domestic-academia'
PUBLICATIONS_FOCUS = 'domestic-publications'
FOCUS_LABELS = {
    **HIGHLIGHT_LABELS,
    PUBLICATIONS_FOCUS: '国内企业 · 论文作者',
    INDUSTRY_FOCUS: '国内公司 · 传统 AI',
    ACADEMIC_FOCUS: TEAM_GROUPS[ACADEMIC_TEAM_GROUP],
}
INDUSTRY_AREAS = (
    'information-retrieval', 'computational-advertising', 'recommender-systems',
    'natural-language-processing', 'computer-vision', 'speech-and-audio', 'graph-learning-and-mining',
)
HOMEPAGE_LABELS = {
    'personal': '个人主页',
    'institution': '机构人物页',
    'archive': '历史档案',
    'developer': '个人开发主页',
    'professional': '职业主页',
    'bibliography': '学术作者页',
}


def load_publication_people(areas, teams):
    profiles = []
    for source in sorted((ROOT / 'data/people-publications').glob('*.json')):
        data = json.loads(source.read_text())
        team, organization, works = data['team'], data['organization'], data['works']
        assert team == source.stem and organization['group'] == 'domestic', f'Invalid publication team: {source.name}'
        assert team not in teams or teams[team] == organization, f'Conflicting company metadata: {source.name}'
        teams[team] = organization
        assert {row['work'] for row in data['people']} == set(works), f'Unmatched publications: {source.name}'
        for work_id, work in works.items():
            assert re.fullmatch(r'W\d+', work_id), f'Invalid OpenAlex work ID: {work_id}'
            assert work['area'] in areas and work['title'].strip() and is_https(work['url']), f'Invalid publication: {work_id}'
            assert type(work['year']) is int and 1900 <= work['year'] <= 2100, f'Invalid publication year: {work_id}'
        for row in data['people']:
            work_id, author = row['work'], row['author']
            assert re.fullmatch(r'A\d+', author), f'Invalid OpenAlex author ID: {author}'
            work = works[work_id]
            area, title, year = work['area'], work['title'], work['year']
            affiliation = {
                'credit': f'{year} 年论文署名机构为 {organization["label"]}。',
                'url': f'https://openalex.org/{work_id}',
            }
            if area in INDUSTRY_AREAS:
                affiliation['industry_areas'] = [area]
            profiles.append({
                'id': row['id'], 'title': row['name'], 'area': area, 'homepage_kind': 'bibliography',
                'url': f'https://openalex.org/{author}', 'keywords': [areas[area]['label']],
                'summary': f'{year} 年署名《{title}》。', 'evidence_label': title, 'evidence_url': work['url'],
                'affiliations': {team: affiliation}, 'publication_profile': True,
            })
    return sorted(profiles, key=lambda person: int(person['id'][3:]))


def load_people():
    data = json.loads((ROOT / 'data/people.json').read_text())
    areas, teams, people = data['areas'], data.get('teams', {}), data['people']
    people.extend(load_publication_people(areas, teams))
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
            if 'industry_areas' in affiliation:
                fields = affiliation['industry_areas']
                allowed = set(INDUSTRY_AREAS) & {person['area'], *related}
                assert teams[team]['group'] == 'domestic' and is_https(affiliation['url']), f'Missing domestic company source: {key}, {team}'
                assert isinstance(fields, list) and fields and set(fields) <= allowed and len(fields) == len(set(fields)), (
                    f'Invalid industry areas: {key}, {team}'
                )
        ids.add(key)
        names.add(name.casefold())
        urls.add(url)
    assert {person['area'] for person in people} == set(areas), 'Empty area in people directory'
    assert {team for person in people for team in person.get('affiliations', {})} == set(teams), 'Empty team in people directory'
    return data


def domestic_academic_teams(person, teams):
    return [key for key in person.get('affiliations', {}) if teams[key]['group'] == ACADEMIC_TEAM_GROUP]


def person_focuses(person, teams):
    focuses = [
        focus for focus, field in (
            ('new-generation', 'new_generation'), ('nineties', 'born_1990s'), ('leaders', 'leadership'),
        ) if person.get(field)
    ]
    if any(affiliation.get('industry_areas') for affiliation in person.get('affiliations', {}).values()):
        focuses.append(INDUSTRY_FOCUS)
    if person.get('publication_profile'):
        focuses.append(PUBLICATIONS_FOCUS)
    if domestic_academic_teams(person, teams):
        focuses.append(ACADEMIC_FOCUS)
    return focuses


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


def build_publication_index(areas, teams, people):
    grouped = {}
    for person in people:
        if person.get('publication_profile'):
            team = next(iter(person['affiliations']))
            grouped.setdefault(team, []).append(person)
    lines = [
        '# 国内企业论文作者名录', '',
        f'[网页版按公司和方向筛选]({people_url(focus=PUBLICATIONS_FOCUS)}) · [人物总目录](people.md) · [公司和实验室索引](people-by-team.md)', '',
        f'收录 {sum(map(len, grouped.values()))} 位公开论文作者，覆盖 {len(grouped)} 家国内企业。', '',
        '依据 [OpenAlex](https://openalex.org/) 的逐作者机构记录和论文来源整理。每条保留一篇代表作及其出版年份，机构对应论文发表时的署名。同名、单位拼接和联合机构的可疑匹配经筛除。方向依据所附论文归类，可能只覆盖个人研究的一部分。', '',
        '每位均有学术作者页和论文原文入口。个人站及已核对的 Google Scholar 链接见总目录中的人物条目。', '',
        ' · '.join(f'[{teams[team]["label"]}（{len(rows)}）](#publications-{team})' for team, rows in grouped.items()), '',
    ]
    for team, rows in grouped.items():
        lines.extend([f'<a id="publications-{team}"></a>', '', f'## {teams[team]["label"]}（{len(rows)} 位）', '',
                      f'[在网页筛选]({people_url(team=team, focus=PUBLICATIONS_FOCUS)})', ''])
        for person in rows:
            title = person['title']
            topic = areas[person['area']]['label']
            affiliation_url = person['affiliations'][team]['url']
            lines.append(f'- **{title}** · {topic} · {person_links(person)} · [署名记录]({affiliation_url})')
        lines.append('')
    (ROOT / 'docs/people-publications.md').write_text('\n'.join(lines).rstrip() + '\n')


def build_team_index(teams, people):
    lines = [
        '# 按公司或实验室查人物', '',
        f'[打开网页版]({people_url()}) · [按研究方向](people.md) · [国内公司传统 AI](people-domestic-industry.md) · [国内企业论文作者](people-publications.md) · [领军人物与新一代](people-highlights.md)', '',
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
        if group == ACADEMIC_TEAM_GROUP:
            lines.extend([f'[在网页版筛选国内高校与科研院所]({people_url(focus=ACADEMIC_FOCUS)})', ''])
        for key, team in members:
            rows = [(person, person['affiliations'][key]) for person in people if key in person.get('affiliations', {})]
            lines.extend([f'<a id="team-{key}"></a>', '', f'### {team["label"]}（{len(rows)} 位）', '',
                          f'[在网页筛选]({people_url(team=key)}) · [团队官网或项目]({team["url"]})', ''])
            publication_count = sum(bool(person.get('publication_profile')) for person, _ in rows)
            if publication_count:
                lines.extend([f'[查本公司 {publication_count} 位论文作者](people-publications.md#publications-{key})', ''])
            for person, affiliation in rows:
                if person.get('publication_profile'):
                    continue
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
        ' · '.join(f'[{label}](#{focus})' for focus, label in HIGHLIGHT_LABELS.items()), '',
        '新一代人物按公开项目贡献收录。90 后入口按公开资料明确写出的 1990—1999 年出生年份整理。领军人物附已公开的技术职责、研究领导经历或创业出处。', '',
    ]
    for focus, label in HIGHLIGHT_LABELS.items():
        selected = [person for person in people if focus in person_focuses(person, teams)]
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


def build_industry_index(areas, teams, people):
    by_team = {}
    for person in people:
        for key, affiliation in person.get('affiliations', {}).items():
            if affiliation.get('industry_areas'):
                by_team.setdefault(key, []).append((person, affiliation))
    members = {person['id'] for rows in by_team.values() for person, _ in rows}
    lines = [
        '# 国内公司传统 AI 人物', '',
        f'[打开网页版]({people_url(focus=INDUSTRY_FOCUS)}) · [人物总目录](people.md) · [全部公司和实验室](people-by-team.md)', '',
        f'收录 {len(members)} 位研究者，涵盖 {len(by_team)} 个公司或团队。按论文署名或公开项目记录列出各人在对应团队的方向，含历史贡献。', '',
        ' · '.join(f'[{areas[key]["label"]}]({people_url(key, focus=INDUSTRY_FOCUS)})' for key in INDUSTRY_AREAS), '',
        ' · '.join(f'[{team["label"]}](#industry-{key})' for key, team in teams.items() if key in by_team), '',
    ]
    for key, team in teams.items():
        if key not in by_team:
            continue
        lines.extend([f'<a id="industry-{key}"></a>', '', f'## {team["label"]}', '',
                      f'[在网页筛选]({people_url(team=key, focus=INDUSTRY_FOCUS)})', ''])
        publication_count = sum(bool(person.get('publication_profile')) for person, _ in by_team[key])
        if publication_count:
            lines.extend([f'[在网页查本公司 {publication_count} 位传统方向论文作者]({people_url(team=key, focus=INDUSTRY_FOCUS)})', ''])
        for person, affiliation in by_team[key]:
            if person.get('publication_profile'):
                continue
            name = f'[{person["title"]}](people.md#{person["id"].lower()})'
            labels = '、'.join(areas[area]['label'] for area in affiliation['industry_areas'])
            source = affiliation['url']
            proof = f' · [公司或项目出处]({source})' if source not in {person['url'], person['evidence_url']} else ''
            lines.append(f'- **{name}**（{labels}）。{affiliation["credit"]} {person_links(person)}{proof}')
        lines.append('')
    (ROOT / 'docs/people-domestic-industry.md').write_text('\n'.join(lines).rstrip() + '\n')


def build_people_index():
    data = load_people()
    areas, people = data['areas'], data['people']
    llm_count = sum(areas[person['area']]['section'] == 'llm' for person in people)
    publication_counts = Counter(person['area'] for person in people if person.get('publication_profile'))
    lines = [
        '# 人物目录', '',
        f'[打开网页版]({people_url()}) · [只看大模型人物]({people_url("llm")}) · [按公司或实验室](people-by-team.md) · [国内公司传统 AI](people-domestic-industry.md) · [领军人物与新一代](people-highlights.md) · [回到仓库首页](../README.md)', '',
        f'[国内高校与科研院所](people-by-team.md#teams-{ACADEMIC_TEAM_GROUP}) · [在网页版按院校和方向筛选]({people_url(focus=ACADEMIC_FOCUS)})', '',
        f'共收录 {len(people)} 位，其中大模型专题 {llm_count} 位。简介从有代表性的研究、系统或项目切入。个人维护的网站、机构档案和学术作者页各有标注。', '',
        f'[国内企业论文作者名录](people-publications.md) · [网页版筛选 {sum(publication_counts.values())} 位论文作者]({people_url(focus=PUBLICATIONS_FOCUS)})', '',
        '[大模型人物](#llm) · [计算机、人工智能与机器学习](#foundations)', '',
    ]
    for section, heading in SECTION_LABELS.items():
        section_areas = [(key, area['label']) for key, area in areas.items() if area['section'] == section]
        lines.extend([f'<a id="{section}"></a>', '', f'## {heading}', '',
                      ' · '.join(f'[{label}](#{key})' for key, label in section_areas), ''])
        for key, label in section_areas:
            lines.extend([f'<a id="{key}"></a>', '', f'### {label}', ''])
            lines.extend([f'[在网页筛选此方向]({people_url(key)})', ''])
            if publication_counts[key]:
                lines.extend([f'[查本方向 {publication_counts[key]} 位国内企业论文作者]({people_url(key, focus=PUBLICATIONS_FOCUS)})', ''])
            for person in people:
                if person['area'] != key or person.get('publication_profile'):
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
    build_publication_index(areas, data['teams'], people)
    build_team_index(data.get('teams', {}), people)
    build_people_highlights(data.get('teams', {}), people)
    build_industry_index(areas, data.get('teams', {}), people)
