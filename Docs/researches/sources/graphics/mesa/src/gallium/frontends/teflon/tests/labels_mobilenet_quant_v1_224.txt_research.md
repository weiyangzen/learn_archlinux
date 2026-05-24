# Research: sources/graphics/mesa/src/gallium/frontends/teflon/tests/labels_mobilenet_quant_v1_224.txt

Source group: `group-021210-a2443aa4f40a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/frontends/teflon/tests/classification.py`

**Purpose**
- CLI test/demo runner for TFLite image classification (`label_image` style).
- Loads a `.tflite` model, optional external delegate, runs inference, prints top-5 labels and average invoke time.

**Important symbols/configuration**
- `load_labels(filename)`: returns stripped label lines in file order (index-aligned with model output).
- CLI args:
  - `--image`, `--model_file`, `--label_file`
  - `--input_mean`, `--input_std` (used only for float input tensors)
  - `--num_threads`
  - `--ext_delegate`, `--ext_delegate_options` (`"k:v; k2:v2"` format)
- Delegate flow:
  - Parses `ext_delegate_options` into dict.
  - Calls `tflite.load_delegate(...)`, passes as `experimental_delegates` to `tflite.Interpreter`.
- Input prep:
  - Reads model input tensor shape `[N,H,W,C]`, resizes image to `(W,H)`, casts to model input dtype.
  - Expands batch dim.
  - Applies normalization for float models only.
- Output handling:
  - Gets first output tensor, `np.squeeze`, top-5 by descending score.
  - Quantized models print `results[i] / 255.0`.

**Dependencies**
- Python stdlib: `argparse`, `time`
- Third-party: `numpy`, `PIL` (`Pillow`), `tflite_runtime.interpreter`

**Integration role**
- Acts as a lightweight functional/perf sanity test for Teflon/TFLite frontend behavior, including delegate loading path.
- Useful for validating model execution wiring rather than training/evaluation quality.

**Risks / caveats**
- Assumes first input/output tensors are the intended tensors (single-input/single-output style).
- `ext_delegate_options` parser is fragile:
  - Splits on every `:` (breaks values containing `:`).
  - No escaping/quoting support.
- Label/model mismatch is unchecked (out-of-range indexing possible if label count is wrong).
- Image preprocessing is generic; model-specific preprocessing requirements may differ.
- Timing is a simple average over 4 post-warmup invokes; not robust benchmarking.

**Study notes**
- Good reference for minimal TFLite runtime invocation pattern with optional delegates.
- Check delegate option contracts in delegate docs before relying on this parser format.
- If extending, add validation for tensor shapes/channels, label count, and richer benchmarking controls.

---

### FILE: `sources/graphics/mesa/src/gallium/frontends/teflon/tests/labels_mobilenet_quant_v1_224.txt`

**Purpose**
- Plain-text class label map for a MobileNet v1 quantized 224 model.
- One label per line; line index is the class ID used by inference output.

**Important symbols/configuration**
- Starts with `background` (class 0), followed by ImageNet-style object categories.
- Used directly by `classification.py` via list indexing (`labels[i]`).

**Dependencies**
- Consumed by inference scripts/tools that expect newline-delimited labels.
- Implicit dependency on exact model output class ordering.

**Integration role**
- Provides human-readable decoding for top-k logits/probabilities in Teflon/TFLite test runs.
- Enables quick manual verification of plausible predictions.

**Risks / caveats**
- Any ordering drift vs model training/export label order yields wrong class names.
- Duplicate/similar entries exist in canonical ImageNet label sets; consumers must treat index as authoritative.
- No metadata/version header; provenance must be tracked externally.

**Study notes**
- Treat as model artifact tightly coupled to a specific checkpoint/export.
- For reproducible tests, keep this file version-locked with the exact `.tflite` model.

