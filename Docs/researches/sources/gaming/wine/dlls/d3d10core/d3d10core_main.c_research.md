# Research: sources/gaming/wine/dlls/d3d10core/d3d10core_main.c

Source group: `group-018605-96be26725fbd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/d3d10core/Makefile.in`

**Purpose**
- Defines build metadata for Wine’s `d3d10core.dll` module.

**Important symbols/configuration**
- `MODULE = d3d10core.dll`: output DLL name.
- `IMPORTLIB = d3d10core`: import library identifier.
- `IMPORTS = d3d11 dxgi`: links against Wine’s `d3d11` and `dxgi` modules.
- Version metadata:
  - `VER_FILEDESCRIPTION_STR = "Wine D3D10 Core"`
  - `VER_PRODUCTVERSION = 6,0,6000,16386`
- `SOURCES = d3d10core_main.c`: single compilation unit.

**Dependencies**
- Build-time/runtime dependency on `d3d11` and `dxgi` DLLs.

**Integration role**
- Minimal wrapper module that exports D3D10 core entry points while delegating real device creation work to D3D11/DXGI-side logic.

**Risks**
- Very thin source set means behavior is concentrated in one file; missing functionality is likely surfaced directly at runtime.

**Study notes**
- Best read alongside `d3d10core.spec` (exports) and `d3d10core_main.c` (actual behavior).

---

### FILE: `sources/gaming/wine/dlls/d3d10core/d3d10core.spec`

**Purpose**
- Declares exported stdcall entry points for the DLL ABI.

**Important symbols/configuration**
- `D3D10CoreCreateDevice(ptr ptr long long ptr)`
- `D3D10CoreRegisterLayers()`

**Dependencies**
- Exported API contract used by callers expecting Windows-compatible `d3d10core` symbols.

**Integration role**
- Acts as the boundary between external consumers and Wine’s internal implementation in `d3d10core_main.c`.

**Risks**
- Any signature/behavior mismatch versus native expectations can break app compatibility.
- `D3D10CoreRegisterLayers` exists as export but is currently stubbed (`E_NOTIMPL` in C file).

**Study notes**
- Validate calling convention + parameter mapping against implementation and expected D3D10 runtime behavior.

---

### FILE: `sources/gaming/wine/dlls/d3d10core/d3d10core_main.c`

**Purpose**
- Implements exported D3D10 core functions, primarily by bridging to DXGI/D3D11 device creation.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(d3d10core)`: debug logging channel.
- Forward declaration:
  - `DXGID3D10CreateDevice(...)` (returns DXGI-backed device object).
- `D3D10CoreRegisterLayers()`: logs `TRACE`, returns `E_NOTIMPL`.
- `D3D10CoreCreateDevice(...)` flow:
  1. `LoadLibraryA("d3d11.dll")`
  2. Call `DXGID3D10CreateDevice(...)` with one requested feature level.
  3. `FreeLibrary(d3d11)`
  4. `QueryInterface` from returned `IUnknown` to `IID_ID3D10Device`
  5. Return `S_OK` or failure.

**Dependencies**
- COM/D3D headers: `d3d10.h`, `initguid.h`, `COBJMACROS`.
- Wine debug infra: `wine/debug.h`.
- Runtime dependency on `d3d11.dll` and DXGI objects (`IDXGIFactory`, `IDXGIAdapter`).

**Integration role**
- Compatibility shim: provides D3D10-facing creation API while internally relying on D3D11/DXGI infrastructure.

**Risks**
- `LoadLibraryA` result is not checked before use; if null, downstream behavior depends on `DXGID3D10CreateDevice` tolerance.
- `D3D10CoreRegisterLayers` unimplemented may affect apps/tools expecting layer registration behavior.
- On `QueryInterface` failure, code collapses error to `E_FAIL`, losing original HRESULT detail.
- Assumes returned object supports `IID_ID3D10Device`; strict dependency on cross-interface compatibility.

**Study notes**
- Key behavior to trace is ownership/lifetime around `dxgi_device` and module handle.
- Useful follow-up: inspect `DXGID3D10CreateDevice` implementation site to confirm null-module handling and feature-level negotiation semantics.

