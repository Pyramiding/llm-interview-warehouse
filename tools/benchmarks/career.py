"""Run CPU retrieval and inference benchmarks on fully generated data.

From the repo root, with Python 3.12 and numpy==2.5.2 installed:
    VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 tools/benchmarks/career.py

Quality values should reproduce with the same seeds. Timing is measured locally.
"""
import argparse
from collections import Counter, defaultdict
from heapq import nlargest
from itertools import product
from math import ceil, log, log2, sqrt
import random
import re
from statistics import mean, median
import json
from time import perf_counter_ns

FAMILIES = ['sundial', 'notebook', 'birdhouse', 'lantern', 'compass', 'sketchpad',
            'planter', 'telescope', 'raincoat', 'binoculars', 'windchime', 'hourglass']
BRANDS = ['Alder', 'Marlin', 'Pinecrest']
COLORS = ['blue', 'green', 'red', 'white']
SIZES = ['mini', 'standard', 'large']
MATERIALS = ['bamboo', 'linen', 'aluminum', 'paper']
NOTES = ['spare shelf display', 'sample card packing', 'seasonal catalog entry', 'storage case manual']
QUERY_GROUPS = ['完整货号', '类别与属性', '类别拼写扰动']


def tokens(text):
    return re.findall(r'[a-z0-9]+', text.lower())


def trigrams(text):
    result = []
    for token in tokens(text):
        word = '^' + token + '$'
        result.extend(word[i:i + 3] for i in range(len(word) - 2))
    return result


def generated_catalog():
    rng = random.Random(1701)
    documents = list(product(FAMILIES, BRANDS, COLORS, SIZES))
    rng.shuffle(documents)
    texts = [
        f'{brand} {family} {color} {size} sku{index:04d} '
        + ' '.join(rng.choices(MATERIALS + NOTES, k=rng.randrange(1, 5)))
        for index, (family, brand, color, size) in enumerate(documents)
    ]
    queries = []
    for index in rng.sample(range(len(texts)), 24):
        queries.append((QUERY_GROUPS[0], f'sku{index:04d}', {index}))
    # Each category and color-size pair has three relevant documents, one per brand.
    for family, color, size in rng.sample(list(product(FAMILIES, COLORS, SIZES)), 24):
        relevant = {i for i, (f, _, c, s) in enumerate(documents) if (f, c, s) == (family, color, size)}
        assert len(relevant) == len(BRANDS)
        queries.append((QUERY_GROUPS[1], f'{family} {color} {size}', relevant))
        positions = [i for i in range(1, len(family) - 1) if family[i] != family[i + 1]]
        position = rng.choice(positions)
        typo = family[:position] + family[position + 1] + family[position] + family[position + 2:]
        assert typo != family and typo not in FAMILIES
        queries.append((QUERY_GROUPS[2], f'{typo} {color} {size}', relevant))
    return texts, queries


def postings(documents):
    index = defaultdict(list)
    for doc_id, terms in enumerate(documents):
        for term, count in Counter(terms).items():
            index[term].append((doc_id, count))
    return index


def rank(scores, k):
    return nlargest(k, scores, key=lambda doc: (scores[doc], -doc))


def build_bm25(texts):
    terms = [tokens(text) for text in texts]
    index = postings(terms)
    lengths = [len(row) for row in terms]
    average_length = mean(lengths)
    idf = {term: log(1 + (len(texts) - len(rows) + .5) / (len(rows) + .5)) for term, rows in index.items()}
    normalizer = [1.2 * (.25 + .75 * length / average_length) for length in lengths]

    def search(query, k):
        scores = defaultdict(float)
        for term in dict.fromkeys(tokens(query)):
            for doc, count in index.get(term, ()):
                scores[doc] += idf[term] * count * 2.2 / (count + normalizer[doc])
        return rank(scores, k)

    return search


def build_tfidf(texts):
    documents = [trigrams(text) for text in texts]
    unweighted = postings(documents)
    idf = {term: 1 + log((1 + len(texts)) / (1 + len(rows))) for term, rows in unweighted.items()}

    def vector(terms):
        weights = {term: count * idf[term] for term, count in Counter(terms).items() if term in idf}
        norm = sqrt(sum(weight ** 2 for weight in weights.values())) or 1
        return {term: weight / norm for term, weight in weights.items()}

    index = defaultdict(list)
    for doc, terms in enumerate(documents):
        for term, weight in vector(terms).items():
            index[term].append((doc, weight))

    def search(query, k):
        scores = defaultdict(float)
        for term, weight in vector(trigrams(query)).items():
            for doc, doc_weight in index[term]:
                scores[doc] += weight * doc_weight
        return rank(scores, k)

    return search


def build_hybrid(bm25, tfidf):
    def search(query, k):
        scores = defaultdict(float)
        for candidates in (bm25(query, 30), tfidf(query, 30)):
            for position, doc in enumerate(candidates, 1):
                scores[doc] += 1 / (60 + position)
        return rank(scores, k)

    return search


def binary_quality(ranking, relevant, k):
    hits = [doc in relevant for doc in ranking[:k]]
    dcg = sum(hit / log2(i + 2) for i, hit in enumerate(hits))
    ideal = sum(1 / log2(i + 2) for i in range(min(k, len(relevant))))
    return sum(hits) / len(relevant), dcg / ideal


def time_search(searchers, inputs, repeat=5):
    samples = defaultdict(list)
    call_order = [(group, query, name) for group, query in inputs for name in searchers]
    for _, query, name in call_order:
        searchers[name](query)
    rng = random.Random(3001)
    for _ in range(repeat):
        rng.shuffle(call_order)
        for group, query, name in call_order:
            before = perf_counter_ns()
            searchers[name](query)
            samples[group, name].append((perf_counter_ns() - before) / 1000)
    return samples


def latency(values):
    ordered = sorted(values)
    return median(ordered), ordered[ceil(.95 * len(ordered)) - 1]


def lexical():
    texts, queries = generated_catalog()
    bm25 = build_bm25(texts)
    tfidf = build_tfidf(texts)
    searchers = {name: (lambda q, search=search: search(q, 5)) for name, search in [
        ('BM25', bm25), ('字符 3-gram TF-IDF', tfidf), ('BM25 + TF-IDF（RRF）', build_hybrid(bm25, tfidf)),
    ]}
    quality = defaultdict(list)
    for group, query, relevant in queries:
        for name, search in searchers.items():
            ranking = search(query)
            assert len(set(ranking)) == len(ranking)
            quality[group, name].append(binary_quality(ranking, relevant, 5))
    timings = time_search(searchers, [(group, query) for group, query, _ in queries])
    rows = []
    for group in QUERY_GROUPS:
        for name in searchers:
            recall, ndcg = map(mean, zip(*quality[group, name]))
            p50, p95 = latency(timings[group, name])
            rows.append([group, name, f'{recall:.3f}', f'{ndcg:.3f}', f'{p50:.1f}', f'{p95:.1f}'])
    return {
        'documents': len(texts),
        'queries': len(queries),
        'latency_samples_per_group_and_method': len(timings[QUERY_GROUPS[0], 'BM25']),
        'rows': rows,
    }


def vector_neighbors():
    import numpy as np

    dimension, buckets, n_docs, n_train, n_queries = 64, 48, 24000, 4096, 120
    rng = np.random.default_rng(8419)

    def unit(rows):
        return rows / np.linalg.norm(rows, axis=1, keepdims=True)

    centers = unit(rng.standard_normal((buckets, dimension), dtype=np.float32))

    def sample(size):
        assignment = rng.integers(0, buckets, size)
        noise = rng.standard_normal((size, dimension), dtype=np.float32)
        return unit(centers[assignment] + .12 * noise)

    train = sample(n_train)
    database = sample(n_docs)
    queries = sample(n_queries)
    first = rng.integers(0, buckets, n_queries // 2)
    second = (first + rng.integers(1, buckets, n_queries // 2)) % buckets
    noise = rng.standard_normal((n_queries // 2, dimension), dtype=np.float32)
    queries[n_queries // 2:] = unit(.5 * (centers[first] + centers[second]) + .14 * noise)

    centroids = train[rng.choice(n_train, buckets, replace=False)].copy()
    for _ in range(8):
        assignments = np.argmax(train @ centroids.T, axis=1)
        sums = np.zeros_like(centroids)
        np.add.at(sums, assignments, train)
        empty = np.bincount(assignments, minlength=buckets) == 0
        sums[empty] = centroids[empty]
        centroids = unit(sums)
    memberships = np.argmax(database @ centroids.T, axis=1)
    lists = [np.flatnonzero(memberships == group) for group in range(buckets)]

    def top_k(scores, k):
        k = min(k, len(scores))
        selected = np.argpartition(scores, len(scores) - k)[-k:]
        return selected[np.argsort(-scores[selected], kind='stable')]

    def exact(query):
        return top_k(database @ query, 10), n_docs

    def approximate(query, nprobe):
        choices = top_k(centroids @ query, nprobe)
        candidates = np.concatenate([lists[choice] for choice in choices])
        chosen = candidates[top_k(database[candidates] @ query, 10)]
        return chosen, len(candidates)

    ground_truth = [set(exact(query)[0]) for query in queries]
    assert all(len(ids) == 10 for ids in ground_truth)
    full_probes, full_candidates = approximate(queries[0], buckets)
    assert full_candidates == n_docs and set(full_probes) == ground_truth[0]

    searchers = {'全库精确点积': exact}
    for nprobe in (1, 4, 12):
        searchers[f'聚类分桶 nprobe={nprobe}'] = lambda q, nprobe=nprobe: approximate(q, nprobe)
    timings = time_search(searchers, [('全部', q) for q in queries])
    rows = []
    for name, search in searchers.items():
        values = [search(query) for query in queries]
        recall = [len(truth.intersection(found)) / 10 for truth, (found, _) in zip(ground_truth, values)]
        p50, p95 = latency(timings['全部', name])
        rows.append([name, f'{mean(recall):.3f}', f'{mean(recall[:n_queries // 2]):.3f}',
                     f'{mean(recall[n_queries // 2:]):.3f}', f'{mean(count for _, count in values):.1f}',
                     f'{p50:.1f}', f'{p95:.1f}'])
    return {
        'numpy': np.__version__, 'dimension': dimension, 'documents': n_docs,
        'training': n_train, 'queries': n_queries, 'buckets': buckets,
        'latency_samples_per_method': len(timings['全部', '全库精确点积']), 'rows': rows,
    }


def inference_batch():
    import numpy as np

    rng = np.random.default_rng(6027)
    total = 1024
    inputs = rng.standard_normal((total, 128), dtype=np.float32)
    hidden_weights = rng.standard_normal((128, 256), dtype=np.float32) / sqrt(128)
    output_weights = rng.standard_normal((256, 32), dtype=np.float32) / sqrt(256)
    batches = (1, 4, 16, 64)

    def run(source, size):
        output = np.empty((len(source), 32), dtype=np.float32)
        for start in range(0, len(source), size):
            stop = start + size
            output[start:stop] = np.maximum(source[start:stop] @ hidden_weights, 0) @ output_weights
        return output

    baseline = run(inputs, 1)
    errors = {}
    labels = baseline.argmax(axis=1)
    for batch in batches:
        output = run(inputs, batch)
        differences = (output.argmax(axis=1) != labels).sum()
        error = float(np.max(np.abs(output - baseline)))
        assert error < 1e-4
        errors[batch] = (error, int(differences))

    searchers = {batch: (lambda x, batch=batch: run(x, batch)) for batch in batches}
    timings = time_search(searchers, [('整组', inputs)], repeat=30)
    rows = []
    for batch in batches:
        p50, p95 = latency(timings['整组', batch])
        error, differences = errors[batch]
        rows.append([str(batch), f'{p50 / 1000:.3f}', f'{p95 / 1000:.3f}',
                     f'{total / (p50 / 1_000_000):.0f}', f'{error:.2e}', str(differences)])
    return {'numpy': np.__version__, 'sample_count': total, 'rows': rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--only', choices=('lexical', 'neighbors', 'inference'))
    args = parser.parse_args()
    runners = {'lexical': lexical, 'neighbors': vector_neighbors, 'inference': inference_batch}
    result = {key: runner() for key, runner in runners.items() if args.only is None or key == args.only}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
