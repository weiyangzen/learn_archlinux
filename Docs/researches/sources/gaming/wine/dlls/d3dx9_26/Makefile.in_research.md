# Research: sources/gaming/wine/dlls/d3dx9_26/Makefile.in

Source group: `group-018674-69f0f280f3c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3dx9_26/Makefile.in`

- **Purpose**: Build recipe for Wine’s `d3dx9_26.dll` (D3DX9 SDK v26 compatibility layer).
- **Important symbols/configuration**:
  - `EXTRADEFS = -DD3DX_SDK_VERSION=26`: compile-time SDK version gate.
  - `MODULE = d3dx9_26.dll`: output DLL identity.
  - `PARENTSRC = ../d3dx9_36`: source-sharing/inheritance from the newer `d3dx9_36` tree.
  - `DELAYIMPORTS = windowscodecs`: WIC loaded lazily at runtime, not hard-linked at process start.
  - Version metadata: `VER_FILEDESCRIPTION_STR`, `VER_PRODUCTVERSION`.
  - `SOURCES` spans animation/effect/font/mesh/math/shader/texture/xfile/etc., indicating broad D3DX surface area.
- **Dependencies**:
  - Direct imports: `d3d9`, `d3dcompiler`, `dxguid`, `d3dxof`, `ole32`, `gdi32`, `user32`, `wined3d`.
  - Delayed: `windowscodecs`.
- **Integration role**:
  - Acts as one of Wine’s versioned D3DX9 DLLs, likely coexisting with other `d3dx9_xx` variants to satisfy app-specific SDK binding expectations.
  - Bridges higher-level D3DX helper APIs to core Direct3D/WineD3D and system services.
- **Risks**:
  - `PARENTSRC` coupling can introduce version-drift bugs if v26 semantics differ from shared v36 code.
  - Delay-load path for WIC can create runtime-only failures (missing codec behaviors appear late).
  - Large API surface increases regression risk across math/mesh/shader/texture paths.
- **Study notes**:
  - Next focus files for behavior mapping: `main.c`, `shader.c`, `effect.c`, `texture.c`, `mesh.c`.
  - Verify where `D3DX_SDK_VERSION` is consumed to understand v26/v36 divergence handling.

## `sources/gaming/wine/dlls/d3dx9_26/d3dx9_26.spec`

- **Purpose**: Export table contract for `d3dx9_26.dll`; defines callable API names, calling convention (`stdcall`), and stubbed/unimplemented entries.
- **Important symbols/configuration**:
  - Massive D3DX9 API coverage across shader compile/assembly, effects, geometry/mesh, texture/surface/volume I/O, math/quaternion/matrix, SH lighting, and X-file loading.
  - `@ stub ...` marks explicitly unimplemented functions (ABI present, behavior absent/placeholder).
  - A/W variants (`...A`/`...W`) are broadly exposed, reflecting ANSI/Unicode Win32 compatibility expectations.
- **Dependencies (implied by API families)**:
  - Shader/effect paths imply `d3dcompiler` and D3D runtime interaction.
  - Resource/file/image APIs imply OLE/WIC/system resource loading paths.
  - X-file and mesh hierarchy functions imply integration with `d3dxof` and internal mesh/animation modules.
- **Integration role**:
  - Primary ABI boundary consumed by Windows games/apps expecting exact `d3dx9_26` exports.
  - Spec completeness matters as much as implementation: missing export vs stub are different compatibility outcomes.
- **Risks**:
  - High count of `stub` exports can cause runtime feature gaps despite successful dynamic linking.
  - Signature accuracy is critical; spec mismatch can cause stack/call corruption with `stdcall`.
  - Behavior parity risk across similar functions (`FromFile`, `FromResource`, `InMemory`, `Ex`) due to combinatorial paths.
- **Study notes**:
  - Build a “stub inventory” by feature area to quantify practical compatibility gaps.
  - Correlate spec entries with source implementations to find silent no-op/partial implementations.
  - Prioritize high-impact paths for games: texture loading, effect compilation, mesh load/hierarchy, and shader profile helpers.

