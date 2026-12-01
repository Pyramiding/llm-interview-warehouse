"""Run small, fixed-input CPU checks for the search and experiment recipes."""

import argparse
import csv
import json
import math
from pathlib import Path
import sqlite3
import tempfile
import time


def make_index(documents):
    database = sqlite3.connect(':memory:')
    database.execute('CREATE VIRTUAL TABLE docs USING fts5(title, body)')
    database.executemany('INSERT INTO docs(rowid, title, body) VALUES (?, ?, ?)', documents)
    return database


def fts_snippets():
    docs = [
        (1, 'Car charger', 'An accessory for a vehicle with a USB socket'),
        (2, 'Road power', 'Car charger for road trips'),
        (3, 'Vehicle adapter', 'Automobile power converter'),
        (4, 'Travel pillow', 'Pillow with washable cover'),
    ]
    with make_index(docs) as database:
        query = '''
            SELECT rowid, snippet(docs, -1, '[', ']', '…', 12)
            FROM docs
            WHERE docs MATCH ?
            ORDER BY bm25(docs, ?, ?), rowid
        '''
        titled = database.execute(query, ('car charger', 2.0, 1.0)).fetchall()
        bodily = database.execute(query, ('car charger', 1.0, 2.0)).fetchall()
        synonymous = database.execute(query, ('automobile charger', 2.0, 1.0)).fetchall()
        variant = database.execute(query, ('car charging', 2.0, 1.0)).fetchall()
    assert [row for row, _ in titled] == [1, 2]
    assert [row for row, _ in bodily] == [2, 1]
    assert all('[Car]' in passage and '[charger]' in passage for _, passage in titled)
    assert not synonymous and not variant
    return {'title_first': titled, 'body_first': bodily,
            'synonym_hits': len(synonymous), 'word_variant_hits': len(variant)}


def fts_weighted():
    docs = [
        (1, 'USB charger', 'Compact power accessory'),
        (2, 'Power station', 'usb charger usb charger usb charger usb charger usb charger'),
        (3, 'Wall adapter', 'Standard wall power for travel'),
        (4, 'Travel plug', 'Wall adapter travel plug charger'),
        (5, 'Wireless pad', 'Charging pad for compatible phones'),
        (6, 'Portable case', 'wireless pad wireless pad with laptop dock'),
        (7, 'Laptop dock', 'Dock with HDMI and USB ports'),
        (8, 'Storage tray', 'Desk organizer for cables, travel plug and notebooks'),
        (9, 'USB charging kit', 'Includes a spare usb charger, wall adapter and wireless pad'),
        (10, 'Laptop dock bag', 'Includes space for a usb charger'),
    ]
    relevant = {'usb charger': 1, 'wall adapter': 3, 'travel plug': 4,
                'wireless pad': 5, 'laptop dock': 7}
    batches = []
    with make_index(docs) as database:
        for phrase, relevant_id in relevant.items():
            query = 'SELECT rowid, {rank} AS score FROM docs WHERE docs MATCH ? ORDER BY score, rowid'
            default = database.execute(query.format(rank='bm25(docs)'), (phrase,)).fetchall()
            title = database.execute(query.format(rank='bm25(docs, 5.0, 1.0)'), (phrase,)).fetchall()
            assert {rowid for rowid, _ in default} == {rowid for rowid, _ in title}
            batches.append((phrase, relevant_id, default, title))
    changed = [phrase for phrase, _, default, title in batches if default != title]
    assert changed
    rows = []
    for phrase, _, default, title in batches:
        for approach, hits in [('default', default), ('title_5', title)]:
            rows.extend((phrase, approach, rank, docid, score)
                        for rank, (docid, score) in enumerate(hits, start=1))
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'rankings.csv'
        with path.open('w', encoding='utf-8', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['query', 'approach', 'rank', 'document', 'bm25'])
            writer.writerows(rows)
        with path.open(encoding='utf-8', newline='') as file:
            assert len(list(csv.DictReader(file))) == len(rows)
    top3 = lambda hits: [docid for docid, _ in hits[:3]]
    return {'queries': len(batches), 'matched_set_unchanged': True, 'csv_rows': len(rows),
            'score_or_rank_changed_queries': len(changed),
            'hit_at_3': {'default': sum(relevant_id in top3(default) for _, relevant_id, default, _ in batches),
                         'title_5': sum(relevant_id in top3(title) for _, relevant_id, _, title in batches)},
            'usb_charger_top_3': {'default': top3(batches[0][2]), 'title_5': top3(batches[0][3])}}


def ir_reference():
    early = {'q1': ['bad', 'strong', 'weak', 'bad2', 'bad3'],
             'q2': ['strong', 'bad', 'weak', 'bad2', 'bad3'],
             'q3': ['bad', 'bad2', 'strong', 'weak', 'bad3']}
    late = {qid: sorted(ranking, key=lambda docid: docid == 'weak') for qid, ranking in early.items()}
    grades = {'strong': 2, 'weak': 1}
    ideal_dcg = 2 + 1 / math.log2(3)

    def measures(rank):
        first = next((position for position, docid in enumerate(rank, start=1) if docid in grades), None)
        dcg = sum(grades.get(docid, 0) / math.log2(position + 1)
                  for position, docid in enumerate(rank[:10], start=1))
        return 1 / first if first else 0.0, dcg / ideal_dcg, sum(docid in grades for docid in rank[:10]) / len(grades)

    def average(rankings):
        values = [measures(rank) for rank in rankings.values()]
        return dict(zip(('RR@10', 'nDCG@10', 'R@10'), (sum(column) / len(column) for column in zip(*values))))

    q1_rr, q1_ndcg, _ = measures(early['q1'])
    assert q1_rr == 0.5
    assert round(q1_ndcg, 6) == 0.669672
    baseline = {name: average(runs) for name, runs in [('early', early), ('late', late)]}
    with_miss = {name: average(dict(runs, q4=['bad'])) for name, runs in [('early', early), ('late', late)]}
    assert baseline['early']['RR@10'] == baseline['late']['RR@10']
    assert baseline['early']['nDCG@10'] > baseline['late']['nDCG@10']
    assert math.isclose(with_miss['early']['RR@10'], baseline['early']['RR@10'] * 3 / 4)
    return {'three_queries': baseline, 'with_miss_query': with_miss,
            'q1': {'RR@10': q1_rr, 'nDCG@10': q1_ndcg}}


def ab_reference():
    from scipy.stats import chisquare

    scenarios = {
        'balanced': ((1000, 100), (1000, 100)),
        'srm': ((1150, 115), (850, 85)),
        'different_conversion': ((1000, 100), (1000, 150)),
    }

    def compare(nobs, nconversions):
        difference = nconversions[1] / nobs[1] - nconversions[0] / nobs[0]
        pooled = sum(nconversions) / sum(nobs)
        standard_error = math.sqrt(pooled * (1 - pooled) * (1/nobs[0] + 1/nobs[1]))
        z = abs(difference / standard_error)
        return {'srm_p': float(chisquare(nobs).pvalue),
                'conversion_p': math.erfc(z / math.sqrt(2)),
                'conversion_lift_pp': 100 * difference}

    reports = {}
    for name, parts in scenarios.items():
        users, conversions = list(zip(*parts))
        reports[name] = compare(users, conversions)
    assert reports['balanced']['srm_p'] == 1.0
    assert reports['srm']['srm_p'] < 0.001 and reports['srm']['conversion_p'] == 1.0
    assert reports['different_conversion']['srm_p'] == 1.0
    assert reports['different_conversion']['conversion_p'] < 0.01

    events = [(group, index, index < conversions) for group, (users, conversions) in
              zip(('control', 'treatment'), scenarios['different_conversion'])
              for index in range(users)]
    events.extend(('treatment', 200, False) for _ in range(50))
    users_by_group, exposures_by_group, successes_by_group = [], [], []
    for group in ('control', 'treatment'):
        part = [(user, converted) for which, user, converted in events if which == group]
        users_by_group.append(len({user for user, _ in part}))
        exposures_by_group.append(len(part))
        successes_by_group.append(len({user for user, converted in part if converted}))
    assert users_by_group == [1000, 1000] and exposures_by_group == [1000, 1050]
    user_stats = compare(users_by_group, successes_by_group)
    exposure_stats = compare(exposures_by_group, successes_by_group)
    assert user_stats['conversion_lift_pp'] > exposure_stats['conversion_lift_pp']
    return {'scenarios': reports, 'repeated_exposure': {'per_user': user_stats, 'per_exposure': exposure_stats}}


def cosine_reference():
    import numpy as np

    docs = np.array([[3, 0], [1, 1], [0.9, 0.1]], dtype=np.float32)
    query = np.array([1, 1], dtype=np.float32)

    def ordering(corpus, request, normalize=False):
        if normalize:
            corpus = corpus / np.linalg.norm(corpus, axis=1, keepdims=True)
            request = request / np.linalg.norm(request)
        scores = corpus @ request
        return np.argsort(-scores).tolist(), scores.tolist()

    raw, raw_scores = ordering(docs, query)
    normalized, normalized_scores = ordering(docs, query, normalize=True)
    assert raw == [0, 1, 2] and normalized == [1, 2, 0]
    extra = np.array([[2, 0.5], [-1, 4], [0, 0], [-2, -1]], dtype=np.float32)
    expanded = np.concatenate([docs, extra])
    nonzero = expanded[np.linalg.norm(expanded, axis=1) > 0]
    expanded_order, _ = ordering(nonzero, query, normalize=True)
    assert len(expanded) - len(nonzero) == 1
    return {'raw_top3': raw, 'raw_scores_by_id': raw_scores,
            'normalized_top3': normalized, 'normalized_scores_by_id': normalized_scores,
            'expanded_normalized': expanded_order, 'excluded_zero_vectors': len(expanded)-len(nonzero)}


def tfidf_typo():
    import numpy as np
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    brands = ['Asterwire', 'Brimstar', 'Cirranet', 'Deltara', 'Evonix',
              'Fernatal', 'Genomax', 'Hesperra', 'Ivoris', 'Juniperra']
    products = [f'{brand} {model} headphones' for brand in brands for model in
                ('AX-412', 'QR-500', 'BXT-240', 'AX-421', 'QR-520')]
    targets = [(i, ' '.join(title.split()[:2])) for i, title in enumerate(products) if i%5 in (0, 1)]
    original = [phrase for _, phrase in targets]
    disturbed = []
    for i, phrase in enumerate(original):
        brand, model = phrase.split()
        alternatives = [brand[1:] + ' ' + model.replace('-', ''), phrase.upper(),
                        brand + ' ' + model.replace('-', ''), brand[:-1] + ' ' + model[:-1]]
        disturbed.append(alternatives[i % len(alternatives)])

    reports, top_results = {}, {}
    for name, analyzer, grams in [('word', 'word', (1, 2)), ('char', 'char_wb', (2, 4))]:
        vectorizer = TfidfVectorizer(analyzer=analyzer, ngram_range=grams)
        index = vectorizer.fit_transform(products)
        report = {'features': int(index.shape[1]), 'nonzero': int(index.nnz)}
        top_results[name] = {}
        for query_type, queries in [('original', original), ('perturbed', disturbed)]:
            start = time.perf_counter()
            similarities = cosine_similarity(vectorizer.transform(queries), index)
            ranks = np.argsort(-similarities, axis=1, kind='stable')[:, :5]
            report[query_type] = int(sum(int(i in rank) for (i, _), rank in zip(targets, ranks)))
            report[f'{query_type}_ms'] = round(1000 * (time.perf_counter() - start), 2)
            top_results[name][query_type] = ranks
        reports[name] = report
    changed = [
        {'query': query, 'expected_doc': product, 'word': int(word[0]), 'char': int(char[0])}
        for query, (product, _), word, char in zip(
            disturbed, targets, top_results['word']['perturbed'], top_results['char']['perturbed'])
        if product not in word and product in char
    ]
    assert len(targets) == 20 and changed
    return {'catalog': len(products), 'queries_per_group': len(targets),
            'hit_at_5': reports, 'example': changed[0]}


def risk_budget():
    import numpy as np
    from sklearn.metrics import precision_recall_curve

    rng = np.random.default_rng(20261201)
    days = np.repeat(np.arange(14), 1200)
    scores = rng.uniform(0, 1, len(days))
    labels = rng.binomial(1, 0.002 + 0.35 * scores**12)
    training = days < 7
    _, recall, thresholds = precision_recall_curve(labels[training], scores[training])
    ranked = np.sort(scores[training])
    counts = len(ranked) - np.searchsorted(ranked, thresholds, side='left')
    feasible = np.flatnonzero(counts <= 7 * 100)
    pick = max(feasible, key=lambda i: (recall[i], -counts[i]))
    threshold = float(thresholds[pick])

    def evaluate(batch_scores, batch_days, batch_labels, per_day):
        accepted, hits, misses = [], [], []
        for day in np.unique(batch_days):
            in_day = batch_days == day
            scores_in_day = batch_scores[in_day]
            labels_in_day = batch_labels[in_day]
            if per_day:
                positions = np.argsort(-scores_in_day, kind='stable')[:100]
            else:
                positions = np.flatnonzero(scores_in_day >= threshold)
            accepted.append(len(positions))
            hits.append(int(labels_in_day[positions].sum()))
            misses.append(int(labels_in_day.sum()) - hits[-1])
        return {'alerts': accepted, 'hits': hits, 'misses': misses, 'precision': sum(hits)/sum(accepted),
                'recall': sum(hits)/(sum(hits)+sum(misses)),
                'days_over_capacity': sum(count > 100 for count in accepted)}

    holdout = ~training
    held = (scores[holdout], days[holdout], labels[holdout])
    burst = (np.concatenate([held[0], rng.uniform(0, 1, 1200)]),
             np.concatenate([held[1], np.full(1200, 10)]))
    burst_labels = np.concatenate([held[2], rng.binomial(1, 0.002 + 0.35 * burst[0][-1200:]**12)])
    before = evaluate(*held, per_day=False)
    fixed = evaluate(*burst, burst_labels, per_day=False)
    capacity = evaluate(*burst, burst_labels, per_day=True)
    assert len(before['alerts']) == 7 and fixed['alerts'][3] > before['alerts'][3]
    assert fixed['alerts'][3] > 100 and capacity['days_over_capacity'] == 0
    return {'threshold': threshold, 'tuning_alerts': int(counts[pick]),
            'holdout': before, 'burst_fixed_threshold': fixed, 'burst_fixed_capacity': capacity}


CHECKS = {
    'fts-snippets': fts_snippets,
    'fts-weighted': fts_weighted,
    'ir-reference': ir_reference,
    'ab-reference': ab_reference,
    'cosine-reference': cosine_reference,
    'tfidf-typo': tfidf_typo,
    'risk-budget': risk_budget,
}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('check', choices=CHECKS)
    arguments = parser.parse_args()
    print(json.dumps(CHECKS[arguments.check](), ensure_ascii=False, indent=2))
