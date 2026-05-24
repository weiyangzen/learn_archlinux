# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/gsttfliteexternalinference.c

Source group: `group-024341-85cc3b5b7da5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/README.md`
- **Purpose:** Minimal plugin overview: these elements run TensorFlow Lite inference and attach `GstTensorMeta` to buffers for downstream tensor decoders.
- **Important symbols/configuration:** States tested against TensorFlow `r2.18`; build reference points to TensorFlow Lite CMake guide.
- **Dependencies:** TensorFlow Lite library is mandatory.
- **Integration role:** High-level contract for all TFLite elements in this directory.
- **Risks:** Very sparse operational detail; users must infer runtime constraints from source and modelinfo requirements.
- **Study notes:** Treat as entrypoint only; real behavior/config is in `gsttfliteinference.c` and delegate-specific files.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/gstml.h`
- **Purpose:** Defines ML image layout enum shared by ML/TFLite code.
- **Important symbols/configuration:** `GstMlInputImageFormat` with `HWC` (interleaved) and `CHW` (planar), marked “Since: 1.20”.
- **Dependencies:** None beyond standard C header guards.
- **Integration role:** Type-level convention for tensor/image layout mapping.
- **Risks:** This file is not referenced in the shown compilation unit; possible drift if layout assumptions evolve elsewhere.
- **Study notes:** Compare with `priv->planar` handling in `gsttfliteinference.c` for practical layout behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/gsttflite.c`
- **Purpose:** Plugin entrypoint; registers available TFLite elements.
- **Important symbols/configuration:** `plugin_init`, `GST_PLUGIN_DEFINE`; conditional registration via `EDGETPU`, `TFLITE_VSI`, `TFLITE_HAS_XNNPACK_DELEGATE`.
- **Dependencies:** Core GStreamer plugin macros + per-element headers.
- **Integration role:** Binds base CPU element plus optional delegate-backed variants into one `tflite` plugin.
- **Risks:** Uses `ret |= GST_ELEMENT_REGISTER(...)`; bitwise OR can mask strict success semantics vs logical chaining.
- **Study notes:** Feature availability is compile-time gated by Meson-generated macros.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/gsttfliteedgetpuinference.c`
- **Purpose:** `tfliteedgetpuinference` element; extends base inference with Coral EdgeTPU delegate setup.
- **Important symbols/configuration:** Class override `update_options`; stop hook frees delegate; device selection uses first result from `edgetpu_list_devices`.
- **Dependencies:** `libedgetpu/edgetpu_c.h`, base `GstTFliteInference`.
- **Integration role:** Hardware-accelerated subclass using base preprocessing/inference pipeline with delegate injection.
- **Risks:** Always picks `devices[0]` (no property for device choice/options); failure path depends on runtime hardware presence.
- **Study notes:** Lifecycle is clean: create delegate in `update_options`, free in `stop`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/gsttfliteedgetpuinference.h`
- **Purpose:** Public type declaration for EdgeTPU inference element.
- **Important symbols/configuration:** `GST_TYPE_TFLITE_EDGETPU_INFERENCE`, `G_DECLARE_FINAL_TYPE`, `GST_ELEMENT_REGISTER_DECLARE`.
- **Dependencies:** Includes `gsttfliteinference.h`.
- **Integration role:** Enables type registration and factory linkage.
- **Risks:** End-of-file comment references `__GST_TFLITE_INFERENCE_H__` instead of EdgeTPU guard name (comment typo only).
- **Study notes:** No extra API beyond type declaration.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/gsttfliteexternalinference.c`
- **Purpose:** `tfliteexternalinference` element; loads arbitrary external delegate plugin at runtime.
- **Important symbols/configuration:** Properties `delegate-library` and `delegate-options` (`GstStructure` string KV pairs); required delegate symbols `tflite_plugin_create_delegate` and `tflite_plugin_destroy_delegate`.
- **Dependencies:** `gmodule`, base TFLite element, TensorFlow delegate ABI expectations.
- **Integration role:** Most flexible delegate path; decouples accelerator backend from plugin build.
- **Risks:** Runtime module loading/symbol validation errors are common failure points; options accept only string values; typo in error text (“specifified”).
- **Study notes:** Strong cleanup discipline in `stop`/`finalize`; good reference for pluggable delegate lifecycle.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/gsttfliteexternalinference.h`
- **Purpose:** Public type declaration for external-delegate inference element.
- **Important symbols/configuration:** `GST_TYPE_TFLITE_EXTERNAL_INFERENCE`, final type declaration, registration declaration.
- **Dependencies:** Base inference header.
- **Integration role:** Header-level glue for element factory/type system.
- **Risks:** No interface for compile-time validation of delegate ABI; all checks deferred to runtime.
- **Study notes:** Keep paired with `.c` for property semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/gsttfliteinference.c`
- **Purpose:** Core `tfliteinference` element implementation: model loading, input conversion, invoke, and `GstTensorMeta` output attachment.
- **Important symbols/configuration:** Properties `model-file`, `threads`; private state includes `TfLiteModel`, `TfLiteInterpreter`, caps constraints, scale/offset arrays, tensor templates. Key hooks: `start`, `stop`, `transform_caps`, `propose_allocation`, `transform_ip`.
- **Dependencies:** GStreamer base/video/analytics tensor APIs, TensorFlow Lite C API (`c_api.h`, `c_api_experimental.h`), modelinfo metadata loader.
- **Integration role:** Base class for all delegate variants via virtual `update_options`; defines common preprocessing/caps negotiation/output tensor descriptor logic.
- **Risks:** Supports only single input tensor; input tensor type handling mainly `UINT8`/`FLOAT32`; strict dependence on `.modelinfo` for output tensor mapping; in-place path sensitive to alignment/stride/layout.
- **Study notes:** Critical path file. Pay special attention to:
  - Tensor/type/dims mapping (`convert_tensor_info`, `_guess_tensor_data_type`).
  - Modelinfo-driven IDs/dims-order/caps formation.
  - Allocation negotiation that removes `GstVideoMeta` for in-place safety.
  - Fallback behavior when input normalization metadata is missing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/gsttfliteinference.h`
- **Purpose:** Base class declaration for TFLite inference elements.
- **Important symbols/configuration:** `G_DECLARE_DERIVABLE_TYPE`; class vfunc `update_options(GstTFliteInference*, TfLiteInterpreterOptions*)`.
- **Dependencies:** GStreamer base API and TensorFlow Lite C API.
- **Integration role:** Delegation extension point used by EdgeTPU/VSI/XNNPACK/external subclasses.
- **Risks:** Single vfunc keeps extension surface narrow; non-option customizations must be done elsewhere.
- **Study notes:** Read with subclass `.c` files to understand polymorphic flow.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/gsttflitevsiinference.c`
- **Purpose:** `tflitevsiinference` element; applies VeriSilicon delegate and registers VSI custom op.
- **Important symbols/configuration:** Property `delegate-library` default `libvx_delegate.so.2`; `update_options` uses `TfLiteExternalDelegateOptionsDefault` and `TfLiteInterpreterOptionsAddCustomOp(kNbgCustomOp, ...)`.
- **Dependencies:** `tensorflow/lite/delegates/external/external_delegate.h`, `VX/vsi_npu_custom_op.h`, base class.
- **Integration role:** Accelerator-specific subclass for VSI/NPU pipelines.
- **Risks:** No explicit null-check after delegate creation before add; runtime depends on delegate lib/custom op availability and compatibility.
- **Study notes:** Compile inclusion is gated by Meson `tflite-vsi`; runtime behavior depends on delegate library path correctness.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/gsttflitevsiinference.h`
- **Purpose:** Public type declaration for VSI inference element.
- **Important symbols/configuration:** Final type and register declaration macros.
- **Dependencies:** Base inference header.
- **Integration role:** Type system exposure for factory registration.
- **Risks:** End comment references base guard name, not VSI guard (comment-level inconsistency).
- **Study notes:** No runtime logic here.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/gsttflitexnnpackinference.c`
- **Purpose:** `tflitexnnpackinference` element; enables XNNPACK CPU delegate.
- **Important symbols/configuration:** Overrides inherited `threads` property (`g_object_class_override_property`); uses `TfLiteXNNPackDelegateOptionsDefault`, sets `num_threads`.
- **Dependencies:** XNNPACK delegate header, base class.
- **Integration role:** CPU-optimized alternative to default interpreter path while reusing base processing/output logic.
- **Risks:** `update_options` returns `TRUE` even if delegate creation fails (falls back silently to non-delegate behavior).
- **Study notes:** Good example of subclass reusing existing base property contract instead of introducing new property names.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/gsttflitexnnpackinference.h`
- **Purpose:** Public type declaration for XNNPACK inference element.
- **Important symbols/configuration:** Final type/register declaration macros.
- **Dependencies:** Base inference header.
- **Integration role:** Header glue for plugin registration and type checks.
- **Risks:** File comment has typo in filename string (`gsttflitexnnpaxckinference.h`), but guard/macros are correct.
- **Study notes:** Declaration-only; behavior is fully in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/tflite/meson.build`
- **Purpose:** Build orchestration for `gsttflite` plugin and optional delegate variants.
- **Important symbols/configuration:** Source lists (`tflite_sources`, `edgetpu_sources`, `vsi_sources`, `xnnpack_sources`); compile flags (`TFLITE_HAS_BFLOAT16`, `EDGETPU`, `TFLITE_VSI`, `TFLITE_HAS_XNNPACK_DELEGATE`); options `tflite`, `tflite-edgetpu`, `tflite-vsi`, `tflite-xnnpack`.
- **Dependencies:** Finds `tensorflowlite_c`/`tensorflow-lite`, checks headers/symbols, links `gstbase`, `gstvideo`, `gstanalytics`, `gio`, `libm`, plus optional `edgetpu`.
- **Integration role:** Determines which elements are compiled and which macros gate runtime registration.
- **Risks:** VSI path is option-gated (`allowed`) without explicit symbol probing like other delegates; dependency array includes `tflite_extra_dep` as nested list (Meson usually flattens, but worth validating).
- **Study notes:** This file is the feature matrix; compile-time probes directly explain conditional code paths in `gsttflite.c` and subclasses.

