# Research: sources/gaming/wine/dlls/kernel32/tests/module.c

Source group: `group-018954-6e290baa0f73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/kernel32/tests/module.c`

### Purpose
Comprehensive conformance/regression tests for module loading and loader internals in `kernel32`/`ntdll`: `LoadLibrary*`, `GetModule*`, `GetProcAddress`, DLL search-path flags, API set resolution, loader graph/index structures, and refcount semantics.

### Important symbols / configuration
- Dynamic imports via function pointers (`init_pointers()`):  
  `GetDllDirectory*`, `SetDllDirectoryA`, `Add/RemoveDllDirectory`, `SetDefaultDllDirectories`, `K32GetModuleInformation`, `Ldr*`, `ApiSetQuery*`, `RtlHashUnicodeString`, `IsApiSetImplemented`.
- `dll_image` + `create_test_dll()` builds a minimal synthetic PE DLL for controlled loader tests.
- `is_unicode_enabled` gates W-API checks on very old platforms.
- Extensive behavior/version tolerance using `broken(...)`, `todo_wine`, `win_skip`.
- Search behavior matrix in `test_LoadLibraryEx_search_flags()` (directory ordering, flag validity, API-set behavior).

### Dependencies
- Win32 APIs (`kernel32`, `psapi` fallback), many undocumented/native `ntdll` loader entry points.
- Wine test framework macros: `ok`, `skip`, `todo_wine`, `winetest_push_context`.
- Relies on temporary files/directories and mutable process-global state (current dir, DLL directory config, default search mode).

### Integration role
- Acts as executable specification for Wine loader parity with Windows across edge cases.
- Guards regressions in:
  - DLL search order and flag interactions.
  - API set redirection and known-dll handling.
  - Module handle/refcount/pinning semantics.
  - Loader internal structures (DDAG links, base-address tree, hash lists, TLS links).

### Risks / fragility
- Highly stateful tests; failures can cascade if cleanup or state restoration is incomplete.
- Native-structure assertions (`LDR_DATA_TABLE_ENTRY`, DDAG/tree/hash internals) are version/layout sensitive.
- Some tests knowingly rely on undefined/crashy paths (kept in `if (0)` blocks), indicating sharp edges.
- Environment/platform differences (Win7/8/10+, WOW64/arch differences) require tolerant expectations.

### Study notes
- Start with high-level API tests: `testLoadLibraryEx()`, `testGetModuleHandleEx()`, `test_GetDllDirectory()`.
- Then inspect native-loader bridge tests: `test_LdrGetDllHandleEx()`, `test_LdrGetDllFullName()`, `test_apisets()`.
- Finally study internals consistency checks: `test_ddag_node()`, `test_base_address_index_tree()`, `test_hash_links()`.
- Good reference for real-world loader corner cases (altered search path, user dirs, API-set aliases, known DLL precedence).

---

## FILE: `sources/gaming/wine/dlls/kernel32/tests/path.c`

### Purpose
Broad test suite for path/directory/file-name resolution behavior in ANSI/Unicode APIs, covering normalization, short/long names, temp/system/windows dirs, search-path logic, manifest activation-context redirection, and native loader path construction.

### Important symbols / configuration
- Helper test harnesses:
  - `test_ValidPathA()` validates `GetFullPathNameA` + `GetShortPathNameA` + `GetLongPathNameA` together.
  - `SLpassfail` captures expected failure modes across platform variants.
  - `build_search_path()` / `path_equal()` model expected loader search path composition.
- Dynamic imports (`init_pointers()`):
  `NeedCurrentDirectoryForExePath*`, `SetSearchPathMode`, `Add/RemoveDllDirectory`, `SetDllDirectoryW`, `SetDefaultDllDirectories`, `RtlGetExePath`, `RtlGetSearchPath`, `LdrGetDllPath`, `CheckNameLegalDOS8Dot3*`.
- Manifest fixtures (`manifest_dep`, `manifest_main`) plus activation context helpers to test SxS-influenced `SearchPath`.

### Dependencies
- Win32 path/file APIs and environment-variable behavior (`TMP`, `PATH`, `NoDefaultCurrentDirectoryInExePath`).
- Activation context APIs (`CreateActCtx`, `ActivateActCtx`, `DeactivateActCtx`).
- Native path APIs from `ntdll` (`Rtl*`, `LdrGetDllPath`).
- Wine test macros and many OS-version tolerance checks (`broken`, `todo_wine`, `win_skip`).

### Integration role
- Defines expected Windows-compatible semantics for:
  - Relative vs absolute resolution, separator mixing, drive-letter rules.
  - Short/long path conversion and error propagation for non-existent/invalid names.
  - Search order safety mode (`SetSearchPathMode`) and SxS redirection impact on `SearchPath`.
  - Native DLL/exe path computation used by loader internals.

### Risks / fragility
- Heavy dependence on process-global mutable state (cwd, env vars, search modes).
- Some checks are locale/codepage sensitive (DBCS section only for ACP 932).
- UNC/extended-path behavior varies by OS edition/version; many compatibility branches.
- Tests assume filesystem support for 8.3 and certain naming semantics; can differ by host settings.

### Study notes
- Core flow to read first: `test_InitPathA` → `test_CurrentDirectoryA` → `test_PathNameA`.
- For temp path semantics and buffer contracts, focus on `test_GetTempPathA/W`.
- For search mechanics/security implications, focus on `test_SearchPathA/W` and `test_SetSearchPathMode`.
- Native loader/path bridge is concentrated in `test_RtlGetSearchPath`, `test_RtlGetExePath`, `test_LdrGetDllPath`.


