# Edge AI Demo App System QA Lab

개인 포트폴리오 프로젝트입니다. 실제 모빌린트 제품/고객/하드웨어 데이터는 사용하지 않았습니다.

## 목적
Windows/Linux 기반 Demo App과 AI inference 시나리오를 가정하고, 성능/신뢰성/호환성/입력 검증 이슈를 테스트하는 QA 흐름을 구현했습니다.

## 포함 내용
- 합성 테스트 데이터 72건
- Windows/Linux, CPU/NPU_SDK, 3개 모델 조합 검증
- latency, confidence, prediction mismatch, thermal, invalid input 이슈 분류
- review queue 생성
- pytest 자동화 테스트
- QA report 자동 생성

## 실행
```bash
python -m pytest -q
python src/generate_report.py
```
