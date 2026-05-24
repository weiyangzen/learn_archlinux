# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/stub/cudaD3D11.h

Source group: `group-024384-d0bb5dbd6feb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/stub/cuda.h`

- **Purpose**: Local CUDA Driver API stub header used by GStreamer CUDA library code to compile without depending on NVIDIA’s full CUDA SDK headers.
- **Important symbols/configuration**:
  - Opaque handle typedefs (`CUcontext`, `CUstream`, `CUarray`, `CUmodule`, etc.) mapped to GLib pointer/integer types.
  - Core enums for result codes, memory types, device attributes, stream/event flags, IPC/memory-pool/external-memory/semaphore types.
  - Struct mirrors for transfer/resource descriptors (`CUDA_MEMCPY2D`, `CUDA_RESOURCE_DESC`, `CUDA_TEXTURE_DESC`, external memory/semaphore param structs, mempool props).
  - `CUDA_VERSION 10000` hardcoded.
  - ABI/version alias macros mapping unsuffixed APIs to `_v2` symbols (e.g., `cuMemAlloc -> cuMemAlloc_v2`), plus platform `CUDAAPI` calling convention.
- **Dependencies**: `glib.h` only; relies on GLib scalar types (`guint`, `gsize`, `gpointer`, etc.).
- **Integration role**: Defines the CUDA type universe expected by gst-cuda components and dynamic-loader code; lets project code compile against stable symbol/type names independent of SDK availability.
- **Risks**:
  - **ABI drift**: stub enums/struct layouts can diverge from newer CUDA headers.
  - **Version skew**: `CUDA_VERSION` fixed to 10.0-era value may affect feature gating assumptions.
  - **Partial coverage**: only subset of CUDA API types/constants appears present; missing symbols may surface when adding features.
  - **Cross-platform fragility** in external handle structs/unions if SDK definitions change.
- **Study notes**:
  - Compare this stub against target CUDA versions when debugging mysterious runtime failures.
  - Audit all `_v2` macro remaps before introducing new API calls.
  - Treat this file as compatibility contract for all other gst-cuda stubbed headers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/stub/cudaD3D11.h`

- **Purpose**: Minimal CUDA-D3D11 interop stub.
- **Important symbols/configuration**: `CUd3d11DeviceList` enum (`ALL`, `CURRENT_FRAME`, `NEXT_FRAME`).
- **Dependencies**: `glib.h` + GLib C linkage helpers.
- **Integration role**: Supplies required enum type for code paths that reference CUDA Direct3D11 device selection semantics.
- **Risks**:
  - Extremely narrow surface; any additional D3D11 interop usage will require stub expansion.
  - Numeric enum values must remain CUDA-compatible.
- **Study notes**: Keep synchronized with any code that consumes D3D11 interop APIs in gst-cuda.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/stub/cudaEGL.h`

- **Purpose**: CUDA-EGL interop stub definitions for EGL frame representation.
- **Important symbols/configuration**:
  - Includes `cuda.h` (inherits core stub types).
  - Guard against `CUDA_FORCE_API_VERSION` usage (explicit compile-time error).
  - Defines `CU_EGL_MAX_PLANES`, `CUeglFrameType`, `CUeglColorFormat` (minimal values), and `CUeglFrame` struct.
- **Dependencies**: Local `cuda.h`; C/C++ compatibility wrappers.
- **Integration role**: Enables compilation of CUDA/EGL frame interop logic with expected `CUeglFrame` layout and enums.
- **Risks**:
  - Color format enum is intentionally sparse (`RGBA` and `MAX` only); unsupported formats may fail at compile/integration time.
  - Frame layout correctness is critical; mismatch with real CUDA headers can break interop at runtime.
- **Study notes**:
  - Verify plane/format assumptions when adding NV12/YUV or multi-plane paths.
  - The `CUDA_FORCE_API_VERSION` prohibition suggests older version-forcing patterns were intentionally removed.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/stub/cudaGL.h`

- **Purpose**: Minimal CUDA-OpenGL interop stub.
- **Important symbols/configuration**:
  - `CUGLDeviceList` with `CU_GL_DEVICE_LIST_ALL`.
  - Macro remap `cuGLGetDevices -> cuGLGetDevices_v2`.
- **Dependencies**: `glib.h`.
- **Integration role**: Supports GL interop references and v2 symbol naming consistency with the main CUDA stub strategy.
- **Risks**:
  - Limited enum/API surface may be insufficient for expanded GL interop features.
  - Macro remap consistency must match actual dynamically loaded symbols.
- **Study notes**: If GL interop work grows, expect this header to require parity updates similar to `cuda.h`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/stub/nvrtc.h`

- **Purpose**: Minimal NVRTC (runtime CUDA compilation) stub.
- **Important symbols/configuration**:
  - Opaque `nvrtcProgram` handle.
  - `nvrtcResult` enum with only `NVRTC_SUCCESS`.
- **Dependencies**: `gst/gst.h` (not just GLib), likely to align with project-wide type/include conventions.
- **Integration role**: Allows gst-cuda code to reference NVRTC types/results without full NVRTC SDK headers.
- **Risks**:
  - Result enum is incomplete; non-success error handling cannot be expressed via stub constants.
  - Any advanced NVRTC API usage will require additional declarations.
- **Study notes**:
  - Check call sites for assumptions about detailed NVRTC error codes.
  - Good candidate for incremental extension when adding JIT compile diagnostics.

