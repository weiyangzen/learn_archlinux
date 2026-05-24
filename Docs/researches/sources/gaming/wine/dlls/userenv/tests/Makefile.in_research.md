# Research: sources/gaming/wine/dlls/userenv/tests/Makefile.in

Source group: `group-019563-ea759d41fc20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/userenv/tests/Makefile.in`
- Purpose: Defines build metadata for the Wine `userenv` test module.
- Important symbols/configuration:
  - `TESTDLL = userenv.dll`: test target is associated with `userenv` DLL tests.
  - `IMPORTS = userenv advapi32`: links test binary against `userenv` and `advapi32`.
  - `SOURCES = userenv.c`: single test source file.
- Dependencies: Wine test build system variables/macros, `userenv` API surface, `advapi32` token/security APIs.
- Integration role: Entry point for including this test suite in Wine’s DLL test harness; controls what gets compiled and linked.
- Risks:
  - Minimal config can hide missing dependency declarations if `userenv.c` starts using additional DLL imports later.
  - Tight coupling to Wine build conventions (`TESTDLL`, `IMPORTS`, `SOURCES`).
- Study notes:
  - Treat as declarative harness config, not logic.
  - When extending tests, verify new APIs are reflected in `IMPORTS` if needed.

## FILE: `sources/gaming/wine/dlls/userenv/tests/userenv.c`
- Purpose: Validates Wine behavior for `userenv` APIs against Windows-compatible behavior, especially environment/profile directory handling and error semantics.
- Important symbols/configuration:
  - Assertion helpers: `expect`, `expect_env`, `expect_gle`.
  - Dynamic API probe: `pIsWow64Process` via `GetProcAddress` for optional WOW64 checks.
  - `struct profile_item` + variable lists (`common_vars`, `common_post_nt4_vars`, `common_win64_vars`) define expected environment keys by OS/arch era.
  - `get_env()` parses WCHAR environment blocks into ANSI pairs and matches variable names case-insensitively.
  - Test units:
    - `test_create_env()`: exercises `CreateEnvironmentBlock`/`DestroyEnvironmentBlock` with/without token and inherit flag.
    - `test_get_profiles_dir()`: validates `GetProfilesDirectoryA/W` sizing, return values, and registry-backed expected value.
    - `test_get_user_profile_dir()`: validates `GetUserProfileDirectoryA/W` parameter validation, buffer sizing, and version quirks.
  - `START_TEST(userenv)`: initializes optional function pointer and runs all test cases.
- Dependencies:
  - Win32 APIs: token (`OpenProcessToken`), env (`Set/GetEnvironmentVariable*`, `CreateEnvironmentBlock`), registry (`RegOpenKeyExA`, `RegQueryValueExA`), profile APIs (`GetProfilesDirectory*`, `GetUserProfileDirectory*`), memory (`HeapAlloc/Free`), string/locale conversion (`WideCharToMultiByte`, `CompareStringA`).
  - Wine test framework macros: `ok`, `win_skip`, `broken`, `todo_wine`, `trace`.
  - Headers: `windef.h`, `winbase.h`, `winnls.h`, `winreg.h`, `userenv.h`, `wine/test.h`.
- Integration role:
  - Acts as compatibility spec for Wine `userenv` implementation across old NT4-era behavior, post-NT4 behavior, and 64-bit/WOW64 differences.
  - Encodes known divergences via `broken(...)` and `todo_wine`, guiding incremental conformance work.
- Risks:
  - Behavior is intentionally version-sensitive; assertions may fail on newer Windows variants (noted e.g. win10 1809+ cases).
  - `get_env()` uses fixed 256-byte ANSI buffer; very long env entries could truncate during search.
  - Assumes registry/profile keys exist for non-NT4 flows; partial environments require skip paths.
  - Comments document API/doc mismatches (e.g., character count semantics), so naive reimplementation can regress.
- Study notes:
  - Focus on parameter-validation matrices and `GetLastError` expectations; this file is rich in edge-case contracts.
  - Distinguish ANSI vs Unicode path behavior; tests intentionally show different error patterns.
  - `inherit` flag in `CreateEnvironmentBlock` is central: inherited process vars appear only in inherited cases (`WINE_XYZZY` checks).

