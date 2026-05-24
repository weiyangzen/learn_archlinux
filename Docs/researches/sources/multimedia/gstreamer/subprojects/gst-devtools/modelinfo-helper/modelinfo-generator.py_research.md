# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/modelinfo-helper/modelinfo-generator.py

Source group: `group-023750-c479f28642e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/modelinfo-helper/README.md`
**Purpose**
- User-facing guide for converting ONNX models into GStreamer `.modelinfo` metadata files, with emphasis on tensor IDs, group IDs, dims order, and input normalization ranges.

**Important symbols/configuration**
- Documents required sections/fields: `[modelinfo]`, per-tensor sections, `version`, `group-id`, `id`, `type`, `dims`, `dir`, optional `dims-order`, input `ranges`.
- Defines normalization semantics and mapping from ONNX `Image.NominalPixelRange` to `ranges`.
- States discovery behavior for inference: `onnxinference` looks for `model.onnx.modelinfo` / `model.modelinfo`.

**Dependencies**
- Mentions `onnx` Python package install (`pip install onnx`).
- Links external Tensor ID Registry for standard IDs.

**Integration role**
- Serves as operational contract between model metadata authoring and runtime inference elements (`onnxinference`, described as compatible with `tfliteinference` format too).

**Risks / inconsistencies**
- Usage section references `./onnx_to_modelinfo.py` once, while the actual script file is `modelinfo-generator.py` (likely stale command name).
- README is ONNX-centric, while implementation also supports TFLite; may under-document TFLite flow and requirements.
- “auto look-up” and defaults are described clearly, but users may still misconfigure per-channel `ranges` formatting (`;` separated pairs).

**Study notes**
- Treat this README as format spec + operator workflow, not strict implementation truth; cross-check CLI examples against script help before automation.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/modelinfo-helper/modelinfo-generator.py`
**Purpose**
- CLI utility to generate or upgrade GStreamer `.modelinfo` files from `.onnx` or `.tflite` models.
- Supports two generation modes: default no-prompt placeholders vs interactive prompt mode.

**Important symbols/configuration**
- `MODELINFO_VERSION = "1.0"`: central format version.
- Type mapping:
- `ONNX_TO_GST_TYPE_MAP` from `onnx.TensorProto` constants.
- `TFLITE_TO_GST_TYPE_MAP` defined but not actually used in conversion path.
- Key functions:
- `generate_modelinfo(...)`: main generation orchestration.
- `get_tensor_info(...)`: extracts tensor metadata, applies prompt/no-prompt policy, reads ONNX `Image.NominalPixelRange`.
- `write_modelinfo(...)`: emits INI with `[modelinfo]` header + per-tensor sections.
- `parse_modelinfo(...)` and `upgrade_modelinfo(...)`: read and rewrite modelinfo version.
- `TFLiteTensorAdapter`: normalizes TFLite tensor-detail dicts into ONNX-like access shape/type API.
- CLI flags:
- `--prompt` interactive metadata capture.
- `--upgrade` rewrite existing modelinfo to current version.
- `-o/--output` explicit output path.

**Dependencies**
- Hard runtime dependency on at least one of `onnx` or `tensorflow`; exits if neither import succeeds.
- Uses `tf.lite.Interpreter` for TFLite introspection.
- Uses standard library: `argparse`, `pathlib`, `configparser`, `sys`.

**Integration role**
- Produces metadata consumed by GStreamer inference elements; no direct GStreamer API call here.
- Implements a bridging layer from model graph tensor schema to GStreamer tensor metadata schema.

**Risks**
- No-prompt mode intentionally writes placeholders (`PLACEHOLDER-*`) despite “auto-generated values” wording in logs/help; easy for users to assume file is production-ready.
- Output `group-id` is global in `[modelinfo]`; `group_id` parameter in `get_tensor_info` is unused, which may confuse maintainers expecting per-output handling there.
- `configparser` lowercases option keys; current keys are lowercase/hyphenated so mostly safe, but future case-sensitive fields would be at risk.
- TFLite dtype mapping path relies on `get_tflite_dtype_string`; `TFLITE_TO_GST_TYPE_MAP` duplication increases drift risk.
- ONNX input filtering skips graph initializers via linear search each tensor (`any(...)`), acceptable for small graphs but not optimal.
- Upgrade logic only supports same-major upgrades and currently has no transformation for `1.0` schema evolution.

**Study notes**
- Primary control flow to learn first: `main -> generate_modelinfo -> get_tensor_info -> write_modelinfo`.
- For behavior validation, test matrix should include:
- ONNX with and without `Image.NominalPixelRange`.
- TFLite with dynamic shapes (`shape_signature` negative dims).
- `--prompt` vs default no-prompt output differences.
- `--upgrade` idempotence when already at `1.0`.

