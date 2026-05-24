# Research: sources/gaming/wine/dlls/msvcr80/tests/msvcr80.manifest

Source group: `group-019172-25f762934fbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvcr80/tests/Makefile.in`
- **Purpose:** Defines the Wine test module build inputs for `msvcr80` tests.
- **Important symbols/configuration:** `TESTDLL = msvcr80.dll`, `IMPORTS = msvcr80`, `SOURCES = msvcr80.c msvcr80.rc`.
- **Dependencies:** Build/link dependency on `msvcr80` runtime import and resource compilation of `msvcr80.rc`.
- **Integration role:** Entry point for Wine’s build system to compile and package this test DLL with its manifest resource.
- **Risks:** Minimal, but wrong `IMPORTS`/source list would silently mis-target runtime behavior or omit manifest resource.
- **Study notes:** Useful anchor file to confirm what actually participates in the test binary.

### `sources/gaming/wine/dlls/msvcr80/tests/msvcr80.c`
- **Purpose:** Behavioral conformance tests for selected `msvcr80` CRT functions and file-descriptor internals.
- **Important symbols/configuration:**  
  - Internal flag constants (`WX_*`), `MSVCRT_FD_BLOCK_SIZE`, local `ioinfo` mirror struct, and `__pioinfo` import via `GetProcAddress`.
  - Expectation macros (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT*`) for invalid-parameter-handler call assertions.
  - Test cases: `test_ioinfo_flags`, `test_strcmp`, `test_dupenv_s`, `test_wdupenv_s`, `test__mbsncpy_s`.
  - Installs `_set_invalid_parameter_handler(test_invalid_parameter_handler)` in `START_TEST(msvcr80)`.
- **Dependencies:**  
  - CRT APIs (`_open`, `_close`, `_dupenv_s`, `_wdupenv_s`, `_mbsncpy_s`, `_setmbcp`, `_getmbcp`, etc.).
  - Windows/Wine APIs (`GetModuleHandleA`, `GetProcAddress`, `HANDLE`, `CRITICAL_SECTION`).
  - Wine test framework (`wine/test.h`, `ok`, `win_skip`, `START_TEST`).
  - Locale/code page dependency for multibyte tests (expects CP936 availability).
- **Integration role:** Core verification logic for Wine’s `msvcr80` implementation fidelity, including internal fd-table state transitions and edge/error semantics.
- **Risks:**  
  - Relies on private CRT layout/symbol (`__pioinfo`, `ioinfo` field ordering); brittle if upstream internals change.
  - Architecture-dependent expectations in `strncmp` (`_WIN64` split).
  - Environment sensitivity (code page availability) causes partial skips.
  - Uses sentinels (`0xdeadbeef`) and precise errno/error-code checks; high specificity may break on subtle runtime deviations.
- **Study notes:**  
  - Strong reference for secure CRT error-contract behavior (`ERANGE`, `EINVAL`, `EILSEQ`, `STRUNCATE`) and invalid parameter handler interactions.
  - Good map of text/unicode file mode effects (`_O_WTEXT`, `_O_TEXT`, `_O_U8TEXT`) on internal fd metadata.

### `sources/gaming/wine/dlls/msvcr80/tests/msvcr80.manifest`
- **Purpose:** Side-by-side assembly manifest for the test binary, declaring dependency on VC80 CRT assembly.
- **Important symbols/configuration:**  
  - Assembly identity `Wine.msvcr80.Test`, version `1.0.0.0`.
  - Dependency on `microsoft.vc80.crt` version `8.0.50727.762`, token `1fc8b3b9a1e18e3b`.
  - `processorArchitecture="*"` and `language="*"`.
- **Dependencies:** Windows SxS loader metadata for CRT binding.
- **Integration role:** Embedded by resource script so the test process resolves against VC80 CRT identity expectations.
- **Risks:** Description string says “msvcr90 test suite” (likely copy/paste inconsistency); could confuse maintenance/auditing even if functional behavior is unaffected.
- **Study notes:** Confirms this test is explicitly exercising VC80 assembly binding rather than generic CRT loading.

### `sources/gaming/wine/dlls/msvcr80/tests/msvcr80.rc`
- **Purpose:** Resource script embedding the manifest into the test binary.
- **Important symbols/configuration:** `1 RT_MANIFEST msvcr80.manifest` with `@makedep` hint.
- **Dependencies:** `winuser.h` definitions; `msvcr80.manifest` file at build time.
- **Integration role:** Connects manifest metadata to compiled test DLL, enabling runtime SxS dependency behavior during test execution.
- **Risks:** If resource ID/type or manifest path changes, SxS dependency may not be applied, causing different CRT resolution behavior.
- **Study notes:** Small but critical glue file; without it, manifest-driven parts of the test setup may be invalid.

