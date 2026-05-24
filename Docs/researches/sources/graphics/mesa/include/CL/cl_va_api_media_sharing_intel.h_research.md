# Research: sources/graphics/mesa/include/CL/cl_va_api_media_sharing_intel.h

Source group: `group-020638-ab0ca7651f07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/include/CL/cl_platform.h`

- Purpose: Core OpenCL platform/types header; establishes ABI macros, scalar/vector types, numeric constants, alignment behavior, and compiler/arch portability glue used by `cl.h` and extension headers.
- Important symbols/configuration: `CL_API_ENTRY`, `CL_API_CALL`, `CL_CALLBACK`; versioned API suffix/prefix macros (`CL_API_SUFFIX__VERSION_*`, deprecated variants controlled by `CL_USE_DEPRECATED_OPENCL_*_APIS`); scalar typedefs (`cl_int`, `cl_ulong`, `cl_half`, etc.); math/limits constants (`CL_FLT_MAX`, `CL_NAN`, `CL_INFINITY`); vector feature gates (`__SSE__`, `__SSE2__`, `__AVX__`, `__VEC__`); alignment/anonymous member helpers (`CL_ALIGNED`, `__CL_HAS_ANON_STRUCT__`); vector unions (`cl_float4`, `cl_int8`, etc.); `CL_PROGRAM_STRING_DEBUG_INFO`.
- Dependencies: Directly includes `CL/cl_version.h`, `<stdint.h>` or MSVC integral types, `<stddef.h>`, and optional SIMD headers (`xmmintrin.h`, `emmintrin.h`, `immintrin.h`, `altivec.h`, etc.).
- Integration role: This is the portability foundation for OpenCL C host API declarations and memory layout guarantees; every higher-level OpenCL header relies on its ABI and type definitions.
- Risks: Alignment rules are explicit but enforcement is partly compiler-dependent; Windows `CL_ALIGNED` is intentionally neutered for MSVC call-compat reasons; anonymous struct/union support varies by language mode; SIMD-specific typedef paths can diverge by compiler; there appears to be a suspicious macro case mismatch around `__cl_uchar2__` vs `__CL_UCHAR2__` gating in `cl_uchar2`.
- Study notes: Treat vector `*3` types as ABI aliases of `*4`; verify compile flags and language standard when debugging field access (`.xyzw`, `.s0123`) or packing issues.

### FILE: `sources/graphics/mesa/include/CL/cl_va_api_media_sharing_intel.h`

- Purpose: Intel OpenCL extension header for VA-API media surface interop and format-query support.
- Important symbols/configuration: Extension IDs/names (`cl_intel_va_api_media_sharing`, `cl_intel_sharing_format_query_va_api`); extension versions via `CL_MAKE_VERSION(0,0,0)`; interop error codes (`CL_INVALID_VA_API_MEDIA_SURFACE_INTEL`, etc.); interop enums (`CL_VA_API_DISPLAY_INTEL`, context/mem/image/command tokens); function typedefs and function-pointer aliases for `clGetDeviceIDsFromVA_APIMediaAdapterINTEL`, `clCreateFromVA_APIMediaSurfaceINTEL`, acquire/release enqueue ops, and format query.
- Dependencies: Requires `<va/va.h>` for `VAImageFormat`/`VASurfaceID` and `<CL/cl.h>` for core OpenCL types/macros/version suffixes.
- Integration role: Enables zero/low-copy media pipelines between VA-API decode/processing surfaces and OpenCL compute kernels, with explicit acquire/release synchronization in command queues.
- Risks: Extension availability is platform/runtime-specific; prototypes may be excluded by `CL_NO_*_PROTOTYPES` macros (caller then must load function pointers); plane handling and ownership state (`ALREADY_ACQUIRED`/`NOT_ACQUIRED`) are common correctness hazards.
- Study notes: Check extension string presence before use; prefer explicit fallback path when extension or VA display binding is absent.

### FILE: `sources/graphics/mesa/include/CL/cl_version.h`

- Purpose: Compile-time version targeting policy for OpenCL headers.
- Important symbols/configuration: `CL_TARGET_OPENCL_VERSION` validation (allowed: `100,110,120,200,210,220,300,310`), defaulting to `310`; feature macros (`CL_VERSION_1_0` … `CL_VERSION_3_1`); automatic enabling of deprecated API macros for targets at or below older versions.
- Dependencies: Standalone preprocessor logic; consumed early by `cl_platform.h`/`cl.h`.
- Integration role: Governs which API declarations and deprecation annotations are exposed across all included OpenCL headers.
- Risks: If `CL_TARGET_OPENCL_VERSION` is not set (or invalid), build silently shifts to 3.1 target after pragma message; this can expose newer APIs unintentionally or change warning behavior in strict build systems.
- Study notes: Define `CL_TARGET_OPENCL_VERSION` globally in build config to keep consistent API surface across translation units.

### FILE: `sources/graphics/mesa/include/CL/opencl.h`

- Purpose: Thin umbrella include for standard OpenCL host API surface.
- Important symbols/configuration: No new symbols; wraps inclusion of `CL/cl.h`, `CL/cl_gl.h`, and `CL/cl_ext.h` under C/C++ linkage guards.
- Dependencies: Depends on those three headers and their transitive dependencies (`cl_platform.h`, `cl_version.h`, etc.).
- Integration role: Convenience entrypoint for applications wanting core API + OpenGL sharing + extensions in one include.
- Risks: Pulls a broad API surface, which can increase macro/type namespace exposure and compile-time coupling.
- Study notes: Use this for convenience; include narrower headers directly if you need tighter dependency boundaries.

