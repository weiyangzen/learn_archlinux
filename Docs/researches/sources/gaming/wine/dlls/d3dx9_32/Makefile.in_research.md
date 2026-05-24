# Research: sources/gaming/wine/dlls/d3dx9_32/Makefile.in

Source group: `group-018680-8ee64cd7edd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/d3dx9_32/Makefile.in`

- **Purpose**: Build definition for Wine’s `d3dx9_32.dll`, a Direct3D 9 utility/runtime compatibility DLL (D3DX SDK version 32).
- **Important symbols/configuration**:
  - `EXTRADEFS = -DD3DX_SDK_VERSION=32` pins exposed SDK behavior/version macros.
  - `MODULE = d3dx9_32.dll` sets output binary identity.
  - `PARENTSRC = ../d3dx9_36` indicates code sharing/inheritance from the `d3dx9_36` source tree.
  - `DELAYIMPORTS = windowscodecs` defers WIC binding until first use.
  - `VER_PRODUCTVERSION = 9,16,843,0` and description string define version metadata.
  - `SOURCES` spans animation/effect/font/line/math/mesh/render/shader/sprite/surface/texture/volume/xfile and helpers.
- **Dependencies**:
  - Core graphics stack: `d3d9`, `d3dcompiler`, `wined3d`.
  - Support GUID/serialization/runtime: `dxguid`, `d3dxof`, `ole32`.
  - GDI/UI for text/surface paths: `gdi32`, `user32`.
- **Integration role**: Acts as the build contract binding many D3DX feature areas into one DLL and wiring imports needed by exported APIs in the `.spec`.
- **Risks**:
  - `PARENTSRC` coupling can hide version-specific behavior differences between `d3dx9_32` and `d3dx9_36`.
  - Delay-loaded `windowscodecs` may shift failures from load-time to runtime call paths.
  - Broad source list implies cross-module ABI/behavior drift risk when syncing with upstream D3DX expectations.
- **Study notes**:
  - Start mapping `SOURCES` to export groups from `d3dx9_32.spec` to identify implementation coverage.
  - Compare with sibling `d3dx9_3x` Makefiles to see version deltas and shared patterns.

## FILE: `sources/gaming/wine/dlls/d3dx9_32/d3dx9_32.spec`

- **Purpose**: Export table specification for `d3dx9_32.dll`; defines callable API surface, calling convention (`stdcall`), and stubbed/unimplemented entry points.
- **Important symbols/configuration**:
  - Massive API coverage across shader compile/assemble, effects, meshes, textures/volumes, math (matrix/quaternion/vector), SH lighting, X file loading, sprite/font/line helpers.
  - `@ stdcall ...` entries are implemented exports (or at least wired as callable symbols).
  - `@ stub ...` entries are placeholders intentionally not implemented yet.
  - ANSI/Unicode duals (`...A`/`...W`) and resource/file/memory variants show Windows API compatibility targeting.
- **Dependencies (implied by export families)**:
  - Shader paths align with `d3dcompiler`.
  - Texture/image I/O aligns with codec and D3D texture objects.
  - Mesh/X-file/animation paths align with `d3dxof` and D3D mesh interfaces.
- **Integration role**:
  - Primary ABI contract between Wine and Windows games/apps expecting D3DX9 v32.
  - Must align with function implementations in listed source modules and import libraries from `Makefile.in`.
- **Risks**:
  - High number of `stub` exports can cause runtime feature gaps in games that probe or call advanced D3DX APIs.
  - Signature correctness is critical; any mismatch in parameter types/order/calling convention breaks binary compatibility.
  - Large surface area increases regression risk when changing shared helpers (math/shader/mesh paths reused by many exports).
- **Study notes**:
  - Quantify implemented vs stubbed exports to assess practical compatibility level.
  - Prioritize commonly used runtime paths: texture loading/saving, effect creation, shader compilation, math transforms, mesh load/validation.
  - Cross-check each export family against corresponding source files (`shader.c`, `effect.c`, `mesh.c`, `texture.c`, `math.c`, `xfile.c`) for coverage and FIXME markers.

