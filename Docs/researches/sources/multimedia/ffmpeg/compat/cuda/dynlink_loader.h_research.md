# Research: sources/multimedia/ffmpeg/compat/cuda/dynlink_loader.h

Source group: `group-023269-95e52dd3900c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/compat/cuda/cuda_runtime.h`

**Purpose**
- Provides a minimal CUDA runtime compatibility layer for FFmpeg CUDA device code, likely for non-`nvcc` compilation paths (e.g., Clang/NVPTX) where standard CUDA headers/runtime are not used directly.
- Recreates enough CUDA-like types, intrinsics, and texture access helpers to compile FFmpeg GPU kernels.

**Important symbols / configuration**
- CUDA-like qualifiers/macros: `__global__`, `__device__`, `__device_builtin__`, `__align__`, forced-inline `__inline__`.
- Utility macros: `max`, `min`, `abs`, `atomicAdd` (mapped to `__atomic_fetch_add` with seq-cst ordering).
- Vector and dimension types: `uchar2`, `ushort2`, `float2`, `int2`, `uint3`/`dim3`, `uchar4`, `ushort4`, `int4`, `float4`.
- Special register access via inline PTX asm:
  - `GET(...)` macro generates `getBlockIdx`, `getBlockDim`, `getThreadIdx`.
  - `blockIdx`, `blockDim`, `threadIdx` are macro aliases to those functions.
- Texture fetch pipeline:
  - `conv(...)` overload set generated via `TEX2D(...)` macro.
  - Template `tex2D<T>(cudaTextureObject_t, float, float)` with specializations for `float4`, `float`, `float2`.
- Math wrappers map to compiler builtins/NVVM intrinsics (`__nvvm_*`), plus helpers like `__saturatef`, `__sinf`, `__cosf`, `__expf`, `__powf`.
- Declares device-side `printf`.

**Dependencies**
- Compiler support for CUDA-style attributes and PTX inline asm syntax.
- NVVM intrinsic availability (`__nvvm_saturate_f`, `__nvvm_sin_approx_f`, etc.).
- C/C++ builtins (`__builtin_*`) and PTX backend behavior for register constraints.

**Integration role**
- Acts as a shim between FFmpeg CUDA kernels and toolchains lacking full CUDA runtime headers.
- Centralizes ABI-relevant vector types and kernel builtins used by CUDA filters/codecs in FFmpeg.

**Risks**
- Macro pollution (`max/min/abs`, `blockIdx` etc.) can conflict with other headers or stdlib symbols.
- `atomicAdd` semantics here are fixed to seq-cst and may diverge from CUDA expectations/perf characteristics.
- Inline PTX + register constraints are toolchain-sensitive; fragile across compiler/PTX version changes.
- Type conversions in texture helpers rely on bit-level interpretation (`unsigned` to `float` paths), easy to misread or break.
- `__expf` approximation uses `ex2` + constant transform; precision differs from full math library behavior.

**Study notes**
- Verify where this header is included to identify actual kernel callsites and expected type coverage.
- Compare with upstream CUDA runtime semantics only for symbols used in FFmpeg kernels (not full parity).
- If debugging GPU misbehavior, inspect PTX generated for `tex2D` and special-register access first.

---

## `sources/multimedia/ffmpeg/compat/cuda/dynlink_loader.h`

**Purpose**
- Adapts FFmpeg’s logging and dynamic-loading primitives to the `ffnvcodec` dynlink loader interface by defining expected loader/log macros, then including upstream `<ffnvcodec/dynlink_loader.h>`.

**Important symbols / configuration**
- Loader function macros:
  - `FFNV_LOAD_FUNC(path)` → `dlopen(path, RTLD_LAZY)`
  - `FFNV_SYM_FUNC(lib, sym)` → `dlsym(...)`
  - `FFNV_FREE_FUNC(lib)` → `dlclose(...)`
- Logging macros bound to FFmpeg logging:
  - `FFNV_LOG_FUNC` uses `av_log(..., AV_LOG_ERROR, ...)`
  - `FFNV_DEBUG_LOG_FUNC` uses `av_log(..., AV_LOG_DEBUG, ...)`
- Includes `compat/w32dlfcn.h`, indicating cross-platform `dl*` compatibility handling.

**Dependencies**
- FFmpeg `libavutil/log.h` (`av_log`, `AV_LOG_*` levels).
- FFmpeg Windows compatibility layer for dynamic loading (`compat/w32dlfcn.h`).
- External NV codec header `<ffnvcodec/dynlink_loader.h>` expecting these macro hooks.

**Integration role**
- Thin bridge layer that lets FFmpeg consume NVIDIA codec dynamic loader logic while using FFmpeg-native platform abstraction and logging conventions.

**Risks**
- ABI/API mismatch risk if `ffnvcodec/dynlink_loader.h` changes required macro contract.
- Runtime failure paths depend on dynamic library presence/version; only discoverable at load time.
- Variadic logging macro usage assumes callsites always provide valid variadic formatting arguments.

**Study notes**
- Trace includers of this header to locate actual CUDA/NVENC/NVDEC load workflows.
- Check paired source files for error handling when `dlopen`/`dlsym` fail to assess resilience.
- Confirm expected library names/paths are defined elsewhere (not in this header).

