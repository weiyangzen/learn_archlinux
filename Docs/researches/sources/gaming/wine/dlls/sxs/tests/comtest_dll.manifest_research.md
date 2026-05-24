# Research: sources/gaming/wine/dlls/sxs/tests/comtest_dll.manifest

Source group: `group-019497-0e5d0d6ed74d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/sxs/tests/Makefile.in`
- **Purpose:** Defines the `sxs.dll` Wine test module build for SxS-related tests.
- **Important symbols/config:** `TESTDLL = sxs.dll`; `IMPORTS = sxs shlwapi`; `SOURCES` includes `cache.c`, `interfaces.idl`, `name.c`, `resource.rc`, `sxs.c`.
- **Dependencies:** Links against Wine’s `sxs` and `shlwapi`; resource and IDL compilation are part of the build.
- **Integration role:** Central wiring point that ensures all SxS test units and embedded manifests are compiled into one test DLL.
- **Risks:** If source list/imports drift from implementation needs, tests may fail at link/load time rather than behavior checks.
- **Study notes:** Use this as the entry map for what test surfaces are covered: assembly cache, assembly name parsing/path generation, CLR GUID lookup, and manifest resources.

## `sources/gaming/wine/dlls/sxs/tests/cache.c`
- **Purpose:** Validates `IAssemblyCache_QueryAssemblyInfo` behavior (arguments, error codes, buffer handling, and real assembly lookup).
- **Important symbols/config:** `test_QueryAssemblyInfo`; identity string `wineW`; `ASSEMBLY_INFO`; uses two hardcoded Common Controls assembly folder candidates (`6.0.2600.2982` and `6.0.19041.3636`).
- **Dependencies:** `CreateAssemblyCache`, `IAssemblyCache_*` COM calls from `winsxs.h`; Win32 filesystem APIs; Wine test macros (`ok`, `skip`, `todo_wine`).
- **Integration role:** Regression guard for API contract fidelity (especially Windows-compatible HRESULT/Win32 error mappings).
- **Risks:** Host-environment sensitivity (depends on specific WinSxS assembly presence); some expectations are `todo_wine`; checks may vary across Windows versions.
- **Study notes:** Focus on state transitions around `pszCurrentAssemblyPathBuf`/`cchBuf`, and invalid-flag handling (`flags=1/2` expected `E_INVALIDARG`).

## `sources/gaming/wine/dlls/sxs/tests/comtest_dll.manifest`
- **Purpose:** Defines a test assembly manifest exposing CLR class/surrogate metadata for GUID lookup tests.
- **Important symbols/config:** `assemblyIdentity name="comtest" version="1.0.0.0" type="win32"`; `clrClass` CLSID `{...fdc}` name `DLL.Test`; `clrSurrogate` CLSID `{...fdd}` name `Surrogate.Test`; runtime versions `v4.0.0.0` and `v4.0.0.1`.
- **Dependencies:** Consumed by activation context and `SxsLookupClrGuid`; tied to IDs declared in `interfaces.idl`.
- **Integration role:** Data fixture backing positive-path lookup behavior in `sxs.c`.
- **Risks:** Any CLSID/name/version mismatch with `interfaces.idl` or assertions in `sxs.c` breaks tests.
- **Study notes:** This manifest is intentionally minimal and is loaded as `comtest.manifest` in temp dir during test setup.

## `sources/gaming/wine/dlls/sxs/tests/comtest_exe.manifest`
- **Purpose:** Defines an EXE-side dependency on `comtest` assembly.
- **Important symbols/config:** `<dependentAssembly><assemblyIdentity name="comtest" version="1.0.0.0" type="win32"/>`.
- **Dependencies:** Used as activation-context source (`ACTCTXA.lpSource`) in `sxs.c`.
- **Integration role:** Triggers resolution of `comtest.manifest` from assembly directory so CLR GUID lookup can succeed under active context.
- **Risks:** If dependency identity diverges from DLL manifest identity, activation-based tests fail with `ERROR_NOT_FOUND`.
- **Study notes:** This is a harness manifest, not a full executable manifest with additional policy/config sections.

## `sources/gaming/wine/dlls/sxs/tests/interfaces.idl`
- **Purpose:** Declares COM interface and CLSIDs used by the SxS CLR-guid tests.
- **Important symbols/config:** `ITest` interface (`Func([in,out] int *i)`); coclasses `Test` and `SurrogateTest` with UUIDs matching manifest CLSIDs.
- **Dependencies:** Includes `unknwn.idl`; generates `interfaces.h` for `sxs.c`; `#pragma makedep header` integrates build dependency tracking.
- **Integration role:** Single source of truth for GUID constants (`CLSID_Test`, `CLSID_SurrogateTest`) used in `SxsLookupClrGuid` calls.
- **Risks:** IDL/manifests drift causes lookup failures that look like runtime SxS issues but are fixture inconsistency.
- **Study notes:** Interface behavior is not exercised; only GUID identity linkage matters in this suite.

## `sources/gaming/wine/dlls/sxs/tests/name.c`
- **Purpose:** Exercises assembly name parsing/normalization and manifest path generation APIs.
- **Important symbols/config:** `test_CreateAssemblyNameObject`, `test_display_name`, `test_manifest_path`; APIs `CreateAssemblyNameObject`, `IAssemblyName_GetDisplayName`, `SxspGenerateManifestPathOnAssemblyIdentity`.
- **Dependencies:** `winsxs.h`, `corerror.h`, Win32 last-error handling; Wine test framework and `todo_wine`/`broken()` compatibility markers.
- **Integration role:** High-coverage contract tests for syntax strictness, escaping rules, canonical attribute ordering, and generated path naming/hash suffix behavior.
- **Risks:** Version-specific behavior differences (explicit `broken` case for Win8; Wine hash mismatch acknowledged); fragile expectations for edge-case escaping/normalization.
- **Study notes:** Key insight is distinction between parser acceptance and canonical display output; tests intentionally probe malformed whitespace/quoting/entity inputs.

## `sources/gaming/wine/dlls/sxs/tests/resource.rc`
- **Purpose:** Embeds test manifests as RCDATA resources in the test binary.
- **Important symbols/config:** Resource IDs `comtest_exe.manifest` and `comtest_dll.manifest`; `@makedep` comments for build dependency tracking.
- **Dependencies:** Consumed by `write_resource_file()` in `sxs.c` via `FindResourceA`/`LoadResource`.
- **Integration role:** Enables self-contained test execution without external fixture files at runtime.
- **Risks:** Resource name/type mismatch would make setup fail before actual API testing.
- **Study notes:** Resource-to-temp-file extraction is the bridge from compiled fixtures to activation-context APIs that require file paths.

## `sources/gaming/wine/dlls/sxs/tests/sxs.c`
- **Purpose:** Tests undocumented `SxsLookupClrGuid` behavior with and without activation context, covering class/surrogate lookup and buffer protocol.
- **Important symbols/config:** Local flag definitions (`SXS_LOOKUP_CLR_GUID_*`), local `SXS_GUID_INFORMATION_CLR` struct, forward declaration of `SxsLookupClrGuid`; helpers `write_resource_file`, `prepare_and_run_test`, `run_child_process`, `run_test`.
- **Dependencies:** Win32 activation context APIs (`CreateActCtxA`, `ActivateActCtx`, `DeactivateActCtx`), process creation, `shlwapi` (`PathAppendA`), embedded manifest resources, GUIDs from `interfaces.h`.
- **Integration role:** End-to-end fixture orchestration: parent process asserts baseline `ERROR_NOT_FOUND`, child process sets up temp manifests + actctx, then validates successful metadata lookup.
- **Risks:** Relies on undocumented API and private struct/flags, so behavior may vary; temp-file and process-launch path handling can be environment-sensitive; cleanup depends on all setup paths.
- **Study notes:** Core pattern is two-call buffer negotiation (`NULL` buffer -> `ERROR_INSUFFICIENT_BUFFER` -> allocate -> success) and strict field validation (`dwFlags`, type name, assembly identity, runtime version).

