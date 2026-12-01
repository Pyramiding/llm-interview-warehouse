"""Run the synthetic support and serving-queue portfolio demos on a CPU."""
from __future__ import annotations

import argparse
import heapq
import json
import math
import sqlite3


ARTICLES = [
    ('D001', 'ingest indicator',
     'In the fictional Orchid sensor, a steady amber ingest indicator means the sample queue is full.'),
    ('D002', 'pairing code',
     'In the fictional Orchid sensor, a pairing code expires after seven simulated minutes.'),
    ('D003', 'sample export',
     'The fictional Orchid sensor exports saved samples as newline-delimited JSON.'),
    ('D004', 'calibration record',
     'The fictional Larch sensor stores its last calibration time in the simulation dashboard.'),
]

SUPPORT_CHECKS = (
    ('ingest indicator', 'D001'),
    ('pairing code', 'D002'),
    ('sample export', 'D003'),
    ('calibration record', 'D004'),
    ('warranty length', None),
    ('pairing warranty', None),
)


def support_demo():
    with sqlite3.connect(':memory:') as database:
        database.execute('CREATE VIRTUAL TABLE articles USING fts5(doc_id UNINDEXED, title, passage)')
        database.executemany('INSERT INTO articles VALUES (?, ?, ?)', ARTICLES)
        outputs = []
        for query, expected in SUPPORT_CHECKS:
            terms = [term for term in query.lower().split() if term.isascii() and term.isalpha()]
            phrase = ' AND '.join(f'"{term}"' for term in terms)
            row = database.execute(
                'SELECT doc_id, passage FROM articles WHERE articles MATCH ? ORDER BY rank, doc_id LIMIT 1',
                (phrase,),
            ).fetchone() if phrase else None
            result = {'query': query, 'citation': row[0], 'reply': row[1]} if row else {
                'query': query, 'citation': None, 'reply': 'Hand off for clarification.',
            }
            assert result['citation'] == expected, (query, result)
            outputs.append(result)
    return {'checked': len(outputs), 'cited': sum(bool(row['citation']) for row in outputs),
            'handed_off': sum(row['citation'] is None for row in outputs), 'examples': outputs}


def workload():
    # Two bursts of longer requests are interleaved with steady shorter ones.
    arrivals = [index * 9 for index in range(45)]
    arrivals.extend([60 + index * 2 for index in range(20)])
    arrivals.extend([250 + index * 2 for index in range(20)])
    return [(arrival, 11 if index % 4 else 30) for index, arrival in enumerate(sorted(arrivals))]


def simulate(requests, workers, wait_limit=None):
    available = [0] * workers
    waits = []
    elapsed = []
    rejected = 0
    for arrival, service in requests:
        earliest = available[0]
        start = max(arrival, earliest)
        wait = start - arrival
        if wait_limit is not None and wait > wait_limit:
            rejected += 1
            continue
        finish = start + service
        heapq.heapreplace(available, finish)
        waits.append(wait)
        elapsed.append(finish - arrival)
    assert len(waits) + rejected == len(requests)

    def p95(values):
        return sorted(values)[math.ceil(.95 * len(values)) - 1]

    return {'completed': len(waits), 'rejected': rejected,
            'p95_queue_ms': p95(waits), 'p95_total_ms': p95(elapsed)}


def serving_demo():
    requests = workload()
    baseline = simulate(requests, 2)
    more_workers = simulate(requests, 3)
    bounded_wait = simulate(requests, 2, wait_limit=35)
    assert more_workers['p95_queue_ms'] < baseline['p95_queue_ms']
    assert bounded_wait['p95_queue_ms'] <= 35 and bounded_wait['rejected'] > 0
    return {'requests': len(requests), 'two_workers': baseline, 'three_workers': more_workers,
            'two_workers_wait_limit_35_ms': bounded_wait}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('demo', choices=('support', 'queue'))
    args = parser.parse_args()
    runner = {'support': support_demo, 'queue': serving_demo}[args.demo]
    print(json.dumps(runner(), ensure_ascii=False, indent=2))
