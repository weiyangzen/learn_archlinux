# Research: sources/gaming/wine/dlls/d3dx9_36/d3dx9_private.h

Source group: `group-018685-743cad001c7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Work Item `group-018685-743cad001c7e`

### FILE: [sources/gaming/wine/dlls/d3dx9_36/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/d3dx9_36/Makefile.in)
- Purpose: Build recipe for `d3dx9_36.dll` in Wine’s D3DX9 implementation.
- Important symbols/configuration: `EXTRADEFS=-DD3DX_SDK_VERSION=36`, `MODULE`, `IMPORTLIB=d3dx9`, `IMPORTS` (D3D/compiler/system libs), `DELAYIMPORTS=windowscodecs`, version metadata, and full `SOURCES` list.
- Dependencies: Links against `d3d9`, `d3dcompiler`, `wined3d`, `dxguid`, `d3dxof`, plus Win32 libs.
- Integration role: Central module wiring; determines which translation units are compiled into the exported DLL and what runtime libraries are required.
- Risks: Link/runtime failures if import sets drift from code usage; delayed import on `windowscodecs` can defer failures to runtime paths.
- Study notes: Use this file first to map module surface area (`animation.c`, `texture.c`, `effect.c`, etc.) and dependency boundaries.

### FILE: [sources/gaming/wine/dlls/d3dx9_36/animation.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/d3dx9_36/animation.c)
- Purpose: Implements `ID3DXAnimationController` and `ID3DXKeyframedAnimationSet` COM objects plus creation APIs.
- Important symbols/configuration:  
  - `struct d3dx9_animation_controller` with capacity fields (`max_outputs/sets/tracks/events`).  
  - `D3DXCreateAnimationController(...)` constructor.  
  - `struct d3dx9_keyframed_animation_set` with metadata (`name`, `ticks_per_second`, `playback_type`, counts).  
  - `D3DXCreateKeyframedAnimationSet(...)` constructor.
- Dependencies: `d3dx9_private.h`, COM patterns (`QueryInterface/AddRef/Release`), Win32 atomics (`Interlocked*`), D3DX interfaces/types.
- Integration role: Provides ABI-visible animation object creation used by apps expecting D3DX9 animation APIs, but behavior is largely placeholder.
- Risks:  
  - Most methods are stubs (`FIXME`, `E_NOTIMPL`, `0`), so functional animation support is minimal.  
  - `D3DXCreateAnimationController` returns `D3D_OK` even when inputs are invalid (`!max_*` or `!controller`), which is suspicious and may hide caller errors.  
  - `D3DXCreateKeyframedAnimationSet` duplicates `name` but only stores raw `callback_keys` pointer (no deep copy), so caller lifetime assumptions matter.  
  - Some methods returning `UINT` return `E_NOTIMPL` constants, which can leak HRESULT-like values into size/count semantics.
- Study notes: Prioritize constructor validation semantics and pointer ownership rules before implementing stubs; compare against native D3DX behavior tests.

### FILE: [sources/gaming/wine/dlls/d3dx9_36/bcdec.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/d3dx9_36/bcdec.h)
- Purpose: Embedded third-party single-header BCn texture block decompressor (`bcdec`, v0.96).
- Important symbols/configuration:  
  - Public API macros/constants: `BCDEC_BC{1..7}_BLOCK_SIZE`, compressed-size macros.  
  - Exposed functions in Wine build: `bcdec_bc1`..`bcdec_bc5`.  
  - `BCDEC_IMPLEMENTATION` section provides full decoder implementation.  
  - `#ifdef WINE_UNUSED` gates BC6H/BC7 paths off in Wine for now.
- Dependencies: Designed as zero external runtime dependency C code; relies on primitive types and pointer arithmetic.
- Integration role: Utility decompressor for BC-compressed texture paths inside D3DX image/texture handling code.
- Risks:  
  - Heavy pointer casting/unaligned reads (`unsigned short*`, `unsigned long long*`) may be portability-sensitive on strict-alignment architectures.  
  - Endianness assumptions are implicit (little-endian block layout).  
  - Large embedded tables/bitstream logic are correctness-critical and hard to audit manually.
- Study notes: Treat as vendored code; validate via fixture-based decode tests rather than piecemeal edits. If enabling BC6H/BC7, audit `WINE_UNUSED` guard impacts and call sites first.

### FILE: [sources/gaming/wine/dlls/d3dx9_36/core.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/d3dx9_36/core.c)
- Purpose: Implements `ID3DXBuffer` COM object and `D3DXCreateBuffer`.
- Important symbols/configuration: `struct ID3DXBufferImpl`, `ID3DXBufferImpl_Vtbl`, `d3dx9_buffer_init`, `D3DXCreateBuffer`.
- Dependencies: `d3dx9_private.h`, COM ABI, Wine debug logging, heap allocation (`calloc/free`), interlocked refcount ops.
- Integration role: Fundamental buffer object used as shared output container across many D3DX APIs (shader blobs, image saves, preprocess output, etc.).
- Risks:  
  - `QueryInterface` does not validate `ppobj` null and does not clear output on failure, which can violate stricter COM expectations.  
  - Zero-size allocations depend on allocator behavior but are usually tolerated.
- Study notes: This is a stable core primitive; changes here have broad API-wide impact and should be regression-tested against multiple callers.

### FILE: [sources/gaming/wine/dlls/d3dx9_36/d3dx9_36.spec](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/d3dx9_36/d3dx9_36.spec)
- Purpose: Export specification for `d3dx9_36.dll` symbols and calling conventions.
- Important symbols/configuration: Hundreds of `@ stdcall` exports plus many `@ stub` declarations; includes animation creation exports (`D3DXCreateAnimationController`, `D3DXCreateKeyframedAnimationSet`) and broad D3DX API surface.
- Dependencies: Wine build/export system; function implementations across module source files.
- Integration role: Defines DLL ABI contract seen by Windows applications; controls which entry points resolve and whether they’re functional vs stubbed.
- Risks:  
  - `stub` exports satisfy linking but fail at runtime semantics.  
  - Signature drift between `.spec` and C implementation can cause stack/call corruption on stdcall ABI.
- Study notes: Use `.spec` as the authoritative API checklist when tracking implementation coverage and compatibility gaps.

### FILE: [sources/gaming/wine/dlls/d3dx9_36/d3dx9_private.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/d3dx9_36/d3dx9_private.h)
- Purpose: Internal shared header for D3DX9 module internals (image helpers, parameter/effect infrastructure, utility inlines).
- Important symbols/configuration:  
  - Filter helper: `d3dx9_handle_load_filter()`.  
  - Type conversion helpers: `get_bool/get_int/get_float/set_number`.  
  - Utility: `make_pow2()`, sampler-type test.  
  - Effect/parameter engine structs: `d3dx_parameter`, `d3dx_top_level_parameter`, `d3dx_shared_data`, `d3dx_param_eval`, `d3dx_preshader`, const-table structs, rb-tree store.  
  - Dirty/version tracking helpers: `next_update_version`, `is_param_dirty`.
- Dependencies: `d3dx9.h`, `d3dx_helpers.h`, Wine debug/rbtree headers, Win32 types and intrinsics (`BitScanReverse`), D3D/D3DX constants.
- Integration role: Cross-cutting contract used by many `.c` files for effect parameter storage, shader constant evaluation, image format mapping, and resource I/O helpers.
- Risks:  
  - High coupling: structural changes ripple across many compilation units.  
  - Inline conversion helpers silently coerce types; subtle behavior mismatches can propagate into shader/effect parameter results.  
  - Versioning/dirty-state logic must stay consistent with all writers to avoid stale state bugs.
- Study notes: For effect-system research, start from these structs/inlines, then trace implementations of declared functions (`d3dx_create_param_eval`, parameter store init/lookup, constant table mapping).

