# Research: sources/gaming/wine/dlls/d3dx9_29/Makefile.in

Source group: `group-018677-8d78d1bce125`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3dx9_29/Makefile.in`

- **Purpose**: Build recipe for Wine’s `d3dx9_29.dll` (Direct3D 9 helper library, SDK version 29).
- **Key configuration**:
- `EXTRADEFS = -DD3DX_SDK_VERSION=29` sets version-specific compile-time behavior.
- `MODULE = d3dx9_29.dll` defines output DLL identity.
- `PARENTSRC = ../d3dx9_36` indicates source sharing/inheritance from the newer `d3dx9_36` tree.
- `IMPORTS = d3d9 d3dcompiler dxguid d3dxof ole32 gdi32 user32 wined3d` defines core link-time runtime dependencies.
- `DELAYIMPORTS = windowscodecs` defers WIC loading until needed.
- `SOURCES` spans animation, effect/shader, mesh/skin, math, texture/surface/volume, sprite/font/line/render, and `.x` file support.
- **Dependencies**: Tight coupling to D3D9/WineD3D, shader compiler stack, COM/OLE32, GDI/User32, and X-file helpers.
- **Integration role**: Versioned D3DX compatibility layer in Wine; shares implementation with other D3DX9 variants while preserving versioned DLL ABI/behavior.
- **Risks**:
- Parent-source reuse can cause version-drift bugs if `d3dx9_29` semantics differ from `d3dx9_36`.
- Delay-loaded `windowscodecs` can move failures to runtime paths.
- Export/implementation mismatch risk if `.spec` and `SOURCES` coverage diverge.
- **Study notes**: This file is the build/composition map; implementation completeness must be checked against `d3dx9_29.spec` and source modules.

## `sources/gaming/wine/dlls/d3dx9_29/d3dx9_29.spec`

- **Purpose**: Declares the exported API surface (stdcall signatures + stub markers) for `d3dx9_29.dll`.
- **Important symbols/patterns**:
- Massive D3DX9 API coverage: shader assembly/compile/preprocess, effects, meshes/skinning, textures/surfaces/volumes, matrix/quaternion/vector math, SH lighting, X-file loading.
- ANSI/Wide variants (`...A`/`...W`) and resource/file/memory loader families are explicitly mapped.
- `@ stub` entries mark ABI-present but unimplemented functions.
- Calling convention and parameter arity are fixed here; this is ABI-critical.
- **Dependencies (implied by API shape)**: D3D9 device/types, shader compiler interfaces, texture/image codecs, X-file support, and COM-style object creation patterns.
- **Integration role**: Central contract for Windows compatibility; Wine loader/build tooling uses this to generate exports expected by games/apps targeting `d3dx9_29`.
- **Risks**:
- High stub count in advanced areas (PRT, UV atlas, patch/tessellation, some resource loaders, PMesh/SPMesh) can cause runtime `E_NOTIMPL` behavior.
- Any signature/ordinal mismatch is crash-prone for native callers.
- Maintaining parity across D3DX9 versioned DLLs is error-prone when APIs are broad and overlapping.
- **Study notes**:
- Treat this as the authoritative ABI checklist.
- Prioritize auditing non-stub hot paths first (shader/effect/texture loaders/math), then map stubbed functions to likely game impact.

