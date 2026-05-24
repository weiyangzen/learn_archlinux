# Research: sources/gaming/wine/dlls/tdh/tests/Makefile.in

Source group: `group-019507-61c2a8786829`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/tdh/tests/Makefile.in`

**Purpose**
- Declares the Wine test module for `tdh.dll` and lists test sources.

**Important symbols/configuration**
- `TESTDLL = tdh.dll`: binds this test suite to the `tdh` DLL test target.
- `IMPORTS = tdh`: links/imports against the TDH API provider.
- `SOURCES = tdh.c`: single test source file in this unit.

**Dependencies**
- Wine build/test infrastructure conventions for `Makefile.in`.
- `tdh` import library presence in the build.

**Integration role**
- Entry point for compiling/running this test in Wine’s DLL test harness.
- Minimal wiring file; behavior is driven entirely by `tdh.c`.

**Risks**
- Very low; mostly declarative.
- If `IMPORTS` or `TESTDLL` drift from actual DLL/test naming, tests may fail to build or bind correctly.

**Study notes**
- Good anchor for discovering how Wine organizes per-DLL tests: `TESTDLL`, `IMPORTS`, `SOURCES` pattern.

---

## `sources/gaming/wine/dlls/tdh/tests/tdh.c`

**Purpose**
- Conformance-style test for `TdhEnumerateProviders()` argument validation and two-call buffer sizing semantics.

**Important symbols/configuration**
- `test_providers()`:
  - Validates error codes for invalid inputs:
    - `TdhEnumerateProviders(NULL, NULL)` => expects `ERROR_INVALID_PARAMETER`.
    - `TdhEnumerateProviders(NULL, &size)` with `size=1` => expects `ERROR_INVALID_PARAMETER`, size unchanged.
  - Validates probe-then-allocate flow:
    - `size=0` call expects `ERROR_INSUFFICIENT_BUFFER` and returned required size.
    - Allocates `PROVIDER_ENUMERATION_INFO *info = malloc(size)`.
    - Re-checks with undersized `size2=1` => expects `ERROR_INSUFFICIENT_BUFFER` and exact required size.
    - Calls with full size => expects success (`err == 0`) and unchanged size.
  - Verifies structural consistency:
    - Confirms returned buffer can at least hold `NumberOfProviders` entries via
      `offsetof(PROVIDER_ENUMERATION_INFO, TraceProviderInfoArray[info->NumberOfProviders])`.
- `START_TEST(tdh)` invokes only `test_providers()`.

**Dependencies**
- Windows/Wine headers: `windef.h`, `winbase.h`, `tdh.h`.
- Wine test framework: `wine/test.h` (`ok`, `START_TEST`).
- C runtime allocation (`malloc`).

**Integration role**
- Exercises Wine’s `tdh` implementation against expected Win32 API behavior for provider enumeration.
- Helps prevent regressions in parameter checking, buffer negotiation, and output layout.

**Risks**
- Test is narrowly scoped: only provider enumeration path is covered.
- No explicit `free(info)` (minor leak acceptable in short-lived test process, but worth noting).
- Behavior assumes these exact error-code contracts; platform/version differences could affect strictness.

**Study notes**
- This is a canonical Win32 “query required size, allocate, retry” test pattern.
- Useful reference for expected TDH API contract around `ERROR_INVALID_PARAMETER` vs `ERROR_INSUFFICIENT_BUFFER`.


