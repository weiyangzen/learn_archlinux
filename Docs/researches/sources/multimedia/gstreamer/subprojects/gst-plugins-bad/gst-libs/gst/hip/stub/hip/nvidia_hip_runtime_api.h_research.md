# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/stub/hip/nvidia_hip_runtime_api.h

Source group: `group-024396-f1d9a64868b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/stub/hip/driver_types.h`
- **Purpose**: Stubbed HIP driver/runtime type surface for GStreamer HIP builds, mirroring CUDA-like HIP data structures without full vendor SDK dependency.
- **Important symbols/config**:
  - Core memory/resource types: `hipDeviceptr_t`, `hipArray_t`, `hipMipmappedArray_t`, `hipMemoryType`, `hipMemcpyKind`.
  - Texture/resource descriptors: `hipChannelFormatDesc`, `hipResourceDesc`, `HIP_RESOURCE_DESC`, `hipResourceViewDesc`, `HIP_TEXTURE_DESC`, `HIP_RESOURCE_VIEW_DESC`.
  - Copy descriptors: `hip_Memcpy2D`, `hipMemcpy3DParms`, `HIP_MEMCPY3D`.
  - Attribute enums: `hipFunction_attribute`, `hipPointer_attribute`.
  - Flags/macros: `HIP_TRSF_*`, `HIP_TRSA_OVERRIDE_FORMAT`.
- **Dependencies**: Includes `<hip/hip_runtime_api.h>` and thus relies on definitions like `hipMemoryType`; C builds also use `<stdbool.h>`.
- **Integration role**: Foundational ABI/type contract used by other stub headers and any code doing HIP memory, texture, interop, or copy setup.
- **Risks**:
  - Duplicated “hip” vs “HIP_” enum/struct families can diverge semantically.
  - ABI/layout sensitivity: field order/types must match expected HIP/CUDA-facing consumers.
  - Stub may lag upstream HIP SDK additions.
- **Study notes**:
  - Treat as compatibility shim, not behavioral implementation.
  - Track pairs (`hipResourceDesc` vs `HIP_RESOURCE_DESC`) when auditing call sites to avoid mismatched field expectations.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/stub/hip/hip_gl_interop.h`
- **Purpose**: Minimal OpenGL interop enum definition for HIP device list queries.
- **Important symbols/config**: `hipGLDeviceList` with `All`, `CurrentFrame`, `NextFrame`.
- **Dependencies**: None in-file.
- **Integration role**: Enables compilation of HIP-GL interop signatures/types without full HIP GL headers.
- **Risks**:
  - Very narrow surface; missing APIs/types likely elsewhere.
  - Value compatibility with real HIP headers must be preserved.
- **Study notes**:
  - This file is intentionally tiny; look for actual interop functions in other headers/sources.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/stub/hip/hip_runtime.h`
- **Purpose**: Aggregator header matching HIP runtime include pattern.
- **Important symbols/config**: No direct symbols; re-exports via includes.
- **Dependencies**: `<hip/texture_types.h>`, `<hip/hip_runtime_api.h>`, `<hip/driver_types.h>`.
- **Integration role**: Single include point for consumers expecting standard HIP runtime umbrella header behavior.
- **Risks**:
  - Include-order coupling; relies on dependent headers being internally consistent.
- **Study notes**:
  - Good entry point for tracing type availability in this stub tree.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/stub/hip/hip_runtime_api.h`
- **Purpose**: Major stub API-types header for runtime-visible HIP concepts: device properties, attributes, errors, memory types, stream/event handles and flags.
- **Important symbols/config**:
  - Device capability models: `hipDeviceArch_t`, `hipDeviceAttribute_t`, `hipDeviceProp_t`.
  - Versioned macro aliases: `#define hipGetDeviceProperties hipGetDevicePropertiesR0600`, similarly for `hipDeviceProp_t`, `hipChooseDevice`.
  - Error/status enum: `hipError_t` (includes CUDA-like and HIP/HSA-specific codes).
  - Runtime handles: `hipStream_t`, `hipModule_t`, `hipFunction_t`, `hipEvent_t`.
  - Interop flags: `hipGraphicsRegisterFlags`; stream/event flags macros.
- **Dependencies**: `<stdint.h>`, `<stddef.h>`, `<hip/texture_types.h>`.
- **Integration role**: Central type contract likely included across HIP-backed GStreamer elements and interoperability glue.
- **Risks**:
  - Very large enums/structs are drift-prone versus upstream HIP.
  - Binary compatibility hazard if `hipDeviceProp_t` layout mismatches expected SDK version.
  - Contains deprecated aliases; consumers may accidentally depend on legacy names/values.
- **Study notes**:
  - The `R0600` aliasing indicates API-version pinning; verify corresponding implementation side uses matching symbol names.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/stub/hip/hiprtc.h`
- **Purpose**: Minimal HIP runtime compilation (HIPRTC) type layer.
- **Important symbols/config**: `hiprtcResult` enum and opaque handle `hiprtcProgram`.
- **Dependencies**: Uses `G_BEGIN_DECLS` / `G_END_DECLS` (GLib macros), implying required prior GLib macro availability.
- **Integration role**: Allows code to reference HIPRTC statuses/program handle without full HIPRTC SDK headers.
- **Risks**:
  - If GLib declaration macros are not included before this header, compile failures are possible.
  - No HIPRTC function prototypes here; only partial surface.
- **Study notes**:
  - Useful for type-level decoupling only; functional RTC integration lives elsewhere.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/stub/hip/nvidia_hip_runtime_api.h`
- **Purpose**: NVIDIA-side compatibility helpers translating between HIP errors/types and CUDA runtime/driver errors and memcpy descriptors.
- **Important symbols/config**:
  - Error conversion helpers:
    - `hipCUDAErrorTohipError(cudaError_t)`
    - `hipCUResultTohipError(CUresult)`
    - `hipErrorToCUResult(hipError_t)`
    - `hipErrorToCudaError(hipError_t)`
  - Descriptor conversion helper: `hipMemcpy2DTocudaMemcpy2D(CUDA_MEMCPY2D&, const hip_Memcpy2D*)`.
- **Dependencies**: `<hip/hip_runtime_api.h>`, `<cuda.h>`, `<driver_types.h>`.
- **Integration role**: Key translation layer for builds/runtimes where HIP abstractions are backed by CUDA APIs.
- **Risks**:
  - Mapping completeness/accuracy risk as CUDA/HIP add new error codes.
  - `hipErrorToCudaError` contains an unreachable `return cudaErrorUnknown;` after returning `cudaErrorDeviceUninitialized` in `hipErrorInvalidContext` case, indicating minor code hygiene issue.
  - Default-fallback to unknown can mask finer error semantics.
- **Study notes**:
  - Audit this file whenever HIP/CUDA versions change; mismatch here can cause misleading diagnostics or behavior in error handling paths.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/stub/hip/texture_types.h`
- **Purpose**: Minimal texture object forward declaration for HIP.
- **Important symbols/config**: Opaque `hipTextureObject_t`.
- **Dependencies**: None beyond standard C/C++ type system.
- **Integration role**: Breaks include cycles and keeps compile surface minimal where only texture object handle type is needed.
- **Risks**:
  - Only type declaration, no related descriptor/helper APIs; misuse may happen if callers assume richer definitions.
- **Study notes**:
  - Pair with `driver_types.h` for actual texture/resource descriptor structures.

