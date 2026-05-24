# Research: sources/gaming/wine/dlls/httpapi/tests/Makefile.in

Source group: `group-018884-c2948d86a87b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/httpapi/tests/Makefile.in`

**Purpose**
- Declares the Wine test module build for `httpapi` tests.

**Important symbols/configuration**
- `TESTDLL = httpapi.dll`: test target is the `httpapi` test DLL.
- `IMPORTS = httpapi ws2_32`: links against HTTP API and Winsock.
- `SOURCES = httpapi.c`: single test source unit.

**Dependencies**
- Build-time dependency on Wine test infrastructure and imported DLLs (`httpapi`, `ws2_32`).

**Integration role**
- Wires this test binary into Wine’s test suite for `dlls/httpapi`.

**Risks**
- Minimal file-level risk; main risk is that missing/incorrect imports would hide runtime API coverage.

**Study notes**
- This file confirms test scope is intentionally centralized in one large source file.


## `sources/gaming/wine/dlls/httpapi/tests/httpapi.c`

**Purpose**
- End-to-end conformance tests for Windows HTTP Server API behavior (v1 and v2) as implemented/forwarded by Wine.
- Exercises request queue creation, URL registration, request parsing, response emission, entity-body handling, async I/O, and error semantics.

**Important symbols/configuration**
- Dynamic v2 entry points loaded in `init()` via `GetProcAddress`:
  - `pHttpCreateServerSession`, `pHttpCreateUrlGroup`, `pHttpCreateRequestQueue`, `pHttpSetUrlGroupProperty`, `pHttpAddUrlToUrlGroup`, etc.
- Shared helpers:
  - `create_client_socket()`, `send_response_v1()`, `add_url_v1()/v2()`, `remove_url_v1()/v2()`.
- Fixed port-scan ranges (`50000..52000` depending on test) for URL binding.
- Canonical request templates (`simple_req`, POST variants) used to validate parser/output fields.
- `START_TEST(httpapi)`:
  - Initializes Winsock + `HttpInitialize(1.0)`, runs v1 suite, terminates.
  - Attempts `HttpInitialize(2.0)` and conditionally runs v2 suite.

**Dependencies**
- Windows/Wine APIs: `http.h` HTTP Server API, overlapped I/O (`OVERLAPPED`, `GetOverlappedResult`), IOCP, `CancelIo`, socket APIs (`ws2_32`), synchronization primitives.
- Wine test framework macros: `ok`, `todo_wine`, `skip`, `win_skip`, `trace`.
- Behavior checks include version-specific allowances (older Windows, Win10 cutovers).

**Integration role**
- Regression/spec test bed defining expected HTTP API semantics for Wine’s `httpapi` layer.
- Covers both legacy queue model (v1 `HttpCreateHttpHandle`) and v2 server-session/url-group/request-queue binding model.
- Documents subtle interoperability expectations (headers, cooked URL parsing, connection/request IDs, body-copy semantics, async completion contracts).

**Risks**
- Timing sensitivity/flakiness:
  - Explicit `Sleep(100)` workarounds for known kernel timing quirks.
  - Event/IOCP waits with short timeouts can race on slow/loaded systems.
- Environment sensitivity:
  - Port conflicts in scanned ranges.
  - Privilege-dependent wildcard URL registration (`http://+` / `http://*`) can skip.
- Cross-version variability:
  - Conditional expectations for legacy Windows behavior and `todo_wine` items.
- Heavy single-file test concentration may increase maintenance complexity.

**Study notes**
- Read by test clusters:
  1. v1 core request/response path (`test_v1_server`).
  2. Async completion patterns (`test_v1_completion_port`, v2 equivalent).
  3. Body semantics (`test_v1_entity_body`) for `COPY_BODY` and incremental `HttpReceiveRequestEntityBody`.
  4. URL parsing/routing (`test_v1_cooked_url`, `test_v1_relative_urls`, wildcard URL tests).
  5. v2 object lifecycle and binding (`test_HttpCreateServerSession`, `test_HttpCreateUrlGroup`, `test_v2_*`).
- Treat this file as executable protocol documentation for expected Windows-compatible behavior.

