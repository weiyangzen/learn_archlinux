# Research: sources/gaming/wine/dlls/d3dx9_35/Makefile.in

Source group: `group-018683-2716c3f66765`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/d3dx9_35/Makefile.in`

- **Purpose**
  - Build definition for Wine’s `d3dx9_35.dll` (Direct3D 9 helper library, SDK version 35).

- **Important symbols/configuration**
  - `EXTRADEFS = -DD3DX_SDK_VERSION=35`: compile-time SDK identity.
  - `MODULE = d3dx9_35.dll`, `IMPORTLIB = d3dx9_35`: output DLL + import lib naming.
  - `PARENTSRC = ../d3dx9_36`: code is shared/inherited from the nearby `d3dx9_36` source tree.
  - `DELAYIMPORTS = windowscodecs`: WIC loaded lazily (image/codec paths likely optional/runtime-dependent).
  - Version metadata:
    - `VER_FILEDESCRIPTION_STR = "Wine D3DX9"`
    - `VER_PRODUCTVERSION = 9,19,949,1104`
  - `SOURCES`: broad feature surface (effects, mesh, shader/preshader, texture/surface/volume, math, sprite/font/line, xfile, animation/skin).

- **Dependencies**
  - Static imports: `d3d9`, `d3dcompiler`, `dxguid`, `d3dxof`, `ole32`, `gdi32`, `user32`, `wined3d`.
  - Runtime-delayed: `windowscodecs`.

- **Integration role**
  - This module is the D3DX9 v35 compatibility layer in Wine, bridging game calls to Wine’s D3D/WIC/X-file and Windows subsystem equivalents.

- **Risks**
  - `PARENTSRC` coupling means behavior can drift if `d3dx9_36` internals change.
  - Broad import set increases ABI/runtime dependency sensitivity across graphics, COM, and UI stacks.
  - Delayed WIC import can shift failures from load-time to first codec use.

- **Study notes**
  - Prioritize reading `main.c`, `core.c`, `d3dx_helpers.c`, then `effect.c`, `shader.c`, and `texture/surface/volume` paths to map real coverage vs API surface.

---

### `sources/gaming/wine/dlls/d3dx9_35/d3dx9_35.spec`

- **Purpose**
  - Export table/ABI contract for `d3dx9_35.dll`; defines callable entry points and calling convention (`stdcall`) plus unimplemented placeholders (`stub`).

- **Important symbols/configuration**
  - Very large D3DX9 API surface exported: shader assembly/compile, effects, mesh ops, textures/volumes, math (matrix/quaternion/vector), SH/PRT, X-file loading, intersection/tessellation, utility conversion.
  - Explicit ANSI/Unicode pairs (`...A`/`...W`) are widely present.
  - `stub` markers identify intentional unimplemented functions (e.g., many UVAtlas/PRT/patch/advanced mesh ops).

- **Dependencies (implied by API surface)**
  - Ties to Direct3D device/resources, shader compiler paths, X-file handling, image loading/saving, and COM-style object creation patterns.
  - Must align with implementation objects built from the Makefile sources and imported DLL set.

- **Integration role**
  - Core compatibility boundary for Windows games: loader/runtime resolve against this export list; correctness depends on exact names/signatures/ordinal behavior.
  - Acts as a mixed-coverage API: implemented functions coexist with stubs to satisfy binary linkage while signaling missing features at runtime.

- **Risks**
  - **Functional gaps:** many `stub` exports can cause runtime `E_NOTIMPL`-style failures in games/tools that rely on advanced D3DX features.
  - **ABI fragility:** any signature/calling-convention mismatch in `.spec` is high-impact (crashes/corruption).
  - **Behavioral parity risk:** even implemented exports may differ subtly from native D3DX semantics.

- **Study notes**
  - Build an implemented-vs-stub matrix from this spec and map it to source files for coverage tracking.
  - Focus compatibility testing on high-use paths first: `D3DXCreateEffect*`, `D3DXCompileShader*`, texture load/save, mesh load (`...FromX...`), and math transforms.
  - Treat stub-heavy domains (PRT/UVAtlas/patch/tangent advanced ops) as likely regression hotspots for specific game engines.

