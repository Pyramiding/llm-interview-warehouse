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
OVERSEAS_ACADEMIC_GROUP = 'academic-international'
TEAM_GROUPS = {
    'domestic': '国内 AI 公司与实验室',
    ACADEMIC_TEAM_GROUP: '国内高校与科研院所',
    'international': '海外 AI 公司与实验室',
    OVERSEAS_ACADEMIC_GROUP: '海外高校与科研院所',
}
HIGHLIGHT_LABELS = {
    'new-generation': '新一代大模型人物',
    'nineties': '90 后（出生年份已核实）',
    'leaders': 'AI 领军人物',
}
INDUSTRY_FOCUS = 'domestic-industry'
ACADEMIC_FOCUS = 'domestic-academia'
PUBLICATIONS_FOCUS = 'domestic-publications'
OVERSEAS_PUBLICATIONS_FOCUS = 'international-publications'
OVERSEAS_ACADEMIC_FOCUS = 'international-academia'
DOMESTIC_LEADERS_FOCUS = 'domestic-leaders'
DOMESTIC_INTERNET_FOCUS = 'domestic-internet'
PUBLICATION_INDEXES = {
    'domestic': ('people-publications.md', '国内企业论文作者', PUBLICATIONS_FOCUS),
    ACADEMIC_TEAM_GROUP: ('people-academia.md', '国内学术论文作者', ACADEMIC_FOCUS),
    'international': ('people-overseas-industry.md', '海外企业论文作者', OVERSEAS_PUBLICATIONS_FOCUS),
    OVERSEAS_ACADEMIC_GROUP: ('people-overseas-academia.md', '海外学术论文作者', OVERSEAS_ACADEMIC_FOCUS),
}
PUBLICATION_DIRECTORIES = {
    'domestic': 'people-publications',
    ACADEMIC_TEAM_GROUP: 'people-academic-publications',
    'international': 'people-overseas-industry',
    OVERSEAS_ACADEMIC_GROUP: 'people-overseas-academic',
}
FOCUS_LABELS = {
    **HIGHLIGHT_LABELS,
    PUBLICATIONS_FOCUS: '国内企业 · 论文作者',
    INDUSTRY_FOCUS: '国内公司 · 传统 AI',
    ACADEMIC_FOCUS: TEAM_GROUPS[ACADEMIC_TEAM_GROUP],
    OVERSEAS_PUBLICATIONS_FOCUS: '海外企业 · 论文作者',
    OVERSEAS_ACADEMIC_FOCUS: TEAM_GROUPS[OVERSEAS_ACADEMIC_GROUP],
    DOMESTIC_LEADERS_FOCUS: '国内领军人物',
    DOMESTIC_INTERNET_FOCUS: '国内互联网人物',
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
    'public_bio': '公开人物资料',
}
OPENALEX_AUTHOR = r'https://openalex\.org/A\d+'
DBLP_AUTHOR = r'https://dblp\.org/pid/[A-Za-z0-9._/-]+'
DBLP_WORK = r'https://dblp\.org/rec/[A-Za-z0-9._/-]+'


def load_publication_people(areas, teams, directory, group):
    profiles = []
    for source in sorted((ROOT / 'data' / directory).glob('*.json')):
        data = json.loads(source.read_text())
        team, organization, works = data['team'], data['organization'], data['works']
        assert team == source.stem and organization['group'] == group, f'Invalid publication team: {source.name}'
        assert team not in teams or teams[team] == organization, f'Conflicting company metadata: {source.name}'
        teams[team] = organization
        assert {row['work'] for row in data['people']} == set(works), f'Unmatched publications: {source.name}'
        for work_id, work in works.items():
            assert re.fullmatch(r'W\d+', work_id) or re.fullmatch(DBLP_WORK, work_id), f'Invalid publication ID: {work_id}'
            assert work['area'] in areas and work['title'].strip() and is_https(work['url']), f'Invalid publication: {work_id}'
            assert type(work['year']) is int and 1900 <= work['year'] <= 2100, f'Invalid publication year: {work_id}'
        for row in data['people']:
            work_id, author = row['work'], row['author']
            work = works[work_id]
            area, title, year = work['area'], work['title'], work['year']
            if re.fullmatch(r'W\d+', work_id):
                assert re.fullmatch(r'A\d+', author), f'Invalid OpenAlex author ID: {author}'
                author_url = f'https://openalex.org/{author}'
                affiliation = {
                    'credit': f'{year} 年论文署名机构为 {organization["label"]}。',
                    'url': work.get('affiliation_url', f'https://openalex.org/{work_id}'),
                }
            else:
                assert re.fullmatch(DBLP_AUTHOR, author), f'Invalid DBLP author URL: {author}'
                author_url = author
                affiliation = {
                    'credit': f'DBLP 人物档案列出的主要机构为 {organization["label"]}。',
                    'url': author_url,
                }
            if group == 'domestic' and area in INDUSTRY_AREAS:
                affiliation['industry_areas'] = [area]
            profile = {
                'id': row['id'], 'title': row['name'], 'area': area,
                'homepage_kind': row.get('homepage_kind', 'personal') if row.get('homepage') else 'bibliography',
                'url': row.get('homepage', author_url), 'keywords': [areas[area]['label']],
                'summary': f'{year} 年署名《{title}》。', 'evidence_label': title, 'evidence_url': work['url'],
                'affiliations': {team: affiliation}, 'publication_profile': True,
            }
            if row.get('homepage'):
                profile['author_url'] = author_url
            if row.get('scholar'):
                profile['scholar_url'] = f'https://scholar.google.com/citations?user={row["scholar"]}'
            secondary = row.get('additional_affiliations', {})
            assert team not in secondary, f'Cannot replace publication affiliation: {row["id"]}'
            profile['affiliations'].update(secondary)
            for field in ('related_areas', 'aliases', 'internet_profile', 'summary', 'keywords'):
                if field in row:
                    profile[field] = row[field]
            profiles.append(profile)
    return sorted(profiles, key=lambda person: int(person['id'][3:]))


def load_people():
    data = json.loads((ROOT / 'data/people.json').read_text())
    areas, teams, people = data['areas'], data.get('teams', {}), data['people']
    for group, directory in PUBLICATION_DIRECTORIES.items():
        people.extend(load_publication_people(areas, teams, directory, group))
    profiles = json.loads((ROOT / 'data/people-domestic-leaders.json').read_text())
    assert all(re.fullmatch(r'[a-z]+(?:-[a-z]+)*', key) and key not in SECTION_LABELS for key in areas)
    assert {area['section'] for area in areas.values()} == set(SECTION_LABELS)
    assert all(area['label'].strip() for area in areas.values())
    for key, team in teams.items():
        assert re.fullmatch(r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*', key), f'Invalid team ID: {key}'
        assert team['label'].strip() and team['group'] in TEAM_GROUPS and is_https(team['url']), f'Invalid team: {key}'
    ids, names, urls, scholars = set(), set(), set(), set()
    publication_authors = set()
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
        if person.get('publication_profile'):
            author = person.get('author_url', url)
            assert re.fullmatch(rf'(?:{OPENALEX_AUTHOR}|{DBLP_AUTHOR})', author) and author not in publication_authors, (
                f'Invalid or duplicate publication author: {key}'
            )
            publication_authors.add(author)
        if 'leadership' in person:
            role = person['leadership']
            assert role['credit'].strip() and is_https(role['url']), f'Missing leadership source: {key}'
        if 'internet_profile' in person:
            profile = person['internet_profile']
            team = profile['team']
            assert teams[team]['group'] == 'domestic', f'Invalid internet company: {key}'
            assert profile['summary'].strip() and profile['credit'].strip() and is_https(profile['url']), (
                f'Missing research or company evidence: {key}'
            )
            sources = profile['sources']
            assert len(sources) >= 2 and len({source['url'] for source in sources}) == len(sources), (
                f'Missing or duplicate sources: {key}'
            )
            for source in sources:
                assert source['title'].strip() and is_https(source['url']), f'Invalid supporting source: {key}'
            person.setdefault('affiliations', {}).setdefault(team, {
                'credit': profile['credit'], 'url': profile['url'],
            })
        if key in profiles:
            profile = profiles.pop(key)
            groups = {teams[team]['group'] for team in person.get('affiliations', {})}
            assert groups & {'domestic', ACADEMIC_TEAM_GROUP}, f'Missing domestic affiliation: {key}'
            assert profile['research'].strip(), f'Missing research direction: {key}'
            works, career = profile['works'], profile['career']
            assert len(works) >= 2 and len({work['url'] for work in works}) == len(works), f'Missing or repeated work: {key}'
            assert len(career) >= 2, f'Missing career highlights: {key}'
            for work in works:
                assert work['title'].strip() and work['note'].strip() and is_https(work['url']), f'Invalid representative work: {key}'
            for event in career:
                assert event['period'].strip() and event['description'].strip() and is_https(event['url']), f'Invalid career detail: {key}'
            person['leader_profile'] = profile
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
    assert not profiles, f'Unknown person ID in leadership profiles: {list(profiles)}'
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
    groups = {teams[key]['group'] for key in person.get('affiliations', {})}
    primary_group = next((teams[key]['group'] for key in person.get('affiliations', {})), None)
    for group, (_, _, focus) in PUBLICATION_INDEXES.items():
        if group in groups and (group in {ACADEMIC_TEAM_GROUP, OVERSEAS_ACADEMIC_GROUP} or
                                (person.get('publication_profile') and group == primary_group)):
            focuses.append(focus)
    if person.get('leader_profile'):
        focuses.append(DOMESTIC_LEADERS_FOCUS)
    if person.get('internet_profile'):
        focuses.append(DOMESTIC_INTERNET_FOCUS)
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
    if person.get('author_url'):
        links.append(f'[学术作者页]({person["author_url"]})')
    if person.get('scholar_url'):
        links.append(f'[Google Scholar]({person["scholar_url"]})')
    links.append(f'[{person["evidence_label"]}]({person["evidence_url"]})')
    return ' · '.join(links)


def build_domestic_leaders_index(areas, people):
    profiles = [person for person in people if person.get('leader_profile')]
    lines = [
        '# 国内领军人物', '',
        f'[网页版查人物详情]({people_url(focus=DOMESTIC_LEADERS_FOCUS)}) · [人物总目录](people.md) · [领军人物与新一代](people-highlights.md)', '',
        f'收录 {len(profiles)} 位，附研究方向、代表作和有公开出处的履历。', '',
        ' · '.join(f'[{person["title"]}](#{person["id"].lower()})' for person in profiles), '',
    ]
    for person in profiles:
        profile = person['leader_profile']
        key = person['id']
        filters = urlencode({'view': 'people', 'people_focus': DOMESTIC_LEADERS_FOCUS, 'record': key})
        lines.extend([f'<a id="{key.lower()}"></a>', '', f'## {person["title"]}', '',
                      f'{areas[person["area"]]["label"]} · [网页版人物详情]({SITE_URL}?{filters}#library) · {person_links(person)}', '',
                      '### 研究方向', '', profile['research'], '',
                      '### 主要代表作', ''])
        lines.extend(f'- {work["note"]} [{work["title"]}]({work["url"]})' for work in profile['works'])
        lines.extend(['', '### 履历亮点', ''])
        lines.extend(f'- **{event["period"]}** · {event["description"]} [出处]({event["url"]})' for event in profile['career'])
        lines.append('')
    (ROOT / 'docs/people-domestic-leaders.md').write_text('\n'.join(lines).rstrip() + '\n')


def build_domestic_internet_index(teams, people):
    grouped = {}
    for person in people:
        profile = person.get('internet_profile')
        if profile:
            grouped.setdefault(profile['team'], []).append(person)
    lines = [
        '# 国内互联网人物', '',
        f'[网页版按公司和方向查人物]({people_url(focus=DOMESTIC_INTERNET_FOCUS)}) · [人物总目录](people.md) · [公司索引](people-by-team.md)', '',
        '条目附可回查的论文、项目和公开履历。公司关系按出处注明任职、实习或项目署名。', '',
        ' · '.join(f'[{teams[key]["label"]}](#internet-{key})' for key in grouped), '',
    ]
    for key, rows in grouped.items():
        lines.extend([f'<a id="internet-{key}"></a>', '', f'## {teams[key]["label"]}（{len(rows)} 位）', '',
                      f'[在网页筛选]({people_url(team=key, focus=DOMESTIC_INTERNET_FOCUS)})', ''])
        for person in rows:
            profile = person['internet_profile']
            filters = urlencode({'view': 'people', 'people_focus': DOMESTIC_INTERNET_FOCUS, 'record': person['id']})
            lines.extend([f'<a id="{person["id"].lower()}"></a>', '', f'### {person["title"]}', '',
                          f'{profile["summary"]} [网页版档案]({SITE_URL}?{filters}#library)', '',
                          f'{profile["credit"]} [公司经历出处]({profile["url"]})', '',
                          person_links(person), '',
                          ' · '.join(f'[{source["title"]}]({source["url"]})' for source in profile['sources']), ''])
    (ROOT / 'docs/people-domestic-internet.md').write_text('\n'.join(lines).rstrip() + '\n')


def build_publication_index(areas, teams, people, group):
    path, label, focus = PUBLICATION_INDEXES[group]
    academic = group in {ACADEMIC_TEAM_GROUP, OVERSEAS_ACADEMIC_GROUP}
    overseas = group in {'international', OVERSEAS_ACADEMIC_GROUP}
    location = '海外' if overseas else '国内'
    institutions = f'所{location}高校和科研院所' if academic else f'家{location}企业'
    browse = '网页版按机构和方向筛选' if academic else '网页版按公司和方向筛选'
    team_index = '机构索引' if academic else '公司和实验室索引'
    author_links_note = (
        '每位均有学术作者页和代表作入口。个人主页和 Google Scholar 按已核对的链接收录。' if overseas else
        '每位均有学术作者页和论文原文入口。个人主页和 Google Scholar 按已核对的链接收录。' if academic else
        '每位均有学术作者页和论文原文入口。个人站及已核对的 Google Scholar 链接见总目录中的人物条目。'
    )
    grouped = {}
    for person in people:
        if person.get('publication_profile'):
            team = next(iter(person['affiliations']))
            if teams[team]['group'] == group:
                grouped.setdefault(team, []).append(person)
    total = sum(map(len, grouped.values()))
    mixed_sources = overseas or any(
        person['affiliations'][team]['url'].startswith('https://dblp.org/')
        for team, rows in grouped.items() for person in rows
    )
    lines = [
        f'# {label}名录', '',
        f'[{browse}]({people_url(focus=focus)}) · [人物总目录](people.md) · [{team_index}](people-by-team.md)', '',
        f'收录 {total} 位公开论文作者，覆盖 {len(grouped)} {institutions}。', '',
        (
            '机构出处采用 [OpenAlex](https://openalex.org/) 的逐人论文署名，或 [DBLP](https://dblp.org/) 人物档案记载的主要机构。DBLP 条目的机构和代表作各有独立出处，论文方向按所附作品归类。' if mixed_sources else
            '依据 [OpenAlex](https://openalex.org/) 的逐作者机构记录和论文来源整理。每条保留一篇代表作及其出版年份，机构对应论文发表时的署名。同名、单位拼接和联合机构的可疑匹配经筛除。方向依据所附论文归类，可能只覆盖个人研究的一部分。'
        ), '',
        author_links_note, '',
        ' · '.join(f'[{teams[team]["label"]}（{len(rows)}）](#publications-{team})' for team, rows in grouped.items()), '',
    ]
    def team_lines(team, rows):
        return [f'<a id="publications-{team}"></a>', '', f'## {teams[team]["label"]}（{len(rows)} 位）', '',
                f'[在网页筛选]({people_url(team=team, focus=focus)})', '']

    def author_lines(team, rows):
        entries = []
        for person in rows:
            title = person['title']
            topic = areas[person['area']]['label']
            affiliation_url = person['affiliations'][team]['url']
            source = ''
            if affiliation_url not in {person['url'], person.get('author_url')}:
                source = f' · [署名记录]({affiliation_url})'
            entries.append(f'- **{title}** · {topic} · {person_links(person)}{source}')
        return [*entries, '']

    if total > 1600:
        parts = []
        for team, rows in grouped.items():
            if not parts or parts[-1][0] + len(rows) > 500:
                parts.append((0, []))
            size, members = parts[-1]
            parts[-1] = (size + len(rows), [*members, (team, rows)])
        for number, (_, members) in enumerate(parts, 1):
            shard = f'{path.removesuffix(".md")}-part-{number}.md'
            shard_lines = [f'# {label}（{number}/{len(parts)}）', '', f'[返回机构索引]({path})', '',
                           ' · '.join(f'[{teams[team]["label"]}](#publications-{team})' for team, _ in members), '']
            for team, rows in members:
                heading = team_lines(team, rows)
                lines.extend([*heading, f'[在 GitHub 查看作者名单]({shard}#publications-{team})', ''])
                shard_lines.extend([*heading, *author_lines(team, rows)])
            (ROOT / 'docs' / shard).write_text('\n'.join(shard_lines).rstrip() + '\n')
    else:
        for team, rows in grouped.items():
            lines.extend(team_lines(team, rows) + author_lines(team, rows))
    (ROOT / 'docs' / path).write_text('\n'.join(lines).rstrip() + '\n')


def build_team_index(teams, people):
    lines = [
        '# 按公司或实验室查人物', '',
        f'[打开网页版]({people_url()}) · [按研究方向](people.md) · [国内互联网人物](people-domestic-internet.md) · [国内公司传统 AI](people-domestic-industry.md) · [国内企业论文作者](people-publications.md) · [国内学术论文作者](people-academia.md) · [海外企业论文作者](people-overseas-industry.md) · [海外学术论文作者](people-overseas-academia.md) · [领军人物与新一代](people-highlights.md)', '',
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
            lines.extend([f'[在网页版筛选国内高校与科研院所]({people_url(focus=ACADEMIC_FOCUS)}) · [查国内学术论文作者](people-academia.md)', ''])
        if group == OVERSEAS_ACADEMIC_GROUP:
            lines.extend([f'[在网页版筛选海外高校与科研院所]({people_url(focus=OVERSEAS_ACADEMIC_FOCUS)}) · [查海外学术论文作者](people-overseas-academia.md)', ''])
        for key, team in members:
            rows = [(person, person['affiliations'][key]) for person in people if key in person.get('affiliations', {})]
            lines.extend([f'<a id="team-{key}"></a>', '', f'### {team["label"]}（{len(rows)} 位）', '',
                          f'[在网页筛选]({people_url(team=key)}) · [团队官网或项目]({team["url"]})', ''])
            publication_count = sum(
                bool(person.get('publication_profile')) and next(iter(person['affiliations'])) == key
                for person, _ in rows
            )
            if publication_count:
                path, _, _ = PUBLICATION_INDEXES[group]
                lines.extend([f'[查本机构 {publication_count} 位论文作者]({path}#publications-{key})', ''])
            for person, affiliation in rows:
                profile = person.get('internet_profile')
                if profile and (profile['team'] == key or person.get('publication_profile')):
                    link = f'people-domestic-internet.md#{person["id"].lower()}'
                    credit = '公开履历与代表作' if profile['team'] == key else affiliation['credit']
                    lines.append(f'- **[{person["title"]}]({link})** · {credit}')
                    continue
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
        '[人物目录](people.md) · [按公司或实验室](people-by-team.md) · [国内领军人物详档](people-domestic-leaders.md)', '',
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
    publication_counts = Counter(
        (data['teams'][next(iter(person['affiliations']))]['group'], person['area'])
        for person in people if person.get('publication_profile')
    )
    lines = [
        '# 人物目录', '',
        '[热点人物与资料核对](people-in-the-news.md)', '',
        f'[打开网页版]({people_url()}) · [只看大模型人物]({people_url("llm")}) · [按公司或实验室](people-by-team.md) · [国内公司传统 AI](people-domestic-industry.md) · [领军人物与新一代](people-highlights.md) · [回到仓库首页](../README.md)', '',
        f'[国内高校与科研院所](people-by-team.md#teams-{ACADEMIC_TEAM_GROUP}) · [在网页版按院校和方向筛选]({people_url(focus=ACADEMIC_FOCUS)})', '',
        f'[国内领军人物详档](people-domestic-leaders.md) · [网页版查详情]({people_url(focus=DOMESTIC_LEADERS_FOCUS)})', '',
        f'[国内互联网人物](people-domestic-internet.md) · [网页版按公司和研究方向筛选]({people_url(focus=DOMESTIC_INTERNET_FOCUS)})', '',
        f'[字节跳动与 Seed 人物](people-bytedance-seed.md) · [在网页版查 Seed]({people_url(team="seed")})', '',
        f'共收录 {len(people)} 位，其中大模型专题 {llm_count} 位。简介从有代表性的研究、系统或项目切入。个人维护的网站、机构档案和学术作者页各有标注。', '',
        ' · '.join(f'[{label}名录]({path})' for path, label, _ in PUBLICATION_INDEXES.values()), '',
        '[大模型人物](#llm) · [计算机、人工智能与机器学习](#foundations)', '',
    ]
    for section, heading in SECTION_LABELS.items():
        section_areas = [(key, area['label']) for key, area in areas.items() if area['section'] == section]
        lines.extend([f'<a id="{section}"></a>', '', f'## {heading}', '',
                      ' · '.join(f'[{label}](#{key})' for key, label in section_areas), ''])
        for key, label in section_areas:
            lines.extend([f'<a id="{key}"></a>', '', f'### {label}', ''])
            lines.extend([f'[在网页筛选此方向]({people_url(key)})', ''])
            for group, (_, label, focus) in PUBLICATION_INDEXES.items():
                count = publication_counts[group, key]
                if count:
                    lines.extend([f'[查本方向 {count} 位{label}]({people_url(key, focus=focus)})', ''])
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
                    anchor = f'#{person["id"].lower()}'
                    if person.get('publication_profile'):
                        if person.get('internet_profile'):
                            anchor = 'people-domestic-internet.md' + anchor
                        else:
                            filters = urlencode({'view': 'people', 'record': person['id']})
                            anchor = f'{SITE_URL}?{filters}#library'
                    lines.append(f'- [{person["title"]}]({anchor})')
            lines.append('')
    (ROOT / 'docs/people.md').write_text('\n'.join(lines).rstrip() + '\n')
    for group in PUBLICATION_INDEXES:
        build_publication_index(areas, data['teams'], people, group)
    build_team_index(data.get('teams', {}), people)
    build_people_highlights(data.get('teams', {}), people)
    build_domestic_leaders_index(areas, people)
    build_domestic_internet_index(data.get('teams', {}), people)
    build_industry_index(areas, data.get('teams', {}), people)
