# Research: sources/gaming/wine/dlls/windows.storage.applicationdata/tests/Makefile.in

Source group: `group-019695-7627f19a858e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/windows.storage.applicationdata/tests/Makefile.in`

**Purpose**
- Defines the Wine test module build inputs for `windows.storage.applicationdata` tests.

**Important symbols / configuration**
- `TESTDLL = windows.storage.applicationdata.dll`
  - Binds this test to the corresponding DLL test target.
- `IMPORTS = combase`
  - Links COM/WinRT base support needed by runtime activation and interface work.
- `SOURCES = data.c`
  - Single test source file for this test DLL.

**Dependencies**
- Build-time dependency on `combase` import library.
- Runtime behavior depends on WinRT/COM infrastructure exercised in `data.c`.

**Integration role**
- Minimal test harness wiring so Wine’s test system can compile and run `data.c` against `windows.storage.applicationdata` behavior.

**Risks**
- Very narrow coverage signal at build level: only one source file, no variant configs.
- If `combase` import assumptions change, tests may fail before reaching functional assertions.

**Study notes**
- This file is purely declarative; meaningful behavior is entirely in `data.c`.


## FILE: `sources/gaming/wine/dlls/windows.storage.applicationdata/tests/data.c`

**Purpose**
- Verifies WinRT activation and basic `Windows.Storage.ApplicationData` static API behavior in Wine, including expected error paths and current unimplemented gaps.

**Important symbols / configuration**
- `check_interface_()` / `check_interface` macro:
  - Utility asserting `QueryInterface(...)=S_OK` for required interfaces.
- `test_ApplicationDataStatics()`:
  - Creates HSTRING for runtime class `Windows.Storage.ApplicationData`.
  - Calls `RoGetActivationFactory` for `IID_IActivationFactory`.
  - Validates factory supports `IUnknown`, `IInspectable`, `IAgileObject`.
  - Queries `IID_IApplicationDataStatics`.
  - Checks `get_Current(NULL)` returns `E_INVALIDARG`.
  - Marks current Wine behavior for `get_Current(&application_data)` as `todo_wine` expecting `0x80073d54` and null output.
- `START_TEST(data)`:
  - `RoInitialize(RO_INIT_MULTITHREADED)` setup.
  - Runs test function and `RoUninitialize()` teardown.

**Dependencies**
- WinRT/COM APIs: `RoInitialize`, `RoGetActivationFactory`, `IActivationFactory`, `IApplicationDataStatics`.
- String runtime: `WindowsCreateString`, `WindowsDeleteString`.
- Generated WinRT headers: `windows.foundation.h`, `windows.storage.h`.
- Wine test framework: `ok`, `todo_wine`, `win_skip`, `broken`.

**Integration role**
- Acts as conformance/compatibility guard for Wine’s `windows.storage.applicationdata` implementation.
- Encodes expected Windows-like contract checks (interface exposure, invalid-arg handling) and tracks known Wine gaps with `todo_wine`.

**Risks**
- Environment sensitivity: if runtime class is unregistered (`REGDB_E_CLASSNOTREG`), test skips and provides limited assurance.
- Reference-count assertions (`ref == 2`, `ref == 1`) can be brittle if internal ownership/ref semantics evolve.
- `todo_wine` expectation may become stale once implementation improves, requiring maintenance to avoid masking regressions.

**Study notes**
- `broken(REGDB_E_CLASSNOTREG)` indicates tolerance for differing behavior in some environments.
- The explicit HRESULT `0x80073d54` is central to current expected-not-yet-implemented path; this is a key follow-up point when implementation changes.
- Test is scoped to statics/current accessor behavior; broader `ApplicationData` functionality is not covered here.

