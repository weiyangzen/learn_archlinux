# Research: sources/gaming/wine/dlls/windows.applicationmodel/tests/appxmanifest.xml

Source group: `group-019652-be00b27fe591`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/windows.applicationmodel/tests/Makefile.in`
- **Purpose:** Build config for WinRT-related `windows.applicationmodel` test module.
- **Important symbols/config:** `TESTDLL = windows.applicationmodel.dll`, `application_EXTRADLLFLAGS = -mconsole`, source set includes `application.c`, `application.spec`, `model.c`, `resource.rc`.
- **Dependencies:** Imports `combase`, `advapi32`, `shlwapi` for COM/WinRT, registry, and path utilities.
- **Integration role:** Wires both test entrypoints (`application` and `model`) plus resources/spec export into Wine test build.
- **Risks:** Import list and source list are tightly coupled to test code; missing import/resource breaks runtime activation scenarios.
- **Study notes:** `-mconsole` is important because tests log and coordinate via console/file-based harness behavior.

### `sources/gaming/wine/dlls/windows.applicationmodel/tests/application.c`
- **Purpose:** End-to-end WinRT activation tests for `Windows.Storage.ApplicationData`, `Windows.ApplicationModel.Package`, and custom activatable class registration.
- **Important symbols/config:** `check_interface`, `test_ApplicationDataStatics`, `test_PackageStatics`, in-file `DllGetActivationFactory`, `test_registration`, `WINE_WINRT_TEST` mode.
- **Dependencies:** `roapi` (`RoInitialize`, `RoGetActivationFactory`), WinRT headers (`windows.foundation.h`, `windows.applicationmodel.h`), shell path helper (`PathRemoveFileSpecW`), shared harness (`winrt_test.h`).
- **Integration role:** Acts as packaged app executable and activation target (`Wine.Application.Class`) used by manifest-driven tests.
- **Risks:** Strong assumptions on COM refcounts (`ok(ref == N)`), class registration availability (`REGDB_E_CLASSNOTREG` tolerated), and path equality logic; can be brittle across platform/runtime differences.
- **Study notes:** This file both **consumes** activation factories and **implements** one (via exported `DllGetActivationFactory`) to validate registration plumbing.

### `sources/gaming/wine/dlls/windows.applicationmodel/tests/application.spec`
- **Purpose:** Export definition for activation entrypoint.
- **Important symbols/config:** `@ stdcall -private DllGetActivationFactory(ptr ptr)`.
- **Dependencies:** Must match function signature in `application.c`.
- **Integration role:** Enables runtime to locate activation factory in the test binary.
- **Risks:** Calling convention/signature mismatch would break activatable class resolution.
- **Study notes:** Marked `-private`, indicating internal/test-facing export rather than public API surface.

### `sources/gaming/wine/dlls/windows.applicationmodel/tests/appxmanifest.xml`
- **Purpose:** AppX manifest for test package registration/launch and class activation.
- **Important symbols/config:** Package identity `WineTest`, full-trust app entry (`Executable="application.exe"`), `runFullTrust` capability, in-process activatable class `Wine.Application.Class`, `ThreadingModel="both"`.
- **Dependencies:** Referenced by `model.c` registration flow; embedded via `resource.rc`.
- **Integration role:** Declares package metadata and activation extension required for `RoGetActivationFactory` to find test class.
- **Risks:** Manifest strictness is high; identity/publisher/class ID drift from code breaks registration and lookup.
- **Study notes:** Uses `windows.activatableClass.inProcessServer` extension with `Path>application.exe</Path`, directly coupling packaging to test executable name.

### `sources/gaming/wine/dlls/windows.applicationmodel/tests/model.c`
- **Purpose:** Broad behavioral tests for `Windows.ApplicationModel` and deployment APIs, including package enumeration, registration, launch, removal, and design mode statics.
- **Important symbols/config:** `DEFINE_ASYNC_COMPLETED_HANDLER` macro family, `check_async_info`, `test_register_package`, `test_remove_package`, `test_execute_package`, `test_PackageManager`, `test_PackageStatics`, `test_DesignMode`.
- **Dependencies:** WinRT COM APIs (`IPackageManager*`, async ops, `IAppListEntry`), registry APIs (`Reg*`), resource extraction (`FindResourceW`/`LoadResource`), shared harness `winrt_test.h`.
- **Integration role:** Drives the lifecycle around embedded `application.exe` + `appxmanifest.xml` to validate deployment and activation behavior under Wine/Windows.
- **Risks:** Requires elevated/admin-like capabilities on some paths (`E_ACCESSDENIED` tolerated), writes `HKLM\...\AppModelUnlock`, relies on timeouts (`WaitForSingleObject` 5s), and may leave temp artifacts if interrupted.
- **Study notes:** Heavy use of `todo_wine`/`broken(...)` documents expected cross-version variance; useful map of current Wine parity gaps.

### `sources/gaming/wine/dlls/windows.applicationmodel/tests/resource.rc`
- **Purpose:** Embed manifest resource into test binary.
- **Important symbols/config:** `appxmanifest.xml RCDATA appxmanifest.xml`, `@makedep` hint.
- **Dependencies:** Consumed by `load_resource()` in `model.c`.
- **Integration role:** Makes manifest retrievable at runtime and writable to temp package layout.
- **Risks:** Resource name/type mismatch would fail package registration setup.
- **Study notes:** Minimal but critical bridge between static test assets and runtime deployment tests.

### `sources/gaming/wine/dlls/windows.applicationmodel/tests/winrt_test.h`
- **Purpose:** Shared test harness for cross-process WinRT test coordination between desktop runner and packaged app process.
- **Important symbols/config:** `struct winetest_shared_data`, `winrt_test_init_/exit_`, global handles (`winrt_section`, `winrt_okfile`, `winrt_event`), dual behavior gated by `WINE_WINRT_TEST`.
- **Dependencies:** Win32 IPC primitives (file mapping, named event, shared file), Wine test framework globals/counters.
- **Integration role:** Aggregates assertion output and counters from launched app process back into parent test report.
- **Risks:** Fixed global object names can collide between concurrent runs; hardcoded file path under `C:\Users\Public\Documents`; timeout-based synchronization may cause flakes.
- **Study notes:** Parent mode initializes shared state and subtest context; child mode rebinds to shared objects and reports counters back before signaling completion.

