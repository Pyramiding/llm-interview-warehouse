"""Run the documented CPU labs against self-contained synthetic inputs.

Use Python 3.12 and install the dependencies for the selected lab:
  PyTorch labs: python -m pip install torch==2.12.1 numpy==2.2.2
  BPE lab: python -m pip install tokenizers==0.22.0
  Parquet lab: python -m pip install duckdb==1.4.2
  ASR scoring lab: python -m pip install jiwer==4.0.0
  Telemetry labs: python -m pip install opentelemetry-sdk==1.39.1

Run "python tools/repro/infra.py --help" for the available lab IDs.
"""

import argparse
from bisect import bisect_left
from collections import Counter
from datetime import datetime
from importlib.metadata import version
from io import StringIO
import json
from pathlib import Path
import platform
from tempfile import TemporaryDirectory
from time import perf_counter, sleep
import unicodedata


def gradient_accumulation():
    import torch
    from torch import nn

    torch.set_num_threads(1)
    torch.manual_seed(42)
    features = torch.randn(64, 5, dtype=torch.float64)
    targets = features @ torch.arange(5, dtype=torch.float64)[:, None] + 0.5
    model = nn.Linear(5, 1, dtype=torch.float64)
    initial = {name: value.clone() for name, value in model.state_dict().items()}

    def step(sizes, weights):
        model.load_state_dict(initial)
        optimizer = torch.optim.SGD(model.parameters(), lr=0.05)
        optimizer.zero_grad(set_to_none=True)
        start = 0
        for size, weight in zip(sizes, weights):
            end = start + size
            loss = nn.functional.mse_loss(model(features[start:end]), targets[start:end])
            (loss * weight).backward()
            start = end
        gradients = torch.cat([param.grad.flatten().clone() for param in model.parameters()])
        optimizer.step()
        weights = torch.cat([param.detach().flatten().clone() for param in model.parameters()])
        return gradients, weights

    baseline = step([64], [1])
    uniform = step([16] * 4, [0.25] * 4)
    unscaled = step([16] * 4, [1] * 4)
    sizes = [16, 16, 16, 15]
    shorter_baseline = step([63], [1])
    weighted = step(sizes, [size / 63 for size in sizes])
    equal_weight = step(sizes, [0.25] * 4)
    for reference, candidate in ((baseline, uniform), (shorter_baseline, weighted)):
        for expected, actual in zip(reference, candidate):
            torch.testing.assert_close(actual, expected, rtol=1e-12, atol=1e-12)
    return {
        'uniform_gradient_max_delta': (baseline[0] - uniform[0]).abs().max().item(),
        'uniform_weight_max_delta': (baseline[1] - uniform[1]).abs().max().item(),
        'uneven_gradient_max_delta': (shorter_baseline[0] - weighted[0]).abs().max().item(),
        'uneven_equal_weight_gradient_max_delta': (shorter_baseline[0] - equal_weight[0]).abs().max().item(),
        'unscaled_gradient_max_delta': (baseline[0] - unscaled[0]).abs().max().item(),
    }


def sampler_coverage():
    from torch.utils.data import DataLoader, DistributedSampler

    data = list(range(9))

    def sampler(rank, epoch, drop_last=False):
        result = DistributedSampler(data, num_replicas=2, rank=rank, seed=11, drop_last=drop_last)
        result.set_epoch(epoch)
        return result

    padded = [list(sampler(rank, 0)) for rank in range(2)]
    dropped = [list(sampler(rank, 0, drop_last=True)) for rank in range(2)]
    epoch_one = [list(sampler(rank, 1)) for rank in range(2)]
    mismatched = Counter(padded[0] + epoch_one[1])
    a, b = Counter(sum(padded, [])), Counter(sum(dropped, []))
    assert (a.total(), len(a), b.total(), len(b)) == (10, 9, 8, 8)
    assert padded != epoch_one and len(mismatched) < 9
    sizes = [
        [batch.numel() for batch in DataLoader(data, batch_size=2, sampler=sampler(0, 0), drop_last=drop)]
        for drop in (False, True)
    ]
    assert sizes == [[2, 2, 1], [2, 2]]
    return {
        'padded': padded,
        'dropped': dropped,
        'duplicated_ids': [item for item, total in a.items() if total > 1],
        'epoch_one': epoch_one,
        'mismatched_epoch_unique_ids': len(mismatched),
        'rank_0_dataloader_batch_sizes': sizes,
    }


def checkpoint_resume():
    import torch
    from torch import nn

    torch.set_num_threads(1)
    generator = torch.Generator().manual_seed(733)
    features = torch.randn(96, 4, generator=generator)
    targets = features.sum(dim=1, keepdim=True) + 0.25

    def fresh():
        torch.manual_seed(44)
        model = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Dropout(0.25), nn.Linear(8, 1))
        optimizer = torch.optim.Adam(model.parameters(), lr=0.02)
        scheduler = torch.optim.lr_scheduler.MultiStepLR(optimizer, milestones=[4, 8], gamma=0.5)
        return model, optimizer, scheduler

    def train(parts, position, steps):
        model, optimizer, scheduler = parts
        trajectory = []
        for _ in range(steps):
            index = slice(position, position + 8)
            optimizer.zero_grad(set_to_none=True)
            loss = nn.functional.mse_loss(model(features[index]), targets[index])
            loss.backward()
            optimizer.step()
            scheduler.step()
            trajectory.append((loss.item(), scheduler.get_last_lr()[0]))
            position += 8
        return trajectory, position

    uninterrupted = fresh()
    reference, _ = train(uninterrupted, 0, 12)
    first = fresh()
    prefix, position = train(first, 0, 6)
    with TemporaryDirectory() as temporary:
        checkpoint = Path(temporary) / 'checkpoint.pt'
        torch.save({
            'model': first[0].state_dict(), 'optimizer': first[1].state_dict(),
            'scheduler': first[2].state_dict(), 'random_cpu': torch.get_rng_state(),
            'step': 6, 'position': position,
        }, checkpoint)

        def resume(load_optimizer):
            model, optimizer, scheduler = fresh()
            state = torch.load(checkpoint, map_location='cpu', weights_only=True)
            model.load_state_dict(state['model'])
            if load_optimizer:
                optimizer.load_state_dict(state['optimizer'])
            else:
                # Preserve the learning rate in the ablation to isolate the optimizer history.
                for group, learning_rate in zip(optimizer.param_groups, state['scheduler']['_last_lr']):
                    group['lr'] = learning_rate
            scheduler.load_state_dict(state['scheduler'])
            torch.set_rng_state(state['random_cpu'])
            trajectory, _ = train((model, optimizer, scheduler), state['position'], 12 - state['step'])
            return trajectory, model

        suffix, restored = resume(load_optimizer=True)
        missing, _ = resume(load_optimizer=False)
    assert prefix + suffix == reference
    for name, parameter in restored.state_dict().items():
        torch.testing.assert_close(parameter, uninterrupted[0].state_dict()[name], rtol=0, atol=0)
    first_mismatch = next(step for step, pair in enumerate(zip(suffix, missing), 7) if pair[0] != pair[1])
    return {
        'matching_steps': len(reference), 'max_final_weight_delta': 0.0,
        'first_loss_mismatch_without_optimizer_history': first_mismatch,
        'last_learning_rate': reference[-1][1],
    }


def bytelevel_roundtrip():
    from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers

    corpus = [
        f'{topic} {channel} QUERY-{number:02d} 见 https://example.org/item/{number:02d}  🛠️'
        for number, topic in enumerate(('维修 客服', '配送 查询', '回复 构建', '文档 搜索') * 8)
        for channel in ('email', 'web')
    ]
    holdout = ['New  单号  🧩  https://example.net/Test', '客服答复  ASAP 🧪  秋天']
    report = {}
    with TemporaryDirectory() as tmp:
        for size in (300, 500):
            tokenizer = Tokenizer(models.BPE(unk_token='[UNK]'))
            tokenizer.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
            tokenizer.decoder = decoders.ByteLevel()
            tokenizer.train_from_iterator(corpus, trainer=trainers.BpeTrainer(
                vocab_size=size, special_tokens=['[UNK]'], show_progress=False,
                initial_alphabet=pre_tokenizers.ByteLevel.alphabet(),
            ))
            path = Path(tmp) / f'bytelevel-{size}.json'
            tokenizer.save(str(path))
            tokenizer = Tokenizer.from_file(str(path))
            encodings = [tokenizer.encode(item) for item in holdout]
            assert [tokenizer.decode(item.ids) for item in encodings] == holdout
            repeated = Counter(encodings[0].offsets)
            examples = [
                {'substring': holdout[0][start:end], 'start': start, 'end': end, 'tokens': count}
                for (start, end), count in repeated.items() if count > 1 and end > start
            ]
            lengths = [end - start for encoding in encodings for start, end in encoding.offsets]
            assert examples
            report[size] = {
                'actual_vocab': tokenizer.get_vocab_size(),
                'token_ids': [encoding.ids for encoding in encodings],
                'token_count': sum(len(encoding.ids) for encoding in encodings),
                'tokens_per_100_codepoints': round(100 * len(lengths) / sum(map(len, holdout)), 2),
                'offset_width_histogram': dict(Counter(lengths)),
                'shared_offsets': examples,
            }
    return report


def parquet_pruning():
    import duckdb

    with TemporaryDirectory() as tmp, duckdb.connect() as con:
        con.execute('SET threads=1')
        con.execute("""
            CREATE TABLE corpus AS
            SELECT i, (i % 40)::INTEGER AS day, 'channel-' || ((i // 40) % 5)::VARCHAR AS source,
                   repeat('synthetic sentence ', 1 + i % 16) AS body
            FROM range(200000) AS ids(i)
        """)
        results = {}
        output = {}
        for layout, sort_key in (('sorted', 'day, i'), ('shuffled', 'hash(i + 29)')):
            path = str(Path(tmp) / f'{layout}.parquet')
            con.execute(f"""
                COPY (SELECT day, source, body FROM corpus ORDER BY {sort_key})
                TO ? (FORMAT PARQUET, ROW_GROUP_SIZE 4096)
            """, [path])
            bounds = con.execute("""
                SELECT stats_min_value::INTEGER, stats_max_value::INTEGER
                FROM parquet_metadata(?) WHERE path_in_schema = 'day'
            """, [path]).fetchall()
            query = "SELECT day, source FROM read_parquet(?) WHERE day = 12"
            start = perf_counter()
            results[layout] = Counter(con.execute(query, [path]).fetchall())
            elapsed_ms = (perf_counter() - start) * 1000
            plan = con.execute('EXPLAIN ANALYZE ' + query, [path]).fetchone()[1]
            assert 'PARQUET' in plan.upper() and 'day=12' in plan.replace(' ', '')
            output[layout] = {
                'rows': results[layout].total(), 'row_groups': len(bounds),
                'candidate_row_groups_from_min_max': sum(low <= 12 <= high for low, high in bounds),
                'query_ms': round(elapsed_ms, 3), 'explain_analyze': plan,
            }
        assert results['sorted'] == results['shuffled'] and results['sorted'].total() == 5000
        assert output['sorted']['candidate_row_groups_from_min_max'] < output['shuffled']['candidate_row_groups_from_min_max']
    return output


def word_character_errors():
    from jiwer import process_characters, process_words

    def normalize(text):
        text = unicodedata.normalize('NFKC', text).casefold()
        without_punctuation = ''.join(c for c in text if not unicodedata.category(c).startswith('P'))
        return ' '.join(without_punctuation.split())

    sentences = {
        'en': (['Hello, WORLD!', 'hello rare extra fox stays near world'], ['hello world', 'hello rare fox stays near world added']),
        'zh': (['今天有雨。', '明天见'], ['今天下雨', '明天再见']),
    }

    def score(output, rate, length):
        counts = {key: getattr(output, key) for key in ('insertions', 'deletions', 'substitutions')}
        denominator = output.hits + output.substitutions + output.deletions
        assert denominator == length and abs(getattr(output, rate) * length - sum(counts.values())) < 1e-8
        return {'rate': getattr(output, rate), 'reference_length': length, **counts}

    result = {}
    for language, (references, hypotheses) in sentences.items():
        groups = ((references, hypotheses), (list(map(normalize, references)), list(map(normalize, hypotheses))))
        for mode, (ref, hyp) in zip(('raw', 'normalized'), groups):
            words = process_words(ref, hyp)
            characters = process_characters(ref, hyp)
            result[f'{language}-{mode}'] = {
                'wer': score(words, 'wer', sum(len(item.split()) for item in ref)),
                'cer': score(characters, 'cer', sum(map(len, ref))),
                'word_alignments': [[a.type for a in alignment] for alignment in words.alignments],
                'character_alignments': [[a.type for a in alignment] for alignment in characters.alignments],
            }
    manual = process_words('hello rare extra fox stays near world', 'hello rare fox stays near world added')
    assert (manual.insertions, manual.deletions, manual.substitutions) == (1, 1, 0)
    empty = process_words('', 'spurious token')
    assert (empty.insertions, empty.wer) == (2, 2)
    result['empty_reference_insertions'] = empty.insertions
    return result


def telemetry_trace():
    from opentelemetry.sdk.trace import TracerProvider
    from opentelemetry.sdk.trace.export import ConsoleSpanExporter, SimpleSpanProcessor
    from opentelemetry.trace import Status, StatusCode

    sink = StringIO()
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter(out=sink)))
    tracer = provider.get_tracer('repro.rag')
    try:
        for outcome in ('ok', 'empty', 'error'):
            with tracer.start_as_current_span('qa.request', attributes={'outcome': outcome}) as root:
                with tracer.start_as_current_span('retrieve') as span:
                    sleep(0.001)
                    matches = 0 if outcome == 'empty' else 2
                    span.set_attributes({'queries': 1, 'results': matches, 'stage.status': 'ok' if matches else 'empty'})
                if not matches:
                    continue
                with tracer.start_as_current_span('rerank') as span:
                    sleep(0.001)
                    span.set_attributes({'inputs': matches, 'results': 1, 'stage.status': 'ok'})
                try:
                    with tracer.start_as_current_span('generate') as span:
                        sleep(0.001)
                        span.set_attribute('inputs', 1)
                        span.set_attribute('stage.status', 'error' if outcome == 'error' else 'ok')
                        if outcome == 'error':
                            raise RuntimeError('synthetic generation failure')
                        span.set_attribute('results', 1)
                except RuntimeError:
                    root.set_status(Status(StatusCode.ERROR))
    finally:
        provider.shutdown()
    spans = []
    decoder = json.JSONDecoder()
    remaining = sink.getvalue().lstrip()
    while remaining:
        span, end = decoder.raw_decode(remaining)
        spans.append(span)
        remaining = remaining[end:].lstrip()
    roots = [span for span in spans if span['name'] == 'qa.request']
    assert len(roots) == 3
    groups = {}
    for root in roots:
        outcome = root['attributes']['outcome']
        children = [span for span in spans if span['parent_id'] == root['context']['span_id']]
        assert all(span['context']['trace_id'] == root['context']['trace_id'] for span in children)
        expected = ['retrieve'] if outcome == 'empty' else ['retrieve', 'rerank', 'generate']
        assert [span['name'] for span in children] == expected
        groups[outcome] = {
            span['name']: {
                'status': span['status']['status_code'],
                'exception_events': sum(item['name'] == 'exception' for item in span['events']),
                'duration_us': (datetime.fromisoformat(span['end_time']) -
                                datetime.fromisoformat(span['start_time'])).total_seconds() * 1e6,
            }
            for span in children
        }
    assert groups['error']['generate']['status'] == 'ERROR'
    assert groups['error']['generate']['exception_events'] == 1
    return {'span_count': len(spans), 'trace_groups': groups}


def telemetry_metrics():
    from opentelemetry.sdk.metrics import MeterProvider
    from opentelemetry.sdk.metrics.export import InMemoryMetricReader
    from opentelemetry.sdk.metrics.view import ExplicitBucketHistogramAggregation, View

    reader = InMemoryMetricReader()
    bounds = (10, 50, 100)
    view = View(instrument_name='request.duration', aggregation=ExplicitBucketHistogramAggregation(bounds))
    provider = MeterProvider(metric_readers=[reader], views=[view])
    meter = provider.get_meter('repro')
    counter = meter.create_counter('requests')
    histogram = meter.create_histogram('request.duration', unit='ms')
    expected = {}
    try:
        for endpoint, every, normal, timeout in (('search', 10, 4, 70), ('chat', 20, 20, 140)):
            for index in range(100):
                status = 'timeout' if index % every == 0 else 'ok'
                duration = timeout if status == 'timeout' else normal + index % 10
                attributes = {'endpoint': endpoint, 'status': status}
                counter.add(1, attributes)
                histogram.record(duration, attributes)
                expected.setdefault((endpoint, status), []).append(duration)
        data = reader.get_metrics_data()
    finally:
        provider.shutdown()
    metrics = {metric.name: metric.data.data_points for resource in data.resource_metrics
               for scope in resource.scope_metrics for metric in scope.metrics}
    count_by_group = {(point.attributes['endpoint'], point.attributes['status']): point.value
                      for point in metrics['requests']}
    result = {}
    for point in metrics['request.duration']:
        assert set(point.attributes) == {'endpoint', 'status'}
        group = point.attributes['endpoint'], point.attributes['status']
        values = expected[group]
        expected_bins = Counter(bisect_left(bounds, value) for value in values)
        assert point.count == count_by_group[group] == len(values)
        assert point.sum == sum(values)
        assert list(point.bucket_counts) == [expected_bins[idx] for idx in range(len(bounds) + 1)]
        result['/'.join(group)] = {'count': point.count, 'sum_ms': point.sum, 'buckets': point.bucket_counts}
    assert sum(count_by_group.values()) == 200
    assert sum(value for (_, status), value in count_by_group.items() if status == 'timeout') == 15
    return {'requests': 200, 'timeouts': 15, 'groups': result}


LABS = {
    'lab-build-gradient-accumulation': (gradient_accumulation, ['torch', 'numpy']),
    'lab-build-ddp-uneven': (sampler_coverage, ['torch', 'numpy']),
    'lab-build-checkpoint-resume': (checkpoint_resume, ['torch', 'numpy']),
    'lab-build-bytelevel-roundtrip': (bytelevel_roundtrip, ['tokenizers']),
    'lab-build-parquet-pruning': (parquet_pruning, ['duckdb']),
    'lab-applied-jiwer-wer-cer': (word_character_errors, ['jiwer']),
    'lab-build-otel-trace': (telemetry_trace, ['opentelemetry-api', 'opentelemetry-sdk']),
    'lab-build-otel-metrics': (telemetry_metrics, ['opentelemetry-sdk']),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ids', metavar='LAB_ID', nargs='+', choices=LABS.keys())
    args = parser.parse_args()
    results = {}
    for ident in args.ids:
        reproduce, dependencies = LABS[ident]
        results[ident] = {'versions': {name: version(name) for name in dependencies}, 'observed': reproduce()}
    print(json.dumps({
        'python': platform.python_version(), 'os': platform.system(), 'cpu_arch': platform.machine(),
        'labs': results,
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
