# Research: sources/gaming/wine/dlls/directmanipulation/tests/manipulation.c

Source group: `group-018747-6235645e573e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/directmanipulation/tests/Makefile.in`

### Purpose
Build definition for the Wine conformance test DLL targeting DirectManipulation.

### Important symbols / configuration
- `TESTDLL = directmanipulation.dll`
  - Names the produced test module.
- `IMPORTS = uuid ole32`
  - Links against COM/UUID-related Wine libraries needed by the test.
- `SOURCES = manipulation.c`
  - Single test source compiled into this test DLL.

### Dependencies
- Build-time dependency on Wine test infrastructure conventions (`TESTDLL`, `IMPORTS`, `SOURCES` variables).
- Runtime COM support implied by `ole32`.

### Integration role
- Registers this test with Wine’s test build system so `manipulation.c` runs in the DirectManipulation test suite.

### Risks / observations
- Minimal build config; if future tests need more COM/Win32 APIs, missing imports could cause link/runtime issues.

### Study notes
- This file is a thin wiring layer; real behavioral coverage is entirely in `manipulation.c`.

---

## FILE: `sources/gaming/wine/dlls/directmanipulation/tests/manipulation.c`

### Purpose
Basic COM smoke test for `IDirectManipulationManager2` creation and retrieval of an `IDirectManipulationUpdateManager`.

### Important symbols / behavior
- `test_IDirectManipulationManager2()`
  - Calls `CoCreateInstance(CLSID_DirectManipulationManager, ..., IID_IDirectManipulationManager2, ...)`.
  - Skips test (`win_skip`) if object creation fails.
  - Verifies `GetUpdateManager(... IID_IDirectManipulationUpdateManager ...)` returns `S_OK`.
  - Releases obtained COM interfaces.
- `START_TEST(manipulation)`
  - Initializes COM with `CoInitialize(NULL)`, runs test, then `CoUninitialize()`.
- Uses Wine test macros:
  - `ok(...)` for assertions
  - `win_skip(...)` for optional-environment skip behavior

### Dependencies
- Headers: `windows.h`, `directmanipulation.h`, `wine/test.h`.
- COM APIs and CLSID/IID symbols from `ole32`/`uuid`.

### Integration role
- Provides conformance coverage that Wine’s DirectManipulation COM activation path and manager-to-update-manager query path are functional.

### Risks / gaps
- Very shallow coverage: only success path checked; no negative/error-path validation.
- No null/invalid argument tests for `GetUpdateManager`.
- No deeper behavioral checks on `IDirectManipulationUpdateManager`.
- Skip message text says `"XMLView instance"`, likely stale copy/paste and potentially confusing during failures.

### Study notes
- This is an initialization-level sanity test, useful as a baseline before adding richer API-behavior tests.
- Pattern shows standard Wine COM test structure: `CoInitialize` -> create/query -> assert `S_OK` -> release/uninitialize.

