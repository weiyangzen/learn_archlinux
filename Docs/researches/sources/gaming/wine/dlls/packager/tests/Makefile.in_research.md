# Research: sources/gaming/wine/dlls/packager/tests/Makefile.in

Source group: `group-019324-65d0afc4e817`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/packager/tests/Makefile.in`
- **Purpose:** Declares the Wine test module for `packager.dll`.
- **Important configuration:**
  - `TESTDLL = packager.dll` ties this test to the packager component.
  - `IMPORTS = ole32` links COM/OLE runtime needed by the test.
  - `SOURCES = oleobj.c` includes a single test source file.
- **Dependencies:** `ole32` (COM activation and OLE object APIs).
- **Integration role:** Build-system entrypoint that ensures `oleobj.c` runs in the packager test suite.
- **Risks:** Minimal; if imports/sources drift from implementation needs, tests may fail to link or miss coverage.
- **Study notes:** This file indicates the scope is intentionally narrow: one focused behavioral test around OLE packaging.

### `sources/gaming/wine/dlls/packager/tests/oleobj.c`
- **Purpose:** Regression/behavior test for Packager OLE object loading from `\1Ole10Native` stream, including temp-file creation and cleanup behavior.
- **Important symbols/configuration:**
  - `CLSID_Package` and `CLSID_Package_Alt` are both defined; test probes modern and legacy class IDs.
  - Custom in-memory COM stubs:
    - `ole10native_stream` (`IStreamVtbl`) serves crafted binary Ole10Native data.
    - `stg` (`IStorageVtbl`) exposes only `\1Ole10Native` via `OpenStream`, returns `CLSID_Package` in `Stat`.
    - `clientsite` (`IOleClientSiteVtbl`) mostly unimplemented, used to validate `SetClientSite` tolerance.
  - Global `offs` drives stream read/seek position.
  - `test_packager()` is the core scenario; `START_TEST(oleobj)` wraps COM init/uninit.
- **Dependencies:**
  - Headers: `initguid.h`, `olectl.h`, `wine/test.h`.
  - COM/OLE APIs: `CoCreateInstance`, `IOleObject_*`, `IPersistStorage_Load`, file APIs (`CreateFileW`, `ReadFile`), temp path APIs.
- **Integration role:**
  - Validates `packager` object can load Ole10Native payload from a storage stream.
  - Checks `GetMiscStatus` compatibility (`OLEMISC_ONLYICONIC` vs XP variant).
  - Verifies temp-file lifecycle on supported systems: created with expected content, survives `Close`, then removed after object/persist release.
- **Risks/fragility:**
  - `offs` is global and not reset; repeated loads in same process could be stateful.
  - Many COM methods intentionally `ok(0)` + `E_NOTIMPL`; unexpected call paths fail hard (good for strict contract detection, brittle to implementation changes).
  - “extended” assertions are OS-behavior dependent and gated because older OS locations/behavior differ.
  - Binary stream contains undocumented fields (`??` comments), so format understanding is partial.
- **Study notes:**
  - The test implicitly documents expected Ole10Native parsing outcome: selected UTF-16 filename (`filename3.txt`) and payload `some text\n`.
  - Cleanup semantics are tied to COM object lifetime, not immediate `IOleObject_Close()`.

