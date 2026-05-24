# Research: sources/graphics/mesa/src/amd/addrlib/meson.build

Source group: `group-020675-44c4e04dd981`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/addrlib/meson.build`

### Purpose
Defines how AMD `addrlib` is built in Mesa as a static C++ library, including source inventory, compile-time defines, warning policy, include paths, and symbol visibility.

### Important symbols/configuration
- `files_addrlib`: Explicit source/header list for core address logic plus per-GPU-generation implementations (`gfx9`–`gfx12`, `r800` family).
- `cpp_args_addrlib`:
  - `-DADDR_FASTCALL=` disables addrlib’s fastcall macro expansion (comment says to avoid `regparm`).
  - `-DADDR_ALLOW_SIMD=1` enables SIMD-related code paths.
  - Endianness define chosen via `host_machine.endian()`:
    - little endian: `-DLITTLEENDIAN_CPU`
    - big endian: `-DBIGENDIAN_CPU`
  - Debug define gated by `with_mesa_ndebug`:
    - release-like: `-DDEBUG=0`
    - debug-like: `-DDEBUG=1`
  - Warning suppressions added conditionally via `cpp.get_supported_arguments(...)`.
- `libamdgpu_addrlib = static_library('addrlib', ...)`:
  - Uses `gnu_symbol_visibility : 'hidden'`.
  - Includes local addrlib dirs and shared Mesa include vars (`inc_amd_common`, `inc_include`, `inc_src`).

### Dependencies
- Meson objects/vars: `cpp`, `host_machine`, `with_mesa_ndebug`, `inc_amd_common`, `inc_include`, `inc_src`.
- Source layout dependencies across `inc/`, `src/core/`, and architecture-specific subtrees (`gfx9/10/11/12`, `r800`).

### Integration role
Acts as the build boundary for AMD address-library code, producing `libamdgpu_addrlib` for downstream Mesa AMD components that need GPU surface/addressing/swizzle computations.

### Risks
- Broad warning suppressions may mask real defects (uninitialized/self-assign/unused patterns).
- Forcing `ADDR_FASTCALL` empty may affect ABI/perf assumptions if upstream code expects specific calling conventions.
- Build behavior depends on global flags (`with_mesa_ndebug`, endianness), so mismatched config can change runtime behavior.

### Study notes
- Follow consumers of `libamdgpu_addrlib` in parent Meson files to map runtime entry points.
- Inspect `inc/addrinterface.h` and `src/core/addrlib*.{h,cpp}` first for public API vs internal layering.
- Compare `gfx10/11/12*SwizzlePattern.h` and `gfx*addrlib.cpp` to understand generation-specific divergence.

