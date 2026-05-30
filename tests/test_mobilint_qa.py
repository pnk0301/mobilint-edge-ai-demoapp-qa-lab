
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from mobilint_qa import load_cases, validate_schema, compatibility_matrix, build_review_queue, summarize, classify_issue

ROOT = Path(__file__).resolve().parents[1]

def test_schema_is_valid():
    rows = load_cases(ROOT / 'data.csv')
    ok, missing = validate_schema(rows)
    assert ok, missing

def test_dataset_has_enough_cases():
    rows = load_cases(ROOT / 'data.csv')
    assert len(rows) >= 60

def test_windows_linux_coverage():
    rows = load_cases(ROOT / 'data.csv')
    oses = {r['os'] for r in rows}
    assert {'Windows', 'Linux'} <= oses

def test_backend_coverage():
    rows = load_cases(ROOT / 'data.csv')
    backends = {r['backend'] for r in rows}
    assert {'CPU', 'NPU_SDK'} <= backends

def test_model_coverage():
    rows = load_cases(ROOT / 'data.csv')
    models = {r['model'] for r in rows}
    assert {'mobilenet_v2_int8', 'yolov5n_int8', 'resnet18_fp16'} <= models

def test_compatibility_matrix_has_multiple_combinations():
    rows = load_cases(ROOT / 'data.csv')
    assert len(compatibility_matrix(rows)) >= 10

def test_review_queue_detects_issues():
    rows = load_cases(ROOT / 'data.csv')
    queue = build_review_queue(rows)
    assert len(queue) > 0
    assert all('review_reason' in q for q in queue)

def test_invalid_input_failures_are_classified():
    rows = load_cases(ROOT / 'data.csv')
    invalid_failures = [r for r in rows if r['scenario'] == 'invalid_input' and r['status'] != 'PASS']
    assert invalid_failures
    assert all(classify_issue(r) == 'input_validation' for r in invalid_failures)

def test_summary_contains_operational_metrics():
    rows = load_cases(ROOT / 'data.csv')
    summary = summarize(rows)
    assert 0 < summary['pass_rate'] <= 1
    assert summary['review_queue_size'] > 0
    assert 'avg_latency_by_backend' in summary

def test_temperature_threshold_review_exists_or_is_safe():
    rows = load_cases(ROOT / 'data.csv')
    max_temp = summarize(rows)['max_temperature_c']
    assert max_temp < 80
