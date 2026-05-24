# Research: sources/gaming/wine/dlls/kernel32/tests/Makefile.in

Source group: `group-018947-ae69d10cf0c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/kernel32/tests/Makefile.in`

- **Purpose**: Build manifest for the `kernel32.dll` test module in Wine’s test suite.
- **Important symbols/configuration**:
  - `TESTDLL = kernel32.dll`: binds these tests to the Kernel32 test target.
  - `IMPORTS = user32 advapi32`: links test binary against these DLLs in addition to defaults.
  - `SOURCES = ...`: enumerates all kernel32 test units plus `dummy.spec` and `resource.rc`.
- **Dependencies**:
  - Build-system side: Wine test build macros/rules consume `TESTDLL`, `IMPORTS`, `SOURCES`.
  - Runtime side: many listed tests rely on user32/advapi32 behavior and helper resources.
- **Integration role**:
  - Central index of what gets compiled/executed for kernel32 tests; adding/removing files here changes suite coverage.
- **Risks**:
  - Missing source entries silently drop coverage.
  - Import list drift can cause unresolved symbols or behavior changes if test files assume a DLL is loaded.
- **Study notes**:
  - Treat this as the authoritative map of kernel32 test scope before deep-diving individual `.c` files.

---

## `sources/gaming/wine/dlls/kernel32/tests/actctx.c`

- **Purpose**: Exhaustive conformance tests for Windows activation context (SxS) behavior via `CreateActCtx*`, `QueryActCtx*`, section lookup APIs, manifest parsing, compatibility metadata, and SxS DLL loading semantics.
- **Important symbols/configuration**:
  - **Dynamic API bindings**: `init_funcs()` resolves ntdll/kernel32 internals (`RtlActivateActivationContext*`, `RtlFindActivationContextSectionString`, `QueryActCtxSettingsW`, etc.) to test both public and native paths.
  - **Manifest corpus**: large set of inline XML manifests (`manifest1..11`, `wrong_manifest*`, compatibility/settings/language/resource variants) drives positive/negative parsing and behavior cases.
  - **Architecture switch**: `ARCH` macro controls processorArchitecture values in manifests (`x86`, `amd64`, `arm64`, etc.).
  - **Validation helpers**:
    - Creation helpers: `create_manifest_file`, `create_wide_manifest`, `create_temp_manifest_file`.
    - Query validators: `test_detailed_info`, `test_info_in_assembly`, `test_file_info`, `test_runlevel_info`.
    - Section validators: `test_find_*` for DLL redirection, window class, COM class/interface/progid, CLR surrogate, WinRT activatable classes.
  - **Internal layout assertions**: custom structs (`strsection_header`, `guidsection_header`, `dllredirect_data`, etc.) verify binary section payloads returned by actctx APIs.
  - **Entry flow**: `START_TEST(actctx)` dispatches child-process modes (`manifest1`, `two_dll`) and then runs full suite.
- **Dependencies**:
  - Win32 APIs: `CreateActCtx*`, `ActivateActCtx`, `FindActCtxSection*`, `LoadLibrary*`, process/resource/file APIs.
  - Native internals: TEB/PEB activation stack, ntdll Rtl actctx routines, loader flags (`LDR_REDIRECTED`).
  - Wine test framework: `ok`, `todo_wine`, `broken`, `win_skip`, `trace`, child process helpers.
  - Test resources: embedded `dummy.dll` (`TESTDLL` resource) and manifest resources for resource-ID precedence tests.
- **Integration role**:
  - High-value regression net for Wine’s SxS/manifest subsystem in `kernel32` + loader interactions.
  - Encodes many Windows-version quirks (`broken(...)`, `todo_wine`) and expected divergence boundaries.
- **Risks**:
  - **Brittleness across Windows versions**: many assertions rely on precise error codes/ordering/layout; platform differences can cause flaky expectations.
  - **Native-structure coupling**: binary section/header checks are sensitive to undocumented/internal format changes.
  - **Heavy environment assumptions**: temp paths, locale, availability of VC runtimes, resource updates, child process behavior.
  - **Concurrency/state hazards**: modifies cwd, writes/deletes files in temp and working dirs, activates/deactivates contexts repeatedly.
- **Study notes**:
  - Read in layers: (1) manifest fixtures, (2) helper validators, (3) scenario tests (`test_actctx`, `test_CreateActCtx`, SxS DLL tests).
  - Pay attention to `todo_wine`/`broken` blocks; they document known compatibility gaps and historical Windows variance.
  - Useful reference file when implementing or debugging Wine SxS behavior, especially manifest resource precedence and context-sensitive DLL resolution.

---

## `sources/gaming/wine/dlls/kernel32/tests/atom.c`

- **Purpose**: Validate global/local atom-table behavior for ANSI/Unicode APIs, integral atom handling, case-insensitive lookup, length/error semantics, and buffer-boundary behavior.
- **Important symbols/configuration**:
  - `unicode_OS` runtime flag: detects if `*W` atom APIs are implemented on current platform.
  - Test groups:
    - Global APIs: `GlobalAddAtom*`, `GlobalFindAtom*`, `GlobalGetAtomName*`.
    - Local APIs: `AddAtom*`, `FindAtom*`, `GetAtomName*`.
  - Boundary helpers: `do_initA/do_initW` generate long patterned strings (255/256 length edge cases).
  - Constants:
    - Valid integer atom range asserted as `0x0001..0xbfff`.
    - Invalid range asserted as `0xc000..0xffff`.
- **Dependencies**:
  - Kernel32/User atom APIs and Win32 error codes (`ERROR_MORE_DATA`, `ERROR_INVALID_PARAMETER`, etc.).
  - Wine test harness macros for tolerant assertions on version-specific behavior.
- **Integration role**:
  - Regression tests for atom semantics used broadly by Win32 subsystems; ensures compatible string/integer atom behavior and API parity between global/local tables.
- **Risks**:
  - Some expected error codes vary on old NT versions (handled with permissive checks).
  - Unicode path coverage is conditional (`unicode_OS`), so behavior can differ by environment.
  - Large loops over atom ranges are thorough but can mask specific-case diagnostics if failures are noisy.
- **Study notes**:
  - Compare global vs local test blocks side-by-side; they intentionally mirror each other to detect semantic drift.
  - Edge-case emphasis: truncation semantics and no-overwrite guarantees are key correctness points.

