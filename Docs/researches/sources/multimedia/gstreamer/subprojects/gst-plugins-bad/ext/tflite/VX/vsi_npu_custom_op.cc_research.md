# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/VX/vsi_npu_custom_op.cc

Source group: `group-024342-30fc7147e4c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/VX/vsi_npu_custom_op.cc`

**Purpose**
Implements a TensorFlow Lite custom op registration for `"vsi-npu"` precompiled payloads, with lifecycle hooks (`Init`, `Free`, `Prepare`, `Eval`) and `Register_VSI_NPU_PRECOMPILED()`.

**Important symbols / behavior**
- `Init(...)`: allocates `TfLiteVsiNpuParams` + inline binary buffer, stores `length`, sets `binary` pointer, copies model blob from `buffer`.
- `Prepare(...)`: caches `node->inputs->size` and `node->outputs->size` into user data.
- `Eval(...)`: currently no-op, always returns `kTfLiteOk`.
- `Register_VSI_NPU_PRECOMPILED()`: returns static `TfLiteRegistration` bound to these callbacks.

**Dependencies**
- C runtime memory/string APIs: `malloc`, `memcpy`.
- TFLite C API types via header (`TfLiteContext`, `TfLiteNode`, `TfLiteRegistration`, `kTfLiteOk`).

**Integration role**
Acts as glue layer so TFLite can parse and carry a precompiled VSI/NPU binary payload through graph setup. Actual execution is likely elsewhere (delegate/backend), since `Eval` does nothing.

**Risks**
- Memory management bug: `Init` uses `malloc`, but `Free` uses `delete`; this is undefined behavior and can crash/corrupt heap.
- No null/length validation in `Init` (`malloc` failure, `buffer == nullptr` with nonzero `length`).
- `Prepare` writes `output_cout` (typo field name); easy to misread or mismatch with expected `output_count`.
- No execution path in `Eval`; if no delegate intercepts this op, inference silently “succeeds” without computation.

**Study notes**
- Verify where `TfLiteVsiNpuParams.binary`, `input_count`, `output_cout` are consumed.
- Check whether backend relies on `Prepare` metadata or only binary blob.
- Confirm this op is always delegated before runtime `Eval`.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/VX/vsi_npu_custom_op.h`

**Purpose**
Declares the custom op name constant, parameter struct used as `node->user_data`, and registration entrypoint.

**Important symbols / configuration**
- `kNbgCustomOp = "vsi-npu"`: custom op identifier string.
- `TfLiteVsiNpuParams`:
  - `length`: binary size.
  - `input_count`: cached input tensor count.
  - `output_cout`: cached output tensor count (spelling typo retained in API).
  - `binary`: pointer to payload bytes.
- `TfLiteRegistration* Register_VSI_NPU_PRECOMPILED(void);`

**Dependencies**
- `tensorflow/lite/c/common.h` for TFLite core C types.

**Integration role**
Defines the ABI contract between op registration code and any VSI NPU delegate/backend logic that reads `TfLiteVsiNpuParams`.

**Risks**
- Public typo `output_cout` can propagate confusion/bugs across modules.
- `extern "C"` wrapped around C++ namespace declarations is unusual; portability/ABI expectations should be validated across compilers and linkers.

**Study notes**
- Search for all references to `kNbgCustomOp` and `Register_VSI_NPU_PRECOMPILED` to map registration path.
- Confirm whether `binary` ownership/lifetime assumptions match allocation/free implementation in `.cc`.


