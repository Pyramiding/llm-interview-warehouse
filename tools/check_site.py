"""Check published data and reproducibility without external dependencies."""
from __future__ import annotations

import json
import re
import tempfile
from collections import defaultdict
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from build_site import ROOT, STATIC_FILES, build, script_json
from career import career_catalog
from people import FOCUS_LABELS, domestic_academic_teams, load_people, person_focuses


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.assets = []
        self.embedded = {}
        self.json_id = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'script' and attrs.get('src'):
            self.assets.append(attrs['src'])
        if tag == 'script' and attrs.get('type') == 'application/json':
            self.json_id = attrs['id']
            self.embedded[self.json_id] = ''
        if tag == 'link' and attrs.get('rel') in {'stylesheet', 'icon'}:
            self.assets.append(attrs['href'])

    def handle_data(self, data):
        if self.json_id:
            self.embedded[self.json_id] += data

    def handle_endtag(self, tag):
        if tag == 'script':
            self.json_id = None


def check_data_page(output, slug, data, version, ids, files):
    page = (output / f'{slug}.html').read_text()
    parser = PageParser()
    parser.feed(page)
    assert len(parser.ids) == len(set(parser.ids)), f'Duplicate {slug} HTML IDs'
    marker = f'{slug}-data'
    assert {marker, *ids} <= set(parser.ids), slug
    payload = parser.embedded[marker]
    assert '<' not in payload and json.loads(payload) == data, slug
    assert not re.search(r'__[A-Z_]+__', page), f'Unresolved {slug} placeholder'
    asset_paths = set()
    for asset in parser.assets:
        url = urlsplit(asset)
        assert not url.scheme and not url.netloc and url.path.startswith('./'), asset
        path = url.path[2:]
        assert (output / path).is_file(), asset
        assert parse_qs(url.query).get('v') == [version], asset
        asset_paths.add(path)
    assert set(files) <= asset_paths, slug



def check_technology(output, recruiting, version):
    technology = json.loads((output / 'data/technology.json').read_text())
    source = json.loads((ROOT / 'data/technology.json').read_text())
    for section in ('teams', 'cases', 'labs'):
        assert technology[section] == source[section], section
    assert set(technology['modules']) == {'teams', 'cases', 'skills', 'labs', 'repro'}
    assert len(technology['teams']) >= 100

    skills = {skill['id'] for skill in technology['skills']}
    assert len(skills) == len(technology['skills']) >= 100
    assert all((ROOT / skill['practice']).is_file() for skill in technology['skills'])
    assert {skill for job in technology['jobs'] for skill in job['skills']} == skills
    jobs = recruiting['jobs']
    assert len(technology['jobs']) == len(jobs)
    for published, job in zip(technology['jobs'], jobs):
        for field, original in (('id', 'id'), ('title', 'title'), ('company', 'company_key'),
                                ('type', 'job_type'), ('direction', 'direction'), ('status', 'job_status')):
            assert published[field] == job[original], (job['id'], field)
        assert set(published['skills']) <= skills, job['id']
        assert len(published['skills']) == len(set(published['skills'])), job['id']

    run_labels = technology['run_labels']
    assert set(run_labels) == {'passed', 'partial', 'failed', 'unverified'}
    assert len(set(run_labels.values())) == len(run_labels)
    lab_ids = {lab['id'] for lab in source['labs']}
    expected_runs = defaultdict(list)
    for run in json.loads((ROOT / 'data/reproduction.json').read_text()):
        assert run['lab'] in lab_ids, run['lab']
        assert run['status'] in run_labels and run['status'] != 'unverified', run
        assert date.fromisoformat(run['date']).isoformat() == run['date'], run
        for field in ('environment', 'command', 'result', 'scope'):
            assert run[field].strip(), (run['lab'], field)
        expected_runs[run['lab']].append(run)
    assert technology['runs'] == {
        lab: sorted(runs, key=lambda run: run['date'], reverse=True)
        for lab, runs in expected_runs.items()
    }
    check_data_page(output, 'technology', technology, version, ('technology-status', 'technology-results'),
                    ('technology.css', 'technology.js'))
    return technology


def check_preparation(output, catalog, technology, version):
    preparation = json.loads((output / 'data/preparation.json').read_text())
    source = json.loads((ROOT / 'data/preparation-routes.json').read_text())
    assert preparation['directions'] == technology['job_directions']
    assert preparation['routes'].keys() == preparation['directions'].keys()
    assert preparation['companies'] == technology['job_companies']
    assert preparation['jobs'] == technology['jobs']
    assert preparation['skills'] == {row['id']: row['label'] for row in technology['skills']}
    assert preparation['run_labels'] == technology['run_labels']
    assert preparation['run_status'] == {lab: runs[0]['status'] for lab, runs in technology['runs'].items()}
    assert set(preparation['stages']) == {'campus', 'experienced'}

    topics = {row['id']: row for row in catalog['topics']}
    titles = {section: {row['id']: row['title'] for row in technology[section]} for section in ('cases', 'labs')}
    opened_interviews = [interview for interview in catalog['interviews'] if interview['verification'] == 'opened']
    assert len(preparation['routes']) == len(source)
    for route in source:
        published = preparation['routes'][route['direction']]
        for field in ('direction', 'goal', 'campus', 'experienced', 'drill', 'interview_topics'):
            assert published[field] == route[field], (route['direction'], field)
        for section, title_by_id in titles.items():
            assert published[section] == [{'id': rid, 'title': title_by_id[rid]} for rid in route[section]]
        assert published['practice'] == [topics[tid] for tid in route['practice']]
        assert all((ROOT / topic['path']).is_file() for topic in published['practice'])
        ranked_topics = route['interview_topics']
        weights = dict(zip(ranked_topics, range(len(ranked_topics), 0, -1)))
        expected_interviews = []
        for interview in opened_interviews:
            overlap = sum(weights.get(topic, 0) for topic in interview['topic_ids'])
            if overlap:
                expected_interviews.append(dict(id=interview['id'], title=interview['title'],
                                                companies=interview['company_keys'],
                                                date=interview.get('published') or '', overlap=overlap,
                                                primary=ranked_topics[0] in interview['topic_ids']))
        assert published['interviews'] == expected_interviews, route['direction']

    check_data_page(output, 'preparation', preparation, version, ('preparation-status', 'preparation-content'),
                    ('preparation.js',))


def main():
    output = ROOT / '_site'
    catalog = json.loads((output / 'data/catalog.json').read_text())
    questions = json.loads((output / 'data/questions.json').read_text())
    stats = json.loads((ROOT / 'data/stats.json').read_text())
    assert catalog['stats'] == stats
    assert len(catalog['interviews']) == stats['interview_records']
    assert len(catalog['resources']) == stats['reading_resources']
    assert len(questions) == stats['total_questions']
    for name in ('interviews', 'resources'):
        source = json.loads((ROOT / f'data/{name}.json').read_text())
        assert [item['id'] for item in source] == [item['id'] for item in catalog[name]]
        assert [item['url'] for item in source] == [item['url'] for item in catalog[name]]
        for before, after in zip(source, catalog[name]):
            for field in ('verification', 'published', 'event_date', 'published_at', 'updated_at'):
                assert before.get(field) == after.get(field), (before['id'], field)
    index = json.loads((ROOT / 'data/questions.json').read_text())
    assert [item['id'] for item in index] == [item['id'] for item in questions]
    assert all(item['body'] and '<a id=' not in item['body'] for item in questions)
    recruiting = json.loads((ROOT / 'data/jobs.json').read_text())
    jobs = catalog['jobs']
    assert len(jobs) == len(recruiting['jobs'])
    for source, published in zip(recruiting['jobs'], jobs):
        assert all(published[key] == value for key, value in source.items()), source['id']
    assert catalog['job_channels'] == recruiting['channels']
    technology = check_technology(output, recruiting, catalog['version'])
    check_preparation(output, catalog, technology, catalog['version'])
    career = json.loads((output / 'data/career.json').read_text())
    assert career == career_catalog(recruiting)
    check_data_page(output, 'career', career, catalog['version'], ('career-status', 'career-results'),
                    ('career.css', 'career.js'))
    discussion_data = json.loads((ROOT / 'data/discussions.json').read_text())
    assert catalog['discussion_categories'] == discussion_data['categories']
    assert len(catalog['discussions']) == len(discussion_data['discussions'])
    for source, published in zip(discussion_data['discussions'], catalog['discussions']):
        assert all(published[key] == value for key, value in source.items()), source['id']
    layoff_data = json.loads((ROOT / 'data/layoffs.json').read_text())
    assert len(catalog['layoffs']) == len(layoff_data['layoffs'])
    recruiting_companies = {job['company_key'] for job in jobs}
    for source, published in zip(layoff_data['layoffs'], catalog['layoffs']):
        assert all(published[key] == value for key, value in source.items()), source['id']
        assert published['company_keys'] == [source['company_key']]
        assert source['company_key'] in recruiting_companies, source['id']
        assert set(published['platforms']) == {source['platform'], *(post['platform'] for post in source.get('community_sources', []))}
    people_data = load_people()
    assert catalog['people_areas'] == people_data['areas']
    assert catalog['people_teams'] == people_data.get('teams', {})
    assert catalog['people_focus_labels'] == FOCUS_LABELS
    assert len(catalog['people']) == len(people_data['people'])
    for source, published in zip(people_data['people'], catalog['people']):
        assert all(published[key] == value for key, value in source.items()), source['id']
        assert published['people_section'] == people_data['areas'][source['area']]['section']
        assert published['related_area_labels'] == [catalog['people_areas'][key]['label'] for key in source.get('related_areas', [])]
        assert published['team_names'] == [catalog['people_teams'][key]['label'] for key in source.get('affiliations', {})]
        assert published['domestic_academic_teams'] == domestic_academic_teams(source, catalog['people_teams'])
        assert published['focuses'] == person_focuses(source, catalog['people_teams'])
    page = (output / 'index.html').read_text()
    parser = PageParser()
    parser.feed(page)
    assert len(parser.ids) == len(set(parser.ids)), 'Duplicate HTML IDs'
    assert 'tab-discussions' in parser.ids
    assert 'tab-layoffs' in parser.ids
    assert {'tab-people', 'people-area-filter', 'people-team-filter', 'people-focus-filter'} <= set(parser.ids)
    for name, expected in [('initial-catalog', catalog), ('initial-questions', questions)]:
        payload = parser.embedded[name]
        assert '<' not in payload, 'Embedded data can break out of its JSON element'
        assert json.loads(payload) == expected, 'Embedded and downloadable data do not match'
    hostile = {'body': '</script><script>alert(1)</script> & <tag>', 'title': '中文题解'}
    safe_payload = script_json(hostile)
    assert '<' not in safe_payload and json.loads(safe_payload) == hostile
    for asset in parser.assets:
        assert asset.startswith('./')
        assert (output / asset.split('?')[0]).is_file(), asset
    for name in ('index.html', 'app.js'):
        assert not re.search(r'__[A-Z_]+__', (output / name).read_text())
    assert 'localhost' not in page and '127.0.0.1' not in page
    assert all((output / name).is_file() for name in STATIC_FILES)
    with tempfile.TemporaryDirectory(prefix='llm-interview-site-') as temp:
        build(Path(temp))
        expected = {str(path.relative_to(temp)): path.read_bytes() for path in Path(temp).rglob('*') if path.is_file()}
        actual = {str(path.relative_to(output)): path.read_bytes() for path in output.rglob('*') if path.is_file()}
        assert actual == expected, 'Site build is not reproducible or has unexpected files'
    print('Site checks passed: source IDs, URLs, dates, question bodies, assets and reproducible output.')


if __name__ == '__main__':
    main()
