# Sample Bug Report

**Title:** Invalid image input returns non-deterministic result instead of validation error.

**Environment:** Windows, Demo App v0.1, NPU_SDK path, yolov5n_int8.

**Steps to Reproduce:**
1. Start the demo app.
2. Load an invalid image file.
3. Run inference.

**Expected Result:** A deterministic input_validation_error is returned.

**Actual Result:** App returns inconsistent prediction output or empty response.

**Impact:** Customer issue triage becomes difficult because error behavior is not reproducible.

**Suggested Next Step:** Add input schema validation and log exact input error reason before inference.
