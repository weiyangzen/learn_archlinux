# Research: sources/graphics/mesa/include/CL/cl_dx9_media_sharing_intel.h

Source group: `group-020636-49339867030b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/include/CL/cl.h`
- **Purpose**: Primary OpenCL C host API header (core types, constants, error codes, feature/version macros, and function prototypes from 1.0 through 3.1 + deprecated APIs).
- **Important symbols/config**:
  - Opaque handles: `cl_platform_id`, `cl_device_id`, `cl_context`, `cl_mem`, etc.
  - Version-gated typedefs/macros via `CL_VERSION_*` blocks.
  - Global constants: error codes (`CL_INVALID_*`, etc.), enums/bitfields (`CL_DEVICE_*`, `CL_MEM_*`, `CL_COMMAND_*`), version helpers (`CL_MAKE_VERSION`, `CL_VERSION_MAJOR/MINOR/PATCH`).
  - Prototype toggles: `CL_NO_PROTOTYPES` => `CL_NO_CORE_PROTOTYPES`.
  - Deprecated APIs still declared with deprecation suffix macros.
- **Dependencies**: `CL/cl_version.h`, `CL/cl_platform.h`; relies on calling-convention/export macros (`CL_API_ENTRY`, `CL_API_CALL`, suffix macros) defined upstream.
- **Integration role**: Contract surface between OpenCL loaders/ICDs/drivers and client code; all extension headers in this group depend on it for base types/macros.
- **Risks**:
  - ABI/compat pitfalls across versions and conditional compilation (`CL_VERSION_*`, deprecation flags).
  - `cl_bool` size warning vs kernel `bool`.
  - Mixed legacy/new queue/image APIs can cause accidental use of deprecated paths.
  - Enum aliasing by version (e.g., reused numeric slots) requires careful interpretation.
- **Study notes**:
  - Read alongside `cl_platform.h` for ABI macro semantics.
  - Track which `CL_TARGET_OPENCL_VERSION` / version defines are active in build system.

## `sources/graphics/mesa/include/CL/cl_d3d10.h`
- **Purpose**: OpenCL-D3D10 interop extension header (`cl_khr_d3d10_sharing`) plus Intel texture-format query extension.
- **Important symbols/config**:
  - Extension IDs/names/version macros.
  - D3D10-specific error codes (`CL_INVALID_D3D10_*_KHR`, acquire/release state errors).
  - Interop APIs: `clGetDeviceIDsFromD3D10KHR`, `clCreateFromD3D10*KHR`, enqueue acquire/release.
  - Prototype gating: `CL_NO_EXTENSION_PROTOTYPES`, `CL_NO_ICD_DISPATCH_EXTENSION_PROTOTYPES`, `CL_NO_NON_ICD_DISPATCH_EXTENSION_PROTOTYPES`.
- **Dependencies**: Windows `d3d10.h`, base OpenCL `cl.h`.
- **Integration role**: Enables sharing D3D10 buffers/textures with OpenCL memory objects and sync through acquire/release commands.
- **Risks**:
  - Windows/Direct3D-only portability.
  - Wrong object ownership/sync order leads to `_ALREADY_ACQUIRED` / `_NOT_ACQUIRED` failures.
  - Extension may exist only via dynamic lookup depending on loader/ICD.
- **Study notes**:
  - Confirm runtime extension string before calling.
  - Pair with platform-specific loader logic for function pointer resolution.

## `sources/graphics/mesa/include/CL/cl_d3d11.h`
- **Purpose**: OpenCL-D3D11 interop header (`cl_khr_d3d11_sharing`) and Intel D3D11 format query extension.
- **Important symbols/config**:
  - Device source/set enums (`CL_D3D11_DEVICE_KHR`, `CL_D3D11_DXGI_ADAPTER_KHR`, preferred/all device selectors).
  - Resource creation APIs from `ID3D11Buffer` / `ID3D11Texture2D/3D`.
  - Acquire/release command enums and APIs.
  - Intel format query includes `plane` parameter (multi-plane formats).
- **Dependencies**: `d3d11.h`, `cl.h`.
- **Integration role**: D3D11 compute/graphics interop path for shared GPU resources with OpenCL command-queue synchronization.
- **Risks**:
  - Interop correctness depends on explicit acquire/release discipline.
  - Driver-dependent coverage of texture formats/planes.
  - Conditional prototypes can hide symbols at compile time if flags are set.
- **Study notes**:
  - Compare with D3D10 header for API shape; main differences are version tags and plane-aware format query.

## `sources/graphics/mesa/include/CL/cl_dx9_media_sharing.h`
- **Purpose**: DX9 media interop extensions: Khronos `cl_khr_dx9_media_sharing`, Intel `cl_intel_dx9_media_sharing`, and Intel format query.
- **Important symbols/config**:
  - Adapter type/set enums for D3D9/D3D9Ex/DXVA.
  - Optional Win32 struct `cl_dx9_surface_info_khr` (`IDirect3DSurface9*` + `HANDLE`).
  - APIs for device selection, surface wrapping, and acquire/release.
  - Separate KHR and INTEL constant spaces and function families.
- **Dependencies**: On Windows, `d3d9.h`; always `cl.h`.
- **Integration role**: Legacy media pipeline interop for DX9-era resources, including DXVA scenarios.
- **Risks**:
  - Highly platform/legacy-driver specific.
  - Two overlapping extension families (KHR vs Intel) increase branching and confusion risk.
  - Handle/surface lifetime and synchronization bugs are easy to introduce.
- **Study notes**:
  - Map which runtime exposes KHR vs Intel path before wiring calls.
  - Audit const-correctness differences between signatures (e.g., some Intel release prototypes use non-const `cl_mem*`).

## `sources/graphics/mesa/include/CL/cl_dx9_media_sharing_intel.h`
- **Purpose**: Compatibility shim; includes `cl_dx9_media_sharing.h` and emits compile-time migration message.
- **Important symbols/config**:
  - `#pragma message` directs consumers to include unified header directly.
- **Dependencies**: `CL/cl_dx9_media_sharing.h`.
- **Integration role**: Backward-compat include path for older codebases.
- **Risks**:
  - Build log noise from pragma message.
  - May mask needed include cleanup if left indefinitely.
- **Study notes**:
  - Prefer replacing includes with `cl_dx9_media_sharing.h` in active code.

## `sources/graphics/mesa/include/CL/cl_egl.h`
- **Purpose**: EGL interop extensions: `cl_khr_egl_image` and `cl_khr_egl_event`.
- **Important symbols/config**:
  - Opaque EGL handle typedefs: `CLeglImageKHR`, `CLeglDisplayKHR`, `CLeglSyncKHR`.
  - APIs: `clCreateFromEGLImageKHR`, acquire/release EGL objects, `clCreateEventFromEGLSyncKHR`.
  - Command/error enums for EGL object/event flow.
  - Same extension prototype gating macros as other extension headers.
- **Dependencies**: `cl.h` (no direct EGL header include here; EGL handles treated as opaque pointers).
- **Integration role**: Cross-API synchronization and image sharing between EGL-based graphics stacks and OpenCL.
- **Risks**:
  - Opaque `void*` handles reduce compile-time type safety.
  - Incorrect ownership/sync of EGL objects can deadlock or return resource-not-acquired errors.
  - Requires runtime extension support checks.
- **Study notes**:
  - Verify how platform code obtains/validates EGL handles before passing into OpenCL.
  - Review event/sync ordering with command queue and external EGL fence lifecycle.

