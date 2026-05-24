# Research: sources/gaming/wine/dlls/d3dx9_27/Makefile.in

Source group: `group-018675-185b38114cef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/gaming/wine/dlls/d3dx9_27/Makefile.in`

- **Purpose**: Build recipe for Wine’s `d3dx9_27.dll`, wiring this DLL to shared D3DX9 implementation sources and setting version-specific build metadata.
- **Important symbols/configuration**:
  - `EXTRADEFS = -DD3DX_SDK_VERSION=27`: compile-time SDK version gate; likely used by shared source conditionals.
  - `MODULE = d3dx9_27.dll`: target binary identity.
  - `PARENTSRC = ../d3dx9_36`: indicates this module reuses sources from the `d3dx9_36` tree rather than a fully separate codebase.
  - `VER_FILEDESCRIPTION_STR` / `VER_PRODUCTVERSION`: Windows version-resource metadata.
  - `SOURCES = ...`: broad feature coverage (animation, effect, mesh, shader, texture, xfile, etc.) for this DLL build.
- **Dependencies**:
  - Immediate imports: `d3d9`, `d3dcompiler`, `dxguid`, `d3dxof`, `ole32`, `gdi32`, `user32`, `wined3d`.
  - `DELAYIMPORTS = windowscodecs`: Windows Imaging Component linkage is deferred until needed.
- **Integration role**:
  - Acts as a versioned D3DX9 compatibility layer in Wine.
  - Shares implementation with newer sibling source base while exporting v27-facing behavior.
- **Risks**:
  - Cross-version source reuse (`PARENTSRC`) can introduce subtle behavior drift from true D3DX9_27 semantics.
  - Delay-loaded `windowscodecs` can shift failures to runtime paths instead of load-time.
  - Large source surface area raises regression risk when touching common helpers.
- **Study notes**:
  - Start by tracing how `D3DX_SDK_VERSION` is consumed in shared source.
  - Compare this Makefile with adjacent `d3dx9_xx` modules to identify version-delta mechanisms.
  - Map each source file to feature families (math, shader, mesh, image I/O) before deep dives.

## File: `sources/gaming/wine/dlls/d3dx9_27/d3dx9_27.spec`

- **Purpose**: Export table contract for `d3dx9_27.dll`; defines callable entry points, calling convention (`stdcall`), and which APIs are implemented vs stubbed.
- **Important symbols/configuration**:
  - `@ stdcall ...`: implemented exports with explicit signatures.
  - `@ stub ...`: declared but unimplemented placeholders; still part of ABI surface.
  - Coverage spans shader compile/assembly, effects, mesh ops, texture/surface/volume I/O, matrix/vector/quaternion math, SH lighting, frame hierarchy, and X-file utilities.
  - ANSI/Unicode duals (`...A`/`...W`) and file/resource/in-memory variants are consistently exposed.
- **Dependencies (implied by export families)**:
  - Shader/effect paths align with `d3dcompiler`/`d3d9`.
  - Texture/image load-save paths align with WIC and GDI-related subsystems.
  - Mesh/X-file exports align with `d3dxof` and core COM/graphics infrastructure.
- **Integration role**:
  - Defines the ABI that Windows applications bind against for D3DX9_27.
  - Works with the Makefile/imports layer: spec surface + compiled sources + linked DLL imports form compatibility behavior.
- **Risks**:
  - High stub count means runtime `E_NOTIMPL`-style gaps for real titles relying on those APIs.
  - Signature/calling-convention mismatches in `.spec` are high-impact ABI bugs.
  - Large export surface increases maintenance cost and test matrix complexity.
  - Resource/file/in-memory entry-point permutations can hide inconsistent behavior across code paths.
- **Study notes**:
  - Classify exports into implemented vs stubbed buckets to prioritize compatibility work.
  - Correlate each export family with source files from `SOURCES` list (`effect.c`, `mesh.c`, `shader.c`, `texture.c`, etc.).
  - Verify parity patterns (`A/W`, `FromFile/FromResource/FromFileInMemory`) when auditing behavior consistency.

