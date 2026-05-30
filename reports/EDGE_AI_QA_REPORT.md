# Edge AI Demo App System QA Report

This report uses synthetic data. It does not include Mobilint internal, customer, or hardware data.

## Summary
- total_cases: 72
- pass_rate: 0.778
- review_queue_size: 16
- review_reasons: {'confidence': 5, 'accuracy': 5, 'thermal_reliability': 4, 'input_validation': 2}
- avg_latency_by_backend: {'CPU': 47.21, 'NPU_SDK': 29.43}
- max_temperature_c: 71.4

## Review Queue - Sample
- MOB-QA-002 / Windows / mobilenet_v2_int8 / CPU / single_inference / confidence / prediction mismatch or low confidence
- MOB-QA-003 / Windows / mobilenet_v2_int8 / CPU / batch_inference / accuracy / prediction mismatch or low confidence
- MOB-QA-005 / Windows / mobilenet_v2_int8 / CPU / stress_loop / thermal_reliability / temperature near reliability threshold during stress scenario
- MOB-QA-009 / Windows / mobilenet_v2_int8 / NPU_SDK / batch_inference / confidence / prediction mismatch or low confidence
- MOB-QA-010 / Windows / mobilenet_v2_int8 / NPU_SDK / model_switching / accuracy / prediction mismatch or low confidence
- MOB-QA-022 / Windows / yolov5n_int8 / NPU_SDK / model_switching / accuracy / prediction mismatch or low confidence
- MOB-QA-027 / Windows / resnet18_fp16 / CPU / batch_inference / accuracy / prediction mismatch or low confidence
- MOB-QA-030 / Windows / resnet18_fp16 / CPU / invalid_input / input_validation / invalid input did not return deterministic error code
- MOB-QA-035 / Windows / resnet18_fp16 / NPU_SDK / stress_loop / thermal_reliability / temperature near reliability threshold during stress scenario
- MOB-QA-047 / Linux / mobilenet_v2_int8 / NPU_SDK / stress_loop / thermal_reliability / temperature near reliability threshold during stress scenario

## QA Interpretation
- Validate the same demo scenarios across Windows and Linux.
- Compare CPU and NPU_SDK paths to catch compatibility and performance regressions.
- Send mismatched prediction, low-confidence, latency, thermal, and invalid-input failures to a review queue.
- Document reproducible conditions so engineering teams can triage issues quickly.