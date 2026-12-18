"""Build the GitHub Pages browser from the existing repository sources."""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

from build_indexes import (ROOT, TOPICS, access_label, normalized_companies,
                           platform, read_json, source_label, source_note)
from career import career_catalog
from discussions import VERIFICATION_LABELS as DISCUSSION_ACCESS_LABELS, load_discussions
from trending import load_trending, trending_replacements
from layoffs import (COMMUNITY_ACCESS_LABELS, REDNOTE_SEARCH_URL,
                     STATUS_LABELS as LAYOFF_STATUS_LABELS, load_layoffs)
from people import (FOCUS_LABELS, HOMEPAGE_LABELS, SECTION_LABELS as PEOPLE_SECTION_LABELS,
                    TEAM_GROUPS, domestic_academic_teams, load_people, person_focuses)
from preparation import route_catalog
from recruiting import STATUS_LABELS, VERIFICATION_LABELS, load_recruiting
from technology import technology_catalog

SITE_URL = 'https://pyramiding.github.io/llm-interview-warehouse/'
REPO_URL = 'https://github.com/Pyramiding/llm-interview-warehouse'
STATIC_FILES = ('index.html', 'styles.css', 'app.js', 'core.mjs', 'effects.mjs',
                'analytics.mjs', 'analytics-config.json', 'favicon.svg',
                'technology.html', 'technology.css', 'technology.js', 'trending.html', 'trending.css', 'trending.js',
                'preparation.html', 'preparation.js', 'career.html', 'career.css', 'career.js', 'hub.mjs')
HUB_PAGES = ('technology.html', 'preparation.html', 'career.html', 'trending.html')
VERSIONED_SCRIPTS = ('app.js', 'technology.js', 'preparation.js', 'career.js', 'trending.js')


def encoded(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':'))


def script_json(value):
    # JSON is inert, but literal HTML delimiters can still end its script element.
    return encoded(value).replace('&', r'\u0026').replace('<', r'\u003c').replace('>', r'\u003e')


def collections_for(record, question=False):
    groups = set()
    topics = set(record['topic_ids'])
    domains = set(record.get('domains', []))
    if ('LLM Infra' in record.get('specialty_groups', []) or
            (question and topics.intersection({'08', '09', '10'}))):
        groups.add('infra')
    if '06' in topics:
        groups.add('rag')
    if '07' in topics:
        groups.add('agent')
    if domains.intersection({'搜索', '广告', '推荐'}) or (question and topics.intersection({'16', '17', '18'})):
        groups.add('search')
    if domains.intersection({'语音', '客服'}) or (question and topics.intersection({'22', '23'})):
        groups.add('speech')
    return sorted(groups)


def source_records(rows, kind, specialties):
    records = []
    fields = ('id', 'title', 'url', 'year', 'published', 'event_date', 'published_at',
              'updated_at', 'author', 'accessed', 'companies', 'role', 'summary',
              'reading_tip', 'source_type', 'verification', 'domains', 'evidence_url',
              'alternate_urls', 'related_interview_id', 'question_prompts')
    for order, row in enumerate(rows):
        record = {key: row[key] for key in fields if key in row}
        if 'year' not in record:
            published_year = re.match(r'^(\d{4})(?:-|$)', record.get('published') or '')
            record['year'] = int(published_year[1]) if published_year else None
        matches = [item for item in specialties if row['id'] in item['interview_ids' if kind == 'interviews' else 'resource_ids']]
        record.update(kind=kind, order=order, note=source_note(row),
                      company_keys=normalized_companies(row), platform=platform(row),
                      access_label=access_label(row), source_label=source_label(row),
                      topic_ids=row.get('topics', []),
                      topic_names=[name for code, name, _, _ in TOPICS if code in row.get('topics', [])],
                      specialty_ids=[item['id'] for item in matches],
                      specialty_names=[item['name'] for item in matches],
                      specialty_groups=sorted({item['group'] for item in matches}))
        record['collections'] = collections_for(record)
        records.append(record)
    return records


def question_records(index):
    records = []
    chapters = {code: name for code, name, _, _ in TOPICS}
    contents = {}
    for order, row in enumerate(index):
        path = row['path']
        if path not in contents:
            text = (ROOT / path).read_text()
            matches = list(re.finditer(r'^###\s+([A-Z]+\d{2})[.．、]\s*(.+)$', text, re.M))
            blocks = {}
            for i, match in enumerate(matches):
                block = text[match.end():matches[i + 1].start() if i + 1 < len(matches) else len(text)]
                block = re.split(r'\n## ', block, maxsplit=1)[0]
                blocks[match[1]] = re.sub(r'^<a id="[^"]+"></a>\s*', '', block, flags=re.M).strip()
            contents[path] = blocks
        body = contents[path][row['id']]
        if row['kind'] == 'topic':
            topic = Path(path).name[:2]
            chapter = chapters[topic]
        else:
            topic = 'practice-code' if 'coding-' in path else 'practice-projects'
            chapter = '手写与估算' if topic == 'practice-code' else '项目深挖与系统设计'
        answer = next((line for line in body.splitlines() if '作答要点' in line), body.splitlines()[0])
        excerpt = re.sub(r'^\s*[-*]?\s*\*\*[^*]+\*\*\s*', '', answer)
        excerpt = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', excerpt).replace('`', '').replace('**', '')
        difficulty = re.search(r'难度[^*]*\*\*\s*([^\n]+)', body)
        record = dict(row, kind='questions', order=order, body=body, chapter=chapter,
                      topic_ids=[topic], topic_names=[chapter],
                      difficulty=difficulty[1].split('；')[0].strip(' :：') if difficulty else '练习',
                      summary=excerpt[:200] + ('…' if len(excerpt) > 200 else ''),
                      url=f'{REPO_URL}/blob/main/{path}#{row["anchor"]}')
        record['collections'] = collections_for(record, question=True)
        records.append(record)
    return records


def job_records(recruiting):
    topic_names = {code: name for code, name, _, _ in TOPICS}
    records = []
    for order, job in enumerate(recruiting['jobs']):
        records.append(dict(
            job, kind='jobs', order=order,
            company_keys=[job['company_key']], companies=[job['company']],
            topic_ids=job['topics'], topic_names=[topic_names[code] for code in job['topics']],
            direction_label=recruiting['directions'][job['direction']],
            status_label=STATUS_LABELS[job['job_status']],
            access_label=VERIFICATION_LABELS[job['verification']],
            summary=job['responsibilities'][0],
        ))
    return records


def hub_header(template, active):
    for page in HUB_PAGES:
        key = Path(page).stem.upper()
        template = template.replace(f'__CURRENT_{key}__', ' aria-current="page"' if page == active else '')
    return template


def build(output=ROOT / '_site'):
    stats = read_json(ROOT / 'data/stats.json')
    specialties = read_json(ROOT / 'data/specialties.json')
    interviews = source_records(read_json(ROOT / 'data/interviews.json'), 'interviews', specialties)
    resources = source_records(read_json(ROOT / 'data/resources.json'), 'resources', specialties)
    questions = question_records(read_json(ROOT / 'data/questions.json'))
    recruiting = load_recruiting({code for code, *_ in TOPICS})
    jobs = job_records(recruiting)
    discussion_data = load_discussions()
    discussion_categories = discussion_data['categories']
    discussions = [dict(row, kind='discussions', order=order, category_label=discussion_categories[row['category']],
                        access_label=DISCUSSION_ACCESS_LABELS[row['verification']])
                   for order, row in enumerate(discussion_data['discussions'])]
    layoff_data = load_layoffs(recruiting['jobs'])
    layoffs = []
    for order, row in enumerate(layoff_data['layoffs']):
        platforms = dict.fromkeys([row['platform'], *(source['platform'] for source in row.get('community_sources', []))])
        layoffs.append(dict(row, kind='layoffs', order=order, companies=[row['company_key']], company_keys=[row['company_key']],
                            status_label=LAYOFF_STATUS_LABELS[row['status']], platforms=list(platforms)))
    people_data = load_people()
    people_areas = people_data['areas']
    people_teams = people_data.get('teams', {})
    interview_companies = {key for record in interviews for key in record['company_keys']}
    technology = technology_catalog(recruiting, people_teams, interview_companies)
    people = [
        dict(person, kind='people', order=order, area_label=people_areas[person['area']]['label'],
             people_section=people_areas[person['area']]['section'], homepage_label=HOMEPAGE_LABELS[person['homepage_kind']],
             related_area_labels=[people_areas[key]['label'] for key in person.get('related_areas', [])],
             team_names=[people_teams[key]['label'] for key in person.get('affiliations', {})],
             domestic_academic_teams=domestic_academic_teams(person, people_teams),
             focuses=person_focuses(person, people_teams))
        for order, person in enumerate(people_data['people'])
    ]
    counts = Counter(topic for item in questions for topic in item['topic_ids'])
    topics = [dict(id=code, name=name, description=description, path='docs/topics/' + filename, count=counts[code])
              for code, name, filename, description in TOPICS]
    topics += [dict(id='practice-code', name='手写与估算', count=counts['practice-code'], path='docs/preparation/coding-and-estimation.md'),
               dict(id='practice-projects', name='项目深挖与系统设计', count=counts['practice-projects'], path='docs/preparation/projects-and-system-design.md')]
    preparation = route_catalog(technology, interviews, topics)
    career = career_catalog(recruiting)
    catalog = dict(repo_url=REPO_URL, site_url=SITE_URL, stats=stats, topics=topics,
                   specialties=specialties, interviews=interviews, resources=resources, jobs=jobs,
                   discussion_categories=discussion_categories, discussions=discussions,
                   layoffs=layoffs, layoff_status_labels=LAYOFF_STATUS_LABELS, layoff_access_labels=COMMUNITY_ACCESS_LABELS,
                   people=people, people_areas=people_areas, people_section_labels=PEOPLE_SECTION_LABELS,
                   people_teams=people_teams, people_team_groups=TEAM_GROUPS, people_focus_labels=FOCUS_LABELS,
                   job_channels=recruiting['channels'], job_directions=recruiting['directions'],
                   job_status_labels=STATUS_LABELS, jobs_checked=max(job['accessed'] for job in jobs))
    assert len(interviews) == stats['interview_records']
    assert len(resources) == stats['reading_resources']
    assert len(questions) == stats['total_questions']
    all_records = interviews + resources + questions + jobs + discussions + layoffs + people
    assert len({item['id'] for item in all_records}) == len(all_records)
    assert all(item['body'] for item in questions)
    assets = {name: (ROOT / 'site' / name).read_bytes() for name in STATIC_FILES}
    header_template = (ROOT / 'site/hub-header.html').read_text()
    digest = hashlib.sha256((encoded(catalog) + encoded(questions) + encoded(technology) + encoded(preparation) + encoded(career)).encode())
    digest.update(header_template.encode())
    trending = load_trending()
    digest.update(encoded(trending).encode())
    for name, content in sorted(assets.items()):
        digest.update(name.encode() + content)
    version = digest.hexdigest()[:12]
    catalog['version'] = version
    replacements = {'SITE_VERSION': version, 'SITE_URL': SITE_URL, 'REPO_URL': REPO_URL,
                    'AS_OF': stats['as_of'], 'INTERVIEW_COUNT': str(len(interviews)),
                    'QUESTION_COUNT': str(len(questions)), 'SPECIALTY_COUNT': str(len(specialties)),
                    'RESOURCE_COUNT': str(len(resources)), 'JOB_COUNT': str(len(jobs)),
                    'DISCUSSION_COUNT': str(len(discussions)), 'LAYOFF_COUNT': str(len(layoffs)),
                    'PEOPLE_COUNT': str(len(people)),
                    'LAYOFF_CHECKED': layoff_data['checked'], 'LAYOFF_REDNOTE_SEARCH': REDNOTE_SEARCH_URL,
                    'CATALOG_DATA': script_json(catalog), 'QUESTION_DATA': script_json(questions),
                    'TECHNOLOGY_DATA': script_json(technology), 'PREPARATION_DATA': script_json(preparation),
                    'CAREER_DATA': script_json(career)}
    replacements.update(trending_replacements(trending))
    output = Path(output)
    (output / 'data').mkdir(parents=True, exist_ok=True)
    for name, content in assets.items():
        if name in ('index.html', *HUB_PAGES, *VERSIONED_SCRIPTS):
            text = content.decode()
            if name in HUB_PAGES:
                text = text.replace('__HUB_HEADER__', hub_header(header_template, name))
            for key, value in replacements.items():
                text = text.replace('__' + key + '__', value)
            assert not re.search(r'__[A-Z_]+__', text), 'Unresolved HTML placeholder'
            content = text.encode()
        (output / name).write_bytes(content)
    (output / 'data/catalog.json').write_text(encoded(catalog) + '\n')
    (output / 'data/questions.json').write_text(encoded(questions) + '\n')
    (output / 'data/technology.json').write_text(encoded(technology) + '\n')
    (output / 'data/preparation.json').write_text(encoded(preparation) + '\n')
    (output / 'data/career.json').write_text(encoded(career) + '\n')
    (output / '.nojekyll').write_text('')
    (output / 'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: ' + SITE_URL + 'sitemap.xml\n')
    pages = (SITE_URL, *(SITE_URL + name for name in HUB_PAGES))
    locations = ''.join(f'<url><loc>{xml_escape(url)}</loc></url>\n' for url in pages)
    (output / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + locations + '</urlset>\n')
    print(f'Built {output.name}: {len(interviews)} interviews, {len(questions)} questions, '
          f'{len(resources)} resources, {len(jobs)} jobs, {len(discussions)} discussions, '
          f'{len(layoffs)} layoff records, {len(people)} people; version {version}')
    return catalog, questions


if __name__ == '__main__':
    build()
