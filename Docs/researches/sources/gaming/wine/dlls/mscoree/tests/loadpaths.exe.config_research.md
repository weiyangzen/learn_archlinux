# Research: sources/gaming/wine/dlls/mscoree/tests/loadpaths.exe.config

Source group: `group-019059-9412aa2a6fc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mscoree/tests/Makefile.in`
- **Purpose:** Defines the `mscoree.dll` Wine test module build inputs.
- **Important config:** `TESTDLL = mscoree.dll`; imports `ole32 shlwapi uuid shell32 advapi32`; source list includes COM/runtime tests plus embedded resource payloads.
- **Dependencies:** Wine test build system, Win32/COM libs, resource compiler.
- **Integration role:** Aggregates all test units (`comtest`, `debugging`, `metahost`, `mscoree`) and shared assets (`resource.rc`) into one test binary.
- **Risks / study notes:** Import list is broad; changes to runtime/COM tests often require matching resource and source registration here.

### `sources/gaming/wine/dlls/mscoree/tests/comtest.c`
- **Purpose:** End-to-end COM activation tests for managed classes via `mscoree`, covering manifest-based activation and registry-based activation across load locations.
- **Important symbols/config:** `run_type` enum (CWD / exe dir / system32), `compile_cs_to_dll`, `prepare_and_run_test`, `run_registry_test`, `run_test`; uses `CLSID_Test`, `IID_ITest`, local `IID_ITest2`.
- **Dependencies:** `mscoree.dll`, COM (`CoCreateInstance`, `IClassFactory`), activation contexts (`CreateActCtx`), registry write access, `csc.exe` at hardcoded .NET 2.0 path, resource-extracted `comtest.cs` + manifests.
- **Integration role:** Validates how Wine resolves managed COM servers from manifests/registry and path context; child process strategy avoids DLL lock/cleanup issues.
- **Risks:** Environment-sensitive (admin rights for `system32` and HKCR writes), brittle compiler path assumption, path-length/string safety (`sprintf`/`strcpy`), possible timing/file-lock flakes.
- **Study notes:** Compare expected success matrix (`exe directory` only) with Windows behavior and TODO markers; verify registry cleanup robustness on partial failures.

### `sources/gaming/wine/dlls/mscoree/tests/comtest.cs`
- **Purpose:** Managed COM server under test for `comtest.c`.
- **Important symbols/config:** `ITest` GUID `1dbc...bdd9`; `Test` class GUID `2e10...0fdc`; `ITest2` extra interface without explicit GUID; `Func` sets `42`, `Func2` sets `43`.
- **Dependencies:** .NET COM interop attributes (`ComVisible`, `InterfaceType`, `ClassInterface(None)`).
- **Integration role:** Compiled at test runtime into `comtest.dll`, then activated via manifest or registry mapping.
- **Risks / study notes:** Intentional minimal surface; interface identity and GUID alignment with `interfaces.idl` is critical for unmanaged test expectations.

### `sources/gaming/wine/dlls/mscoree/tests/comtest_dll.manifest`
- **Purpose:** Side-by-side assembly manifest describing managed COM class metadata.
- **Important config:** `assemblyIdentity name="comtest" version="1.0.0.0"`; `<clrClass>` maps CLSID `2e10...0fdc` to `DLL.Test`, runtime `v4.0.0.0`; `<file name="comtest.dll">`.
- **Dependencies:** WinSxS activation context and CLR COM activation support.
- **Integration role:** Paired with exe manifest to test manifest-driven managed COM resolution.
- **Risks / study notes:** Version/runtime/class-name mismatches would silently shift failures to activation stage.

### `sources/gaming/wine/dlls/mscoree/tests/comtest_exe.manifest`
- **Purpose:** Declares dependency on the `comtest` assembly.
- **Important config:** `<dependentAssembly><assemblyIdentity name="comtest" version="1.0.0.0" type="win32"/>`.
- **Dependencies:** Activation context loader.
- **Integration role:** Enables `prepare_and_run_test` to activate `comtest_dll.manifest` assembly directory and resolve CLR class.
- **Risks / study notes:** Depends on exact identity/version match with DLL manifest.

### `sources/gaming/wine/dlls/mscoree/tests/debugging.c`
- **Purpose:** Verifies `CreateDebuggingInterfaceFromVersion` and baseline `ICorDebug` setup behavior.
- **Important symbols/config:** Stub `ICorDebugManagedCallback` and `ICorDebugManagedCallback2` vtables (all unexpected callbacks fail); `v2_0` string; `check_process_enum`.
- **Dependencies:** `mscoree.dll` export `CreateDebuggingInterfaceFromVersion`, `cordebug.h` COM interfaces, COM init.
- **Integration role:** Ensures Wine exposes debugger interface contract and expected argument/error semantics.
- **Risks:** Highly API-contract-sensitive; callback/query-interface behavior may diverge across CLR/Mono implementations.
- **Study notes:** Focus on expected `E_INVALIDARG` cases and process enumeration count assumptions (should be zero in isolated test).

### `sources/gaming/wine/dlls/mscoree/tests/interfaces.idl`
- **Purpose:** IDL contract for unmanaged side of COM test interfaces/classes.
- **Important symbols/config:** `ITest` interface UUID `1dbc...bdd9` with `HRESULT Func([in,out] int *i)`; coclass `Test` UUID `2e10...0fdc`.
- **Dependencies:** `unknwn.idl`; Wine IDL codegen (`#pragma makedep header`).
- **Integration role:** Defines GUID/interface ABI shared with `comtest.c` and managed implementation.
- **Risks / study notes:** ABI drift between IDL and C# attributes would break activation or method invocation.

### `sources/gaming/wine/dlls/mscoree/tests/loadpaths.dll.cs`
- **Purpose:** Managed library used to test CLR probing/culture-specific load paths.
- **Important config:** Conditional `[assembly: AssemblyCulture("")]` for neutral or `"en"` for satellite-style behavior; `LoadPaths.Test2.Foo()` returns `0`.
- **Dependencies:** C# compiler with preprocessor define `NEUTRAL`.
- **Integration role:** Built in two variants by `mscoree.c::test_loadpaths` to validate load outcomes by directory/culture/probing config.
- **Risks / study notes:** Culture attribute drives expected success matrix; tiny behavioral payload keeps failures attributable to load logic, not runtime code.

### `sources/gaming/wine/dlls/mscoree/tests/loadpaths.exe.config`
- **Purpose:** Runtime probing configuration for load-path tests.
- **Important config:** `<probing privatePath="private"/>`.
- **Dependencies:** CLR app config parsing / assembly binding behavior.
- **Integration role:** Used selectively in `test_loadpaths_execute` to verify that `private` probing changes assembly resolution.
- **Risks / study notes:** Subtle CLR/Wine differences in probing semantics can flip pass/fail expectations.

### `sources/gaming/wine/dlls/mscoree/tests/loadpaths.exe.cs`
- **Purpose:** Minimal managed executable that attempts external assembly usage and returns process status code.
- **Important symbols/config:** `Test.RunExternal()` calls `new Test2().Foo()`; `Main` returns `0` on success, `1` on exception.
- **Dependencies:** Reference to `libloadpaths.dll`.
- **Integration role:** Binary-under-test spawned from native test harness to observe load success/failure from exit codes.
- **Risks / study notes:** Catch-all exception intentionally hides failure detail; good for black-box path assertions, weaker for diagnostics.

### `sources/gaming/wine/dlls/mscoree/tests/metahost.c`
- **Purpose:** Tests `ICLRMetaHost` APIs: runtime enumeration, exact version matching, and runtime-loaded notification callback behavior.
- **Important symbols/config:** `pCLRCreateInstance`, global `metahost`, version `v4.0.30319`, `expect_runtime_tid`; `test_notification`, `test_enumruntimes`, `test_notification_cb`.
- **Dependencies:** `mscoree.dll`, .NET 4 metahost interfaces, COM; architecture-dependent `has_mono` expectations.
- **Integration role:** Validates shim/metahost compliance for runtime discovery and callback threading semantics.
- **Risks:** Runtime availability dependent; callback expectations include `todo_wine` for non-Mono paths; thread-ID assertions can reveal race/dispatch mismatches.
- **Study notes:** `GetRuntime` exact-version requirement and single-registration rule (`HOST_E_INVALIDOPERATION`) are key contract points.

### `sources/gaming/wine/dlls/mscoree/tests/mscoree.c`
- **Purpose:** Broad API coverage for legacy and v4 CLR shim behavior plus assembly load-path execution scenarios and AppDomain creation.
- **Important symbols/config:** Dynamic imports for `GetCORVersion`, `GetCORSystemDirectory`, `GetRequestedRuntimeInfo`, `LoadLibraryShim`, `CreateConfigStream`, `CreateInterface`, `CLRCreateInstance`; helpers `runtime_is_usable`, `test_loadpaths`, `test_createdomain`.
- **Dependencies:** `mscoree.dll`, CLR runtime(s), `csc.exe` v2.0 path, generated resource files, child process execution.
- **Integration role:** Central compatibility suite for Wine’s mscoree implementation across version resolution, DLL shimming, config streams, runtime hosting, and probing rules.
- **Risks:** High environment sensitivity (installed runtimes, Mono vs .NET differences, filesystem permissions); many `todo_wine` markers indicate known behavior gaps; child process timeout/cleanup can be flaky.
- **Study notes:** Pay attention to `no_legacy_runtimes` branching, `LoadLibraryShim` “latest” behavior, and `test_loadpaths` expected-failure matrix with/without config.

### `sources/gaming/wine/dlls/mscoree/tests/resource.rc`
- **Purpose:** Embeds C#/manifest/config test artifacts as `RCDATA` into the test binary.
- **Important config:** `@makedep` markers for `comtest.cs`, manifests, `loadpaths` sources/config; symbolic resource names equal filenames.
- **Dependencies:** Resource compiler and build dependency tracking.
- **Integration role:** Enables runtime extraction (`write_resource*`) so tests are self-contained and can generate temporary test binaries/files.
- **Risks / study notes:** Resource naming must stay synchronized with lookup strings in C tests; missing `@makedep` would break rebuild correctness.

