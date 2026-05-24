# Research: sources/gaming/wine/dlls/windows.storage/tests/Makefile.in

Source group: `group-019696-ccefe134f090`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/windows.storage/tests/Makefile.in`
### Purpose
Build wiring for the `windows.storage` Wine test module.

### Important symbols/configuration
- `TESTDLL = windows.storage.dll`: attaches this test to the `windows.storage` test target.
- `IMPORTS = combase`: links COM base support needed by WinRT/COM activation paths.
- `SOURCES = storage.c`: single test source file in this unit.

### Dependencies
- Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES`).
- `combase` import indicates runtime reliance on COM/WinRT activation plumbing.

### Integration role
- Registers and compiles the storage runtime-class tests into Wine’s DLL test suite for `windows.storage`.

### Risks
- Very small surface here; main risk is missing/incorrect import list if `storage.c` grows new runtime dependencies.

### Study notes
- Use this file to quickly confirm test scope and linkage expectations before debugging build/runtime test failures.

---

## FILE: `sources/gaming/wine/dlls/windows.storage/tests/storage.c`
### Purpose
WinRT conformance test for `Windows.Storage.Streams.RandomAccessStreamReference` activation and basic API/error behavior.

### Important symbols/configuration
- `check_interface_()` / `check_interface` macro:
  - Verifies `QueryInterface` support for specific IIDs.
  - Handles version-specific expected failures via `broken(...)`.
- `test_RandomAccessStreamReference()`:
  - Activates runtime class `Windows.Storage.Streams.RandomAccessStreamReference` via `RoGetActivationFactory`.
  - Checks interfaces on activation factory: `IUnknown`, `IInspectable`, optional `IAgileObject` (noted as supported after Windows 10 1607).
  - Queries `IRandomAccessStreamReferenceStatics`.
  - Calls `CreateFromStream(NULL, ...)` and asserts `E_POINTER` + null out-param.
  - Verifies release/refcount behavior (`statics` release to `1`, factory to `0`).
- `START_TEST(storage)`:
  - Initializes WinRT (`RoInitialize(RO_INIT_MULTITHREADED)`), runs test, then `RoUninitialize()`.

### Dependencies
- WinRT/COM APIs: `RoInitialize`, `RoGetActivationFactory`, `IActivationFactory`, `IInspectable`, `IAgileObject`.
- Windows Runtime type definitions from `windows.foundation.h` and `windows.storage.streams.h`.
- HSTRING lifecycle: `WindowsCreateString` / `WindowsDeleteString`.
- Wine test framework (`wine/test.h`, `ok`, `win_skip`, `broken`).

### Integration role
- Acts as a regression/compatibility gate for Wine’s `windows.storage` WinRT behavior, especially class registration, interface exposure, and parameter validation semantics.

### Risks
- Environment/version sensitivity:
  - Class may be unregistered (`REGDB_E_CLASSNOTREG`) and test skips.
  - `IAgileObject` expectation is explicitly version-gated with `broken`.
- Strict return/refcount assertions can fail on subtle implementation differences.
- `RoInitialize` strictly expects `S_OK`; pre-initialized apartment scenarios returning `S_FALSE` are not accepted here.

### Study notes
- Good anchor for expected WinRT activation semantics in Wine.
- If extending tests, mirror this pattern: runtime-class name -> activation factory -> interface matrix -> method contract/error-code checks.
- Cross-check against implementation under `dlls/windows.storage/` when diagnosing failures in class registration or interface projection.

