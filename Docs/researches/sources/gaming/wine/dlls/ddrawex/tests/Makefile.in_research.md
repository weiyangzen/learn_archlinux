# Research: sources/gaming/wine/dlls/ddrawex/tests/Makefile.in

Source group: `group-018730-78b1db960ae4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ddrawex/tests/Makefile.in`
- **Purpose**: Declares the `ddrawex.dll` Wine test module build inputs for this directory.
- **Important symbols/configuration**:
  - `TESTDLL = ddrawex.dll`: test target associates with the ddrawex component.
  - `IMPORTS = user32 gdi32`: explicit runtime dependencies for Win32 windowing/DC operations used by tests.
  - `SOURCES = ddrawex.c surface.c`: two test entry units compiled into the test DLL.
- **Dependencies**: Wine test build system conventions plus `user32`/`gdi32`.
- **Integration role**: Build glue that ensures both behavioral suites (`ddrawex` object-level tests, `surface` surface/DC tests) are included in regression runs.
- **Risks**: Minimal; incorrect `IMPORTS` or missing source listing would produce link/runtime failures rather than subtle behavior drift.
- **Study notes**: Use this file to confirm test scope quickly before diving into C files.

## `sources/gaming/wine/dlls/ddrawex/tests/ddrawex.c`
- **Purpose**: Validates core `ddrawex` factory/object behavior, especially COM lifetime semantics and a basic display-mode enumeration path.
- **Important symbols/configuration**:
  - Globals: `factory`, `pDllGetClassObject`.
  - `createDDraw()`: central helper using `IDirectDrawFactory_CreateDirectDraw(..., DDSCL_NORMAL, ...)`.
  - `get_refcount()`: AddRef/Release probe helper for current refcount.
  - `RefCountTest()`: checks refcount transitions across `IDirectDraw`, `IDirectDraw2/3/4` QI chain.
  - `test_enum_display_modes()`: asserts `EnumDisplayModes` callback path returns `S_OK`.
  - `START_TEST(ddrawex)`: dynamically loads `ddrawex.dll`, resolves `DllGetClassObject`, constructs `CLSID_DirectDrawFactory`.
- **Dependencies**:
  - Headers: `ddraw.h`, local `ddrawex.h`, COM `unknwn.h`, Wine `wine/test.h`.
  - Runtime: `ddrawex.dll` export `DllGetClassObject`; DirectDraw interface availability (IDirectDraw4 may be absent).
- **Integration role**: Serves as a low-level contract test for wrapper/factory implementation correctness and cross-interface refcount coupling.
- **Risks**:
  - Refcount tests are implementation-sensitive; comments/`win_skip` show known fragility in some environments.
  - Uses dynamic DLL loading; failures can be environmental and skip coverage silently.
  - `todo_wine` on class factory release indicates known deviation versus expected native behavior.
- **Study notes**:
  - Read this first for expected COM ownership model.
  - Pay attention to skip paths (`IDirectDraw4` unsupported, broken refcounting) to understand portability assumptions.

## `sources/gaming/wine/dlls/ddrawex/tests/ddrawex.h`
- **Purpose**: Local test-side declaration of `IDirectDrawFactory` COM contract and its CLSID/IID, used to instantiate and call factory methods.
- **Important symbols/configuration**:
  - `DEFINE_GUID(CLSID_DirectDrawFactory, ...)`
  - `DEFINE_GUID(IID_IDirectDrawFactory, ...)`
  - `DECLARE_INTERFACE_(IDirectDrawFactory, IUnknown)` with:
    - `CreateDirectDraw(...)`
    - `_DirectDrawEnumerate(...)`
  - C-interface helper macros (`IDirectDrawFactory_CreateDirectDraw`, etc.).
- **Dependencies**: COM macro infrastructure (`DEFINE_GUID`, `DECLARE_INTERFACE_`) from included Windows/Wine headers in C files.
- **Integration role**: Enables tests to compile/call factory API even if SDK headers do not expose this interface directly in the expected form.
- **Risks**:
  - Signature drift risk: if runtime `ddrawex` interface changes, this local declaration can become stale and produce misleading test failures.
  - `_DirectDrawEnumerate` naming suggests legacy/internal API surface; future compatibility may be brittle.
- **Study notes**: Treat as authoritative for this test suite’s ABI assumptions; compare against actual ddrawex implementation if failures occur.

## `sources/gaming/wine/dlls/ddrawex/tests/surface.c`
- **Purpose**: Exercises DirectDraw surface/DC behavior across interface versions (`IDirectDraw` through `IDirectDraw4`), including lock/DC state transitions and `GetSurfaceFromDC`.
- **Important symbols/configuration**:
  - Shared setup pattern: dynamic load + `DllGetClassObject` + `CLSID_DirectDrawFactory`.
  - `GetDCTest_main(...)`: matrix runner creating surfaces via DD1/DD2/DD3/DD4 and invoking scenario callback.
  - Scenario callbacks:
    - `dctest_surf`: verifies `GetDC` exclusivity and lock conflict (`DDERR_DCALREADYCREATED`, `DDERR_SURFACEBUSY`, `DDERR_NODC`).
    - `dctest_sysvidmem`: verifies system+video memory dual-cap behavior, repeated `GetDC`, lock/unlock transitions, permissive repeated `ReleaseDC`.
  - Feature tests:
    - `CapsTest`: create surface with `DDSCAPS_SYSTEMMEMORY | DDSCAPS_VIDEOMEMORY`.
    - `test_surface_from_dc3` / `test_surface_from_dc4`: `GetSurfaceFromDC` semantics, argument validation, not-found behavior, identity/private-data expectations.
  - Custom GUID `guid` for private-data propagation checks in DD4 path.
- **Dependencies**:
  - `gdi32` APIs (`CreateCompatibleDC`, `DeleteDC`) and DirectDraw COM interfaces.
  - `INITGUID` because `IID_IDirectDraw3` not provided by `dxguid.dll` in this context.
- **Integration role**: High-value compatibility regression coverage for surface wrappers and DC mapping logic in Wine’s `ddrawex`.
- **Risks**:
  - Behavior varies by backend/driver mode (`DDERR_UNSUPPORTEDMODE` skip paths reduce coverage).
  - Interface identity expectations are nuanced: DD3 path expects same pointer, DD4 path expects different wrapper identity but shared private data; easy to regress.
  - Potential typo-level hazard in skip cleanup (`IDirectDraw3_Release(dd4)` call site) suggests maintenance sensitivity.
- **Study notes**:
  - Use this file to understand expected lock/DC state machine.
  - DD3 vs DD4 `GetSurfaceFromDC` assertions encode subtle wrapper model differences; these are likely regression hotspots.

