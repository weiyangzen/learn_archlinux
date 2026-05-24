# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/onnx/gstonnxinference.c

Source group: `group-024296-beafce4d0829`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/onnx/README.md`
- **Purpose**: Local build guide for ONNX Runtime used by the `gstonnx` plugin, with CPU/CUDA/oneDNN variants.
- **Important config**:
  - Recommends `onnxruntime` tag `v1.16.3` (recursive clone).
  - CMake flags for shared lib, tests off, preinstalled Eigen.
  - Optional provider builds: CUDA (`onnxruntime_USE_CUDA`) and oneDNN+OpenCL (`onnxruntime_USE_DNNL`, `onnxruntime_DNNL_GPU_RUNTIME=ocl`).
- **Dependencies**: `libeigen3-dev`, optional CUDA+cuDNN, oneDNN, Khronos OpenCL SDK, distro-specific OpenCL deps (Fedora example).
- **Integration role**: Explains how to produce installable ONNX Runtime artifacts expected by Meson detection in this plugin subtree.
- **Risks**:
  - Manual install steps (`sudo make install`) may diverge from distro packaging and CI environments.
  - Version drift risk: README pins `1.16.3`, build files accept `>=1.16.1`.
- **Study notes**: Treat this as developer setup documentation, not authoritative compatibility matrix for all deployment targets.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/onnx/gstonnx.c`
- **Purpose**: Plugin entrypoint/registration unit.
- **Important symbols**:
  - `plugin_init()` registers `onnx_inference`.
  - `GST_PLUGIN_DEFINE(...)` declares plugin metadata (`name=onnx`, description, version/license/package fields).
- **Dependencies**: GStreamer plugin API and `gstonnxinference.h`.
- **Integration role**: Bridges shared object load to element factory exposure (`onnxinference`) in GStreamer registry.
- **Risks**: Minimal logic; primary risk is registration failure if element symbol is missing/mismatched.
- **Study notes**: This file is glue only; behavior lives in `gstonnxinference.c`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/onnx/gstonnxinference.c`
- **Purpose**: Core `GstBaseTransform` element that runs ONNX Runtime inference on video frames and attaches outputs as `GstTensorMeta`.
- **Important symbols/configuration**:
  - Enums: `GstOnnxOptimizationLevel`, `GstOnnxExecutionProvider` (`cpu`, `cuda`, `vsi`).
  - Properties: `model-file`, `optimization-level`, `execution-provider`.
  - Lifecycle: `start` creates ORT env/session + validates modelinfo; `stop` releases ORT/session resources.
  - Data path: `transform_ip` maps frame, converts/normalizes input tensor, calls `api->Run`, converts outputs into `GstTensor` entries.
  - Caps behavior: `transform_caps` and `set_caps` constrain format/size based on model input metadata and tensor requirements.
  - Model metadata dependency: requires `.modelinfo` sidecar and uses `gst_analytics_modelinfo_*` for tensor name/id/dims-order/scales/offsets.
- **Dependencies**:
  - GStreamer core/video/base/analytics tensor facilities.
  - ONNX Runtime C API (`onnxruntime_c_api.h`).
  - Optional execution providers via compile flags (`HAVE_CUDA`, `HAVE_VSI_NPU`).
- **Integration role**:
  - Sits between video preprocessing and downstream tensor consumers (e.g., object detectors).
  - Maintains tensor group structure in output caps so downstream elements can parse semantic tensor IDs/dim orders.
- **Risks**:
  - Runtime support mismatch: output type mapping is broad, but `transform_ip` currently only copies `FLOAT32` and `INT32` outputs.
  - `input_names[0]` is not explicitly initialized before potential error-path checks.
  - Debug log prints 4 input dims unconditionally, even if model rank < 4.
  - Model constraints are strict: only single-input models supported; missing/invalid `.modelinfo` hard-fails startup.
- **Study notes**:
  - Key design is metadata-first validation (ONNX tensor signatures must match `.modelinfo`), which is critical for downstream interoperability.
  - Input normalization is per-channel and can bypass conversion for uint8 passthrough cases.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/onnx/gstonnxinference.h`
- **Purpose**: Public type declaration header for the `onnxinference` element.
- **Important symbols**:
  - `GST_TYPE_ONNX_INFERENCE`
  - `G_DECLARE_FINAL_TYPE(GstOnnxInference, ..., GstBaseTransform)`
  - `GST_ELEMENT_REGISTER_DECLARE(onnx_inference)`
- **Dependencies**: GStreamer core/video headers.
- **Integration role**: Exposes ABI/type registration contract used by plugin loader and internal compilation units.
- **Risks**: Low; mostly standard GObject declaration surface.
- **Study notes**: Confirms element is `final` (non-subclass extension point not intended).

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/onnx/meson.build`
- **Purpose**: Build integration for `gstonnx` plugin and feature detection for ONNX Runtime/provider support.
- **Important configuration**:
  - Sources: `gstonnx.c`, `gstonnxinference.c`; header: `gstonnxinference.h`.
  - Feature gate: `get_option('onnx')`; exits early if disabled or ONNX runtime not found.
  - Dependency resolution:
    - Prefer pkg-config `dependency('libonnxruntime', version: '>= 1.16.1')`.
    - Fallback `cc.find_library('onnxruntime', has_headers: 'onnxruntime_c_api.h')` with optional include hint under sysroot.
  - Conditional compile flags:
    - `-DHAVE_CUDA` when `gstcuda_dep` found.
    - `-DHAVE_VSI_NPU` when VSINPU symbol+header checks pass.
- **Dependencies**:
  - `gstbase`, `gstvideo`, `gstanalytics`, `libm`, ONNX Runtime, optional `gstcuda`.
- **Integration role**: Controls whether ONNX plugin is built/installed and which execution-provider code paths are compiled in.
- **Risks**:
  - Build-time/provider detection can differ from runtime provider availability (especially CUDA/VSI environments).
  - Header/library probing via sysroot include hints may hide portability issues across distros/toolchains.
- **Study notes**: The Meson file is the authoritative source for compile-time capability switches, not the README.

