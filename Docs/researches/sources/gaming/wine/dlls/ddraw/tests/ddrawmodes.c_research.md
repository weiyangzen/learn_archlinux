# Research: sources/gaming/wine/dlls/ddraw/tests/ddrawmodes.c

Source group: `group-018727-ae826a67b071`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ddraw/tests/Makefile.in`
- **Purpose:** Declares the `ddraw.dll` test module build inputs for Wine’s DirectDraw test suite.
- **Important configuration:**
  - `TESTDLL = ddraw.dll`
  - `IMPORTS = ddraw user32 gdi32 ole32`
  - `SOURCES` includes focused test units (`d3d.c`, `ddraw1/2/4/7.c`, `ddrawmodes.c`, `dsurface.c`, `refcount.c`, `visual.c`).
- **Dependencies:** Links test code against DirectDraw/Direct3D runtime and Win32 UI/GDI/OLE support.
- **Integration role:** This file is the test composition boundary; it decides which behavioral contracts are validated in one test DLL.
- **Risks:** Missing/extra source entries silently change coverage; import set constrains which APIs tests can call.
- **Study notes:** Use this as the map for test scope and to locate version-specific test split (`ddraw1/2/4/7.c` vs legacy mixed tests like `d3d.c`).

## `sources/gaming/wine/dlls/ddraw/tests/d3d.c`
- **Purpose:** Legacy mixed Direct3D-on-DirectDraw conformance tests across D3D1/D3D2/D3D7 interfaces and object lifetimes.
- **Important symbols/configuration:**
  - Global fixtures: `lpDD`, `lpD3D`, `lpDDS`, `lpDDSdepth`, `lpD3DDevice`, plus D3D1-era objects.
  - Setup/teardown: `CreateDirect3D()`, `ReleaseDirect3D()`, `D3D1_createObjects()`, `D3D1_releaseObjects()`.
  - Test clusters: `LightTest`, `SceneTest`, `D3D7EnumTest`, `D3D7EnumLifetimeTest`, `TextureLoadTest`, `ViewportTest`, `SetRenderTargetTest`, `z_format_test`, `test_get_caps{1,2,7}`.
  - Dynamic import: `pDirectDrawCreateEx` via `GetProcAddress`.
- **Dependencies:** `ddraw.h`, `d3d.h`, COM (`unknwn.h`), `wine/test.h`; heavy use of `IDirectDraw*` and `IDirect3D*` APIs and Win32 windowing/surface ops.
- **Integration role:** Encodes observed Windows behavior (including quirks) as regression guards for Wine’s ddraw+d3d compatibility layer.
- **Risks:**
  - Strong driver/OS variance handled via `broken()` / `todo_wine`; expectations are intentionally non-uniform.
  - Uses global mutable state and many early returns; cleanup correctness is critical.
  - `D3D7EnumLifetimeTest` intentionally mutates returned enumeration strings (can reveal shared static buffers and fragility).
- **Study notes:** Prioritize behaviors that real games depend on (enumeration ordering, caps size acceptance, render-target semantics, palette/texture load behavior).

## `sources/gaming/wine/dlls/ddraw/tests/ddrawmodes.c`
- **Purpose:** Validates display-mode enumeration, cooperative-level semantics, and selected DirectDraw enumerate/device-identifier behaviors.
- **Important symbols/configuration:**
  - Function pointers: `pDirectDrawEnumerate{A,W,ExA,ExW}` loaded at runtime.
  - Mode collection state: `modes`, `modes_cnt`, `modes16bpp_cnt`, `refresh_rate`.
  - Core flows: `enumdisplaymodes()`, `testdisplaymodes()` (interactive), `testcooperativelevels_normal()`, `testcooperativelevels_exclusive()`.
  - Window fixtures: two windows (`hwnd`, `hwnd2`) for foreground/focus behavior checks.
- **Dependencies:** Win32 window APIs (`CreateWindowExA`, focus/foreground/system metrics), DirectDraw enumeration and mode-setting APIs.
- **Integration role:** Verifies API contracts that impact fullscreen transitions, multi-window interaction, and mode filtering logic.
- **Risks:**
  - Interactive mode can change real display settings; potentially disruptive by design.
  - Behavior differs across old Windows versions/drivers (`DDERR_UNSUPPORTED`, `DDERR_INVALIDPARAMS` splits).
  - Foreground-window assertions are timing/environment sensitive.
- **Study notes:** Separate non-interactive safety checks from disruptive mode switches; keep an eye on Unicode enumeration APIs intentionally expected as unsupported.

## `sources/gaming/wine/dlls/ddraw/tests/dsurface.c`
- **Purpose:** Broad surface-behavior testbed: creation semantics, caps normalization, palette attachment, blit validation, compressed/cubemap handling, and lock behavior.
- **Important symbols/configuration:**
  - Setup: `CreateDirectDraw()`, `ReleaseDirectDraw()`, global `lpDD`, `ddcaps`.
  - Interface-origin tests: `GetDDInterface_{1,2,4,7}` validate `GetDDInterface` identity/refcount behavior.
  - Feature groups: `CubeMapTest`, `CompressedTest`, `SizeTest`, `BltParamTest`, `PaletteTest`, `SurfaceCapsTest`, `BackBuffer*`, `CreateSurfaceBadCapsSizeTest`, `zbufferbitdepth_test`, `pixelformat_flag_test`, `partial_block_lock_test`.
  - Utility probes: `fourcc_supported()`, `test_ddsd()`, enum callbacks.
- **Dependencies:** DirectDraw 1/2/4/7 interfaces, D3D-related pixel formats/FourCC, Win32 window creation for coop-level-dependent paths.
- **Integration role:** Acts as contract coverage for many subtle DDRAW surface invariants that apps/drivers rely on.
- **Risks:**
  - High hardware dependency (vidmem support, compressed formats, z-buffer behavior, overlay support).
  - Many tests encode “Windows oddities” (flags present/absent mismatches between `DDSURFACEDESC` and `DDSURFACEDESC2`).
  - Complex attachment/flip sequences can mask refcount/cleanup bugs if altered.
- **Study notes:** Useful as a behavior catalog for porting/fixing ddraw surface code; especially caps rewriting rules and lock semantics on block-compressed formats.

## `sources/gaming/wine/dlls/ddraw/tests/refcount.c`
- **Purpose:** Verifies COM lifetime/refcount relationships among DirectDraw/Direct3D interface versions, surfaces, and palettes.
- **Important symbols/configuration:**
  - Dynamic entrypoint: `pDirectDrawCreateEx`.
  - Core tests: `test_ddraw_objects()`, `test_iface_refcnt()`, `test_d3d_ifaces()`.
  - Helper: `getRefcount()` (`AddRef` then `Release`) used as observable refcount probe.
- **Dependencies:** COM interfaces across `IDirectDraw{,2,4,7}` and `IDirect3D{,2,3,7}`, palette/surface creation APIs, coop-level setup.
- **Integration role:** Guards against regressions in interface aggregation/linkage semantics that many apps implicitly rely on.
- **Risks:**
  - Refcount expectations are implementation-specific and sometimes surprising (interface-local vs shared-object effects).
  - Contains `todo_wine` paths for unsupported/legacy QueryInterface combinations.
  - Win64 / platform differences (`E_NOINTERFACE` cases) are expected and must remain tolerated.
- **Study notes:** Treat this file as the authoritative “object graph” behavior reference for ddraw/d3d COM interactions, especially cross-version QI and ownership transfer.

