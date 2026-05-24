# Research: sources/gaming/wine/dlls/d3dx9_28/Makefile.in

Source group: `group-018676-08d6c5bb7e70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/d3dx9_28/Makefile.in`

- **Purpose:** Build definition for Wine’s `d3dx9_28.dll` (Direct3D 9 utility library, SDK version 28 compatibility target).
- **Important symbols/config:**
  - `EXTRADEFS = -DD3DX_SDK_VERSION=28` pins compile-time SDK behavior/version macros.
  - `MODULE = d3dx9_28.dll` sets produced DLL identity.
  - `PARENTSRC = ../d3dx9_36` indicates source sharing/reuse from the newer d3dx9_36 tree.
  - `DELAYIMPORTS = windowscodecs` postpones WIC load until needed (image codec paths).
  - `VER_PRODUCTVERSION = 9,10,455,0` and description set Windows-visible version metadata.
  - `SOURCES` spans animation, effects, font/line/sprite, mesh/skin/xfile, shader/preshader, texture/surface/volume, math/util.
- **Dependencies:** Hard imports on `d3d9`, `d3dcompiler`, `dxguid`, `d3dxof`, `ole32`, `gdi32`, `user32`, `wined3d`; delayed `windowscodecs`.
- **Integration role:** Central wiring point that links many D3DX functional areas into one versioned DLL, while leveraging shared implementation from another module directory.
- **Risks:**
  - Cross-version reuse (`PARENTSRC`) can introduce subtle behavior drift from strict 28-era expectations.
  - Delay-loaded codec path can fail late at runtime rather than at process start.
  - Broad source surface increases regression coupling across unrelated subsystems.
- **Study notes:** Next useful pass is to map each source file to exported APIs and identify where `D3DX_SDK_VERSION` gates behavior.

---

### `sources/gaming/wine/dlls/d3dx9_28/d3dx9_28.spec`

- **Purpose:** ABI/export contract for `d3dx9_28.dll`; declares exported entry points, calling convention (`stdcall`), and which are unimplemented (`stub`).
- **Important symbols/config:**
  - Huge D3DX9 API surface: shader compile/assemble/preprocess, effect framework, mesh/skin/xfile, texture/surface/volume I/O, math (matrix/vector/quaternion/plane), SH lighting, intersection/tessellation utilities.
  - ANSI/Unicode pairs (`...A`/`...W`) and File/Resource/InMemory variants are extensively represented.
  - `@ stub` marks many advanced areas as placeholders (notably UV atlas, PRT, patch/tessellation helpers, some mesh/frame utilities, some resource texture loaders).
- **Dependencies (implied by exports):**
  - Shader pipeline ties to compiler/disassembly/constant-table functionality.
  - Asset loading/saving/export variants imply interaction with filesystem/resource APIs and codec/image paths.
  - Mesh/X-file/frame APIs imply dependence on `d3dxof`-backed object handling.
- **Integration role:** Defines what applications can link/call and thus determines compatibility profile; acts as the authoritative boundary between Wine internals and D3DX consumers.
- **Risks:**
  - High stub density means many games/tools may hit `E_NOTIMPL` paths despite successful linking.
  - Signature/calling-convention mismatches would be catastrophic ABI bugs (stack corruption/crashes).
  - Versioned DLL expectations are strict; even partially implemented exports can cause hard-to-debug behavior differences.
- **Study notes:**
  - Prioritize a stub inventory by subsystem (UV/PRT/patch/frame/resource-loader buckets are obvious first targets).
  - Correlate each export with implementation files from `Makefile.in` to identify missing/partial coverage.
  - Focus early testing on APIs that are exported as implemented but have many overload variants (File/Resource/InMemory and A/W families).

