# Research: sources/gaming/wine/dlls/d3dx10_35/d3dx10_35_main.c

Source group: `group-018650-5358090ecfe4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3dx10_35/Makefile.in`
- **Purpose**: Build definition for Wine’s `d3dx10_35.dll` module.
- **Important symbols/config**:
  - `MODULE = d3dx10_35.dll`
  - `IMPORTLIB = d3dx10_35`
  - Version metadata:
    - `VER_FILEDESCRIPTION_STR = "Wine D3DX10"`
    - `VER_PRODUCTVERSION = 9,19,949,1104`
  - `SOURCES` contains only `d3dx10_35_main.c`.
- **Dependencies**: Build-time integration with Wine’s DLL build system; runtime behavior mostly comes from exports defined in `.spec`, not this makefile.
- **Integration role**: Establishes this DLL as a thin module with minimal native code and mostly forwarded exports.
- **Risks**:
  - Very small local source surface means behavior is heavily dependent on external forwarded targets.
  - Version metadata can drift from functional behavior if forwarding map changes.
- **Study notes**:
  - Treat this as packaging/glue; real API surface is governed by `d3dx10_35.spec`.

## `sources/gaming/wine/dlls/d3dx10_35/d3dx10_35.spec`
- **Purpose**: Export table for `d3dx10_35.dll`, primarily forwarding D3DX10 APIs to other Wine D3DX DLLs.
- **Important symbols/config**:
  - Large set of `@ stdcall ...` exports.
  - Most exports forward to `d3dx10_43.*`.
  - A few forward to:
    - `d3dx10_39` (`D3DX10DisassembleEffect`, `D3DX10DisassembleShader`, `D3DX10ReflectShader`)
    - `d3dx10_37` (`D3DX10GetDriverLevel`)
  - `D3DX10CheckVersion` is listed without forward target, so it is implemented locally (in `d3dx10_35_main.c`).
- **Dependencies**:
  - Strong runtime dependency on presence/compatibility of `d3dx10_43`, plus smaller dependency on `d3dx10_39` and `d3dx10_37`.
  - ABI contract depends on exact stdcall signatures in this spec.
- **Integration role**:
  - Acts as an API-compatibility shim for legacy `d3dx10_35` consumers by reusing newer/other DLL implementations.
- **Risks**:
  - Forwarded function signature mismatch would break ABI.
  - Cross-version forwarding may hide subtle behavioral differences vs native Microsoft `d3dx10_35`.
  - Missing target DLL exports at runtime would fail calls despite this DLL loading.
- **Study notes**:
  - For behavior bugs, inspect target implementation DLLs first (`d3dx10_43`, `d3dx10_39`, `d3dx10_37`), not this module.
  - Validate non-forwarded exports separately (notably version check).

## `sources/gaming/wine/dlls/d3dx10_35/d3dx10_35_main.c`
- **Purpose**: Local C implementation for module-specific logic; currently only `D3DX10CheckVersion`.
- **Important symbols/config**:
  - `BOOL WINAPI D3DX10CheckVersion(UINT d3dsdkvers, UINT d3dxsdkvers)`
  - Returns `TRUE` only when:
    - `d3dsdkvers == D3D10_SDK_VERSION`
    - `d3dxsdkvers == 35`
  - Uses `COBJMACROS`; includes Windows base headers and `d3d10.h`.
- **Dependencies**:
  - Compile-time dependency on Direct3D 10 SDK constant `D3D10_SDK_VERSION`.
  - Runtime independent for this function (pure value check).
- **Integration role**:
  - Provides the one non-forwarded API in this module, enforcing expected SDK pairing for callers.
- **Risks**:
  - Hardcoded `35` ties behavior strictly to this DLL version; intentional but inflexible.
  - If Wine’s `D3D10_SDK_VERSION` constant diverges from expected app assumptions, compatibility checks may fail.
- **Study notes**:
  - This file is intentionally minimal; most functional investigation belongs in forwarded DLLs.
  - Useful compatibility probe: apps may call this before using wider D3DX API surface.

