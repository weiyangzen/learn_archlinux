# Research: sources/gaming/wine/dlls/atl80/tests/atl80.manifest

Source group: `group-018483-95f9660187d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/atl80/tests/Makefile.in`
- **Purpose:** Build definition for the `atl80` Wine test DLL module.
- **Important symbols/config:**
  - `TESTDLL = atl80.dll`: test target name.
  - `IMPORTS = uuid atl80 oleaut32 ole32 advapi32 user32`: explicit runtime/link dependencies required by test code and ATL/COM path.
  - `EXTRADEFS = -D_ATL_VER=_ATL_VER_80`: forces ATL version macro to 8.0 semantics during compile.
  - `SOURCES = atl.c atl80.rc`: test logic + resource script.
- **Dependencies:** ATL runtime (`atl80`), COM/OLE libraries, Win32 user/advapi APIs, UUID support.
- **Integration role:** Hooks into Wine’s test build system to produce and run ATL 8 behavior checks.
- **Risks:** Version define mismatch or import drift could silently test wrong ATL codepath; missing import can fail load/init rather than test assertions.
- **Study notes:** Compare with sibling ATL test Makefiles (e.g., other ATL versions) to see version-specific deltas in imports/defines.

### `sources/gaming/wine/dlls/atl80/tests/atl.c`
- **Purpose:** Minimal conformance test for ATL ActiveX window class initialization/registration in ATL 8.
- **Important symbols/config:**
  - `test_ax_win()`: core test routine.
  - `AtlAxWinInit()`: expected to register ATL window classes.
  - `GetClassInfoExW(..., L"AtlAxWin80", ...)` and `L"AtlAxWinLic80"`: verifies both class registrations.
  - Style assertion: expects `CS_GLOBALCLASS | CS_DBLCLKS` for both classes.
  - `START_TEST(atl)`: test entry; wraps with `CoInitialize/CoUninitialize`.
- **Dependencies:** `atlbase.h`, COM init (`CoInitialize`), Win32 class APIs, Wine test framework (`ok()` assertions).
- **Integration role:** Validates that Wine’s `atl80` implementation exposes expected class names/metadata after ATL init.
- **Risks:**
  - Environment-dependent class registration state could affect determinism if prior init leaks across tests.
  - Only checks existence/style, not deeper window proc or hosting behavior.
- **Study notes:** Good anchor for expected class names and style flags for ATL 8 compatibility; pair with ATL implementation code to trace registration path.

### `sources/gaming/wine/dlls/atl80/tests/atl80.manifest`
- **Purpose:** Side-by-side assembly manifest declaring dependency on VC80 ATL runtime for the test suite.
- **Important symbols/config:**
  - Assembly identity: `Wine.atl80.Test`, version `1.0.0.0`.
  - Dependency identity: `microsoft.vc80.atl`, version `8.0.50727.42`, token `1fc8b3b9a1e18e3b`.
- **Dependencies:** Windows SxS manifest loader and ATL 8 assembly identity resolution behavior.
- **Integration role:** Ensures the test binary requests the correct ATL assembly context, matching ATL80 expectations.
- **Risks:** Hardcoded assembly version/token can be brittle if runtime packaging differs; incorrect manifest binding can cause misleading failures in ATL init tests.
- **Study notes:** Critical for understanding why ATL 8 tests may pass/fail differently from non-manifested runs.

### `sources/gaming/wine/dlls/atl80/tests/atl80.rc`
- **Purpose:** Resource script embedding the test manifest into the test DLL.
- **Important symbols/config:**
  - `1 RT_MANIFEST atl80.manifest`: binds manifest as resource ID `1`.
  - `/* @makedep: atl80.manifest */`: build dependency hint so manifest changes trigger rebuild.
- **Dependencies:** `winuser.h` resource constants; manifest file presence.
- **Integration role:** Connects manifest metadata to produced binary so SxS dependency in `atl80.manifest` is active at runtime.
- **Risks:** If manifest embedding breaks, tests may still compile but run in wrong activation context.
- **Study notes:** Small but essential glue file; explains how manifest semantics are actually applied to the test artifact.

