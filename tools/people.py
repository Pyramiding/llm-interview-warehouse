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
HOMEPAGE_LABELS = {
    'personal': '个人主页',
    'institution': '机构人物页',
    'archive': '历史档案',
    'developer': '个人开发主页',
    'bibliography': '学术作者页',
}


def load_people():
    data = json.loads((ROOT / 'data/people.json').read_text())
    areas, people = data['areas'], data['people']
    assert all(re.fullmatch(r'[a-z]+(?:-[a-z]+)*', key) and key not in SECTION_LABELS for key in areas)
    assert {area['section'] for area in areas.values()} == set(SECTION_LABELS)
    assert all(area['label'].strip() for area in areas.values())
    ids, names, urls = set(), set(), set()
    for person in people:
        key, name, url = person['id'], person['title'].strip(), person['url']
        assert re.fullmatch(r'PPL\d{3,4}', key) and key not in ids, f'Invalid or duplicate ID: {key}'
        assert name and name.casefold() not in names, f'Missing or duplicate name: {key}'
        assert person['area'] in areas and person['homepage_kind'] in HOMEPAGE_LABELS, f'Invalid section or homepage type: {key}'
        assert is_https(url) and url not in urls, f'Invalid or duplicate homepage: {key}'
        assert person['summary'].strip() and person['keywords'] and all(word.strip() for word in person['keywords']), f'Missing profile text: {key}'
        assert person['evidence_label'].strip() and is_https(person['evidence_url']), f'Missing work or biography link: {key}'
        ids.add(key)
        names.add(name.casefold())
        urls.add(url)
    assert {person['area'] for person in people} == set(areas), 'Empty area in people directory'
    return data


def people_url(area=''):
    filters = {'view': 'people'}
    if area:
        filters['people_area'] = area
    return f'{SITE_URL}?{urlencode(filters)}#library'


def build_people_index():
    data = load_people()
    areas, people = data['areas'], data['people']
    llm_count = sum(areas[person['area']]['section'] == 'llm' for person in people)
    lines = [
        '# 人物目录', '',
        f'[打开网页版]({people_url()}) · [只看大模型人物]({people_url("llm")}) · [回到仓库首页](../README.md)', '',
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
                homepage = HOMEPAGE_LABELS[person['homepage_kind']]
                lines.append(
                    f'- **{person["title"]}**。{person["summary"]} '
                    f'[{homepage}]({person["url"]}) · [{person["evidence_label"]}]({person["evidence_url"]})'
                )
            lines.append('')
    (ROOT / 'docs/people.md').write_text('\n'.join(lines).rstrip() + '\n')
