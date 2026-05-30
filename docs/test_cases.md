# Test Case Outline

| Area | Example | Expected |
|---|---|---|
| Demo App Startup | Windows/Linux app start | no crash, log created |
| Single Inference | model inference | predicted label and confidence returned |
| Batch Inference | repeated run | no memory/thermal abnormality |
| Model Switching | switch model | no stale model result |
| Invalid Input | corrupted/empty input | deterministic error code |
| Compatibility | CPU vs NPU_SDK | results remain consistent |
