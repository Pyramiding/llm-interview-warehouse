"""Build reproducible snapshots from published revisions of the job catalog."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import unicodedata
from collections import Counter
from datetime import datetime
from zoneinfo import ZoneInfo

COHORT = re.compile(r'2027\s*届|(?<!\d)27\s*届')
STATUSES = ('apply_link', 'needs_check', 'closed')


def cohort_jobs(recruiting):
    """Keep school recruitment entries explicitly naming the cohort in an opened official JD."""
    return [
        job for job in recruiting['jobs']
        if job['job_type'] == '校招' and job['platform'] == '招聘官网' and job['verification'] == 'opened'
        and COHORT.search(unicodedata.normalize('NFKC', job['title']))
    ]


def git(*args):
    return subprocess.check_output(['git', *args], text=True).strip()


def snapshots(refs):
    previous = None
    seen = set()
    result = []
    for ref in refs:
        commit = git('rev-parse', '--verify', '--end-of-options', f'{ref}^{{commit}}')
        stamp = datetime.fromisoformat(git('show', '--no-patch', '--format=%cI', commit))
        date = stamp.astimezone(ZoneInfo('Asia/Shanghai')).date().isoformat()
        if date in seen or (result and date < result[-1]['date']):
            raise ValueError('Use one revision per date, in chronological order.')
        seen.add(date)
        records = cohort_jobs(json.loads(git('show', f'{commit}:data/jobs.json')))
        status = Counter(job['job_status'] for job in records)
        companies = Counter(job['company_key'] for job in records)
        urls = {job['url'] for job in records}
        result.append({
            'date': date, 'commit': commit, 'total': len(records),
            'status': {key: status[key] for key in STATUSES},
            'added': None if previous is None else len(urls - previous),
            'removed': None if previous is None else len(previous - urls),
            'companies': dict(sorted(companies.items())),
        })
        previous = urls
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revisions', nargs='+', help='Published Git revisions in chronological order')
    args = parser.parse_args()
    print(json.dumps(snapshots(args.revisions), ensure_ascii=False, indent=2))
