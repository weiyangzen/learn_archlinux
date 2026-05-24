# Research: sources/gaming/wine/dlls/wininet/tests/generated.c

Source group: `group-019780-3d0cf70681e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wininet/tests/Makefile.in`

- **Purpose**
  - Declares the `wininet.dll` test module build inputs for Wine’s test harness.

- **Important symbols/configuration**
  - `TESTDLL = wininet.dll`
  - `IMPORTS = wininet crypt32 ws2_32 user32 advapi32 shell32`
  - `SOURCES` includes `ftp.c`, `generated.c`, `http.c`, `internet.c`, `url.c`, `urlcache.c`.

- **Dependencies**
  - Wininet plus crypto/network/UI/system DLL imports required by the full test suite.

- **Integration role**
  - Build manifest that wires all wininet test translation units into one test binary.

- **Risks**
  - Missing/incorrect import list can produce link/runtime failures unrelated to test logic.
  - Source list drift can silently exclude tests.

- **Study notes**
  - Treat this as the test-suite entrypoint manifest; useful for mapping where behavior coverage lives by protocol/topic.

---

## FILE: `sources/gaming/wine/dlls/wininet/tests/ftp.c`

- **Purpose**
  - Behavioral conformance tests for WinINet FTP APIs, with heavy emphasis on parameter validation, handle-type checks, error precedence, and transfer-state behavior.

- **Important symbols/configuration**
  - Dynamic API pointers: `pFtpCommandA`, `pInternetSetStatusCallbackA`.
  - Main test routines: `test_connect`, `test_getfile`, `test_openfile`, `test_putfile`, `test_find_first_file`, `test_get_current_dir`, `test_command`, `test_status_callbacks`.
  - Uses known external hosts:
    - FTP: `test.winehq.org` (anonymous login).
    - HTTP handle for wrong-type checks: `www.winehq.org`.
  - Explicit version-compat patterns: `todo_wine`, `broken(...)`, Win98 branches.

- **Dependencies**
  - WinINet (`wininet.h`) APIs for FTP session/file operations and response info.
  - Local filesystem side effects (`CreateFileA`, `DeleteFileA`, attribute checks).
  - Optional API availability via `GetProcAddress`.

- **Integration role**
  - Serves as regression oracle for Wine’s FTP implementation details, especially nuanced Windows-compatible `GetLastError` semantics and operation ordering.

- **Risks**
  - Network-dependent and environment-sensitive (server availability, auth heuristics, passive FTP behavior).
  - Flaky across Windows versions due to documented historical divergences.
  - Side effects on cwd/local temp files if cleanup paths fail.
  - Some expected behaviors are currently marked `todo_wine`, indicating known Wine gaps.

- **Study notes**
  - Key insight: many tests validate **error precedence order** (parameter vs handle validity vs handle type vs flags), not just success/failure.
  - `test_openfile` validates transfer-lock semantics (`ERROR_FTP_TRANSFER_IN_PROGRESS`) while file handles remain open.
  - `test_command` deeply probes `InternetGetLastResponseInfoA` buffer-size edge behavior.

---

## FILE: `sources/gaming/wine/dlls/wininet/tests/generated.c`

- **Purpose**
  - Auto-generated ABI/packing conformance tests for WinINet-related structs/types (including legacy Gopher and URL/cache/certificate/proxy types).

- **Important symbols/configuration**
  - Generated file notice: from `tools/winapi/tests.dat`; not hand-maintained.
  - Macros enforce ABI expectations at compile time:
    - `TEST_TYPE_SIZE`, `TEST_TYPE_ALIGN`, `TEST_FIELD_SIZE`, `TEST_FIELD_OFFSET`, etc.
  - Dual architecture branches:
    - `_WIN64` and non-`_WIN64` with distinct expected sizes/alignments.
  - Aggregator `test_pack()` calls all per-type checks; `START_TEST(generated)` runs it.

- **Dependencies**
  - Header-driven type definitions from `wininet.h` (+ `wininet_test.h`, `windef.h`).
  - Compiler alignment intrinsics (`__alignof`/`__alignof__`) when available.

- **Integration role**
  - Guards binary compatibility between Wine headers/runtime and Windows ABI expectations; catches struct layout regressions early.

- **Risks**
  - High churn if headers evolve; generator/source-of-truth mismatch can create noisy failures.
  - Architecture/compiler differences can expose false positives if alignment macros differ.

- **Study notes**
  - This is primarily an ABI contract test, not runtime behavior.
  - Large Gopher surface here is legacy but still important for header compatibility.

---

## FILE: `sources/gaming/wine/dlls/wininet/tests/internet.c`

- **Purpose**
  - Broad WinINet API behavior tests outside FTP specifics: URL canonicalization, options/query semantics, cookies, connection-state APIs, time conversion, privacy/domain checks, error dialogs, and message formatting.

- **Important symbols/configuration**
  - Many optional APIs loaded dynamically (`GetProcAddress`) to support old IE/wininet variants.
  - Major test clusters:
    - `test_InternetCanonicalizeUrlA`
    - `test_InternetQueryOptionA`, `test_InternetSetOption`, `test_max_conns`
    - Cookie tests: `test_get_cookie`, `test_complicated_cookie`, `test_cookie_attrs`, `test_cookie_url`, `test_end_browser_session`
    - Connection state: `test_InternetGetConnectedStateExA/W`
    - Time/date: `InternetTimeFromSystemTimeA/W_test`, `test_InternetTimeToSystemTime`
    - Policy/domain/privacy: `test_IsDomainLegalCookieDomainW`, `test_PrivacyGetSetZonePreferenceW`
    - UI/error handling: `test_InternetErrorDlg`, `test_format_message`
  - Uses `todo_wine`/`broken` heavily for cross-version quirks.

- **Dependencies**
  - WinINet core + internal headers (`winineti.h`), registry/NLS/user APIs.
  - Some tests require network connectivity (`www.winehq.org`) and installed RAS/network stack.
  - Cookie tests rely on process/global WinINet state persistence across calls.

- **Integration role**
  - Central regression suite for WinINet semantics, especially global-vs-handle option inheritance, cookie rules, and compatibility with legacy IE-era behaviors.

- **Risks**
  - State leakage: modifies process/global options (timeouts, per-connection proxy, privacy template, cookie store); restores are attempted but failures can cascade.
  - Environment-dependent outcomes (network presence, OS version, IE feature level).
  - UI-related API (`InternetErrorDlg`) behavior differs significantly by Windows generation.

- **Study notes**
  - High-value area: timeout inheritance tests (session -> child handle copy-on-create semantics).
  - Cookie tests encode nuanced domain/path/httponly rules and historical laxness (e.g., some technically invalid domains accepted natively).
  - `FormatMessage` checks confirm wininet-specific error text source (`FROM_HMODULE`, not system table).

