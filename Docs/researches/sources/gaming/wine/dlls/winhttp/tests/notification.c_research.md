# Research: sources/gaming/wine/dlls/winhttp/tests/notification.c

Source group: `group-019775-a501aca56d83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winhttp/tests/Makefile.in`
- **Purpose:** Build configuration for WinHTTP test DLL target.
- **Important config:**
  - `TESTDLL = winhttp.dll` binds tests to the WinHTTP module test harness.
  - `IMPORTS = winhttp oleaut32 ole32 crypt32 advapi32 ws2_32` declares runtime/link dependencies needed by the tests (HTTP, COM/automation, crypto, registry/security, sockets).
  - `SOURCES` includes `notification.c`, `url.c`, and `winhttp.c` (only first two are shown in this work item).
- **Integration role:** Entry point for Wine’s test build system; determines which test translation units are compiled into this test binary.
- **Risks/study notes:** Missing or reordered imports can break runtime symbol resolution; `winhttp.c` coverage exists but is out-of-scope in the provided chunk.

## `sources/gaming/wine/dlls/winhttp/tests/notification.c`
- **Purpose:** High-coverage behavioral tests for WinHTTP status callbacks, async/sync execution, connection reuse/cache behavior, redirect behavior, unload events, WebSocket operations, and callback recursion/reentrancy.
- **Important symbols/configuration:**
  - `enum api` labels which API call should trigger each callback status.
  - `struct notification` + flags (`NF_ALLOW`, `NF_WINE_ALLOW`, `NF_SIGNAL`, `NF_MAIN_THREAD`, `NF_OTHER_THREAD`, `NF_SAVE_BUFFER`) encode expected callback sequences and tolerances.
  - `struct info` is the callback-state machine context (current expectation index, event handle, thread IDs, last status, captured buffer).
  - `check_notification()` is the central validator callback; it matches incoming statuses against scripted arrays and enforces thread-origin rules.
  - Large expectation tables (`cache_test*`, `redirect_test*`, `async_test`, `websocket_test*`, etc.) define per-scenario callback contracts.
  - WebSocket APIs are dynamically resolved via `GetProcAddress` and skipped when unavailable.
- **Dependencies:**
  - WinHTTP core + WebSocket APIs.
  - Win32 threading/synchronization (`CreateEventW`, `WaitForSingleObject`, callbacks).
  - Winsock-based local test server (`server_thread`) for deterministic persistent-connection/socket reuse tests.
  - External endpoints: `test.winehq.org` and `ws.ifelse.io`.
  - Wine test macros (`ok`, `todo_wine`, `win_skip`, contexts).
- **Integration role:** Acts as conformance guardrail for Wine’s `winhttp.dll` implementation, especially callback ordering/threading and cancellation semantics that are easy to regress.
- **Key risks:**
  - Network dependence can produce flaky skips/timeouts.
  - Explicit `todo_wine` / `NF_WINE_ALLOW` indicates known divergence from Windows semantics.
  - Timing sensitivity around async callbacks and short wait timeouts.
  - Uses relaxed TLS security flags in WebSocket tests (test-only behavior, not production-safe).
  - Global server socket/event state increases fragility if tests are parallelized.
- **Study notes:**
  - Good reference for WinHTTP callback lifecycle contracts, including close/unload ordering.
  - Demonstrates cancellation signaling payloads (`WINHTTP_WEB_SOCKET_ASYNC_RESULT`) during pending WebSocket ops.
  - Recursion tests document reentrant callback patterns and synchronous callback depth limits.

## `sources/gaming/wine/dlls/winhttp/tests/url.c`
- **Purpose:** Contract tests for URL construction/parsing APIs: `WinHttpCreateUrl` and `WinHttpCrackUrl`.
- **Important symbols/configuration:**
  - Canonical fixtures (`url1..url23`, `url_k1..url_k10`) cover valid/invalid URLs, credentials, ports, escapes, Unicode, and edge delimiters.
  - `fill_url_components()` prepares a fully populated `URL_COMPONENTS` template.
  - `reset_url_components()` uses sentinel lengths (`~0u`) to request pointer/length outputs without copying.
  - Tests cover `ICU_ESCAPE` and `ICU_DECODE`, buffer sizing, null pointers, scheme precedence (`lpszScheme` over `nScheme`), and default/explicit port behavior.
  - `broken(...)` allowances encode known old-Windows behavioral differences.
- **Dependencies:**
  - WinHTTP URL APIs and constants.
  - Win32 string/memory/process heap helpers.
  - Wine test harness macros and diagnostic helpers.
- **Integration role:** Defines expected parser/serializer compatibility against Windows behavior, including many edge cases that affect request-target normalization.
- **Key risks:**
  - Locale/ACP-sensitive cases (Unicode + escape behavior) may vary, especially UTF-8 ACP branches.
  - Some expectations intentionally tolerate OS-version differences; strict implementations may fail without compatibility shims.
  - Pointer-based crack behavior (no output buffers) is subtle and easy to break.
- **Study notes:**
  - Useful map of WinHTTP URL semantics: defaults, failures (`ERROR_WINHTTP_INVALID_URL`, `ERROR_WINHTTP_UNRECOGNIZED_SCHEME`), and length/error signaling.
  - Highlights nuanced path/extra-info split handling around `?`, `;`, and empty components.

