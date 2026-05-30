
from __future__ import annotations
import csv
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

REQUIRED_COLUMNS = {
    'case_id','os','model','backend','scenario','latency_ms','expected_label',
    'predicted_label','top1_score','device_temp_c','power_w','expected_error','status','issue_summary'
}

LATENCY_LIMITS_MS = {
    ('mobilenet_v2_int8', 'NPU_SDK'): 35,
    ('mobilenet_v2_int8', 'CPU'): 55,
    ('yolov5n_int8', 'NPU_SDK'): 60,
    ('yolov5n_int8', 'CPU'): 80,
    ('resnet18_fp16', 'NPU_SDK'): 55,
    ('resnet18_fp16', 'CPU'): 75,
}

def load_cases(path: str | Path):
    path = Path(path)
    with path.open(newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row['latency_ms'] = float(row['latency_ms'])
        row['top1_score'] = float(row['top1_score'])
        row['device_temp_c'] = float(row['device_temp_c'])
        row['power_w'] = float(row['power_w'])
    return rows

def validate_schema(rows):
    if not rows:
        return False, ['no rows']
    missing = REQUIRED_COLUMNS - set(rows[0].keys())
    return not missing, sorted(missing)

def compatibility_matrix(rows):
    combos = {(r['os'], r['model'], r['backend']) for r in rows}
    return combos

def classify_issue(row):
    if row['scenario'] == 'invalid_input' and row['status'] != 'PASS':
        return 'input_validation'
    if row['predicted_label'] != row['expected_label'] and row['expected_label'] != 'N/A':
        return 'accuracy'
    if row['top1_score'] < 0.75 and row['expected_label'] != 'N/A':
        return 'confidence'
    if row['latency_ms'] > LATENCY_LIMITS_MS[(row['model'], row['backend'])]:
        return 'latency'
    if row['device_temp_c'] >= 68:
        return 'thermal_reliability'
    return 'none'

def build_review_queue(rows):
    queue = []
    for r in rows:
        reason = classify_issue(r)
        if r['status'] != 'PASS' or reason != 'none':
            item = dict(r)
            item['review_reason'] = reason
            queue.append(item)
    return queue

def summarize(rows):
    total = len(rows)
    passed = sum(1 for r in rows if r['status'] == 'PASS')
    review = build_review_queue(rows)
    by_reason = Counter(r['review_reason'] for r in review)
    latency_by_backend = defaultdict(list)
    for r in rows:
        latency_by_backend[r['backend']].append(r['latency_ms'])
    return {
        'total_cases': total,
        'pass_rate': round(passed / total, 3),
        'review_queue_size': len(review),
        'review_reasons': dict(by_reason),
        'avg_latency_by_backend': {k: round(mean(v), 2) for k, v in latency_by_backend.items()},
        'max_temperature_c': max(r['device_temp_c'] for r in rows),
    }
