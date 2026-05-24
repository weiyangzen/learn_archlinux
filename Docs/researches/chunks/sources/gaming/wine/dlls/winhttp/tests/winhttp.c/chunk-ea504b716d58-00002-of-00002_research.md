### `sources/gaming/wine/dlls/winhttp/tests/winhttp.c` (CHUNK `chunk-ea504b716d58-00002-of-00002`)

**Purpose**
- This chunk covers higher-level WinHTTP behavior tests: client certificate auth flow, connection reuse/cache behavior, automatic decompression semantics, and async callback reentrancy.
- It also includes the `START_TEST(winhttp)` tail that wires these tests into the full suite and spins up a local test server for localhost scenarios.

**Important symbols / configuration**
- `pfxdata` (tail shown): embedded PKCS#12 blob used for client-cert tests.
- `test_client_cert_authentication()`:
  - Expects first HTTPS response to fail with `ERROR_WINHTTP_CLIENT_AUTH_CERT_NEEDED`.
  - Imports cert via `PFXImportCertStore(..., PKCS12_NO_PERSIST_KEY | CRYPT_USER_KEYSET | CRYPT_EXPORTABLE)`.
  - Applies `WINHTTP_OPTION_CLIENT_CERT_CONTEXT`, retries request, then expects secure failure (`ERROR_WINHTTP_SECURE_FAILURE` or `SEC_E_CERT_EXPIRED` in `todo_wine`).
- `test_connection_cache(int port)`:
  - Exercises `/cached` and `/notcached` endpoints with/without `Connection: close`.
  - Validates HTTP 200 and read behavior.
- `test_decompression()`:
  - Sets `WINHTTP_OPTION_DECOMPRESSION = WINHTTP_DECOMPRESSION_FLAG_ALL`.
  - Requests `tests/gzip.php`, expects `HTTP_STATUS_OK`.
  - Verifies `Content-Length` header is absent (`ERROR_WINHTTP_HEADER_NOT_FOUND`) after decompression path.
- `status_callback(...)` + `test_recursive_async()`:
  - Async chain: send complete -> write body -> receive response -> query headers/data available -> read -> signal event.
  - Uses `WINHTTP_FLAG_ASYNC` and `WINHTTP_CALLBACK_FLAG_ALL_COMPLETIONS`.
- `START_TEST(winhttp)`:
  - Dynamically resolves websocket entry points via `GetProcAddress`.
  - Runs many online tests (`test.winehq.org`) and local server tests (`localhost:7532`), then `/quit` to stop server thread.

**Dependencies**
- WinHTTP APIs (`WinHttpOpen`, `WinHttpSendRequest`, `WinHttpSetOption`, callbacks, etc.).
- CryptoAPI/Cert APIs (`PFXImportCertStore`, `CertFindCertificateInStore`, `CertFreeCertificateContext`, `CertCloseStore`).
- Win32 threading/sync (`CreateThread`, `CreateEventW`, `WaitForSingleObject`, `SetEvent`).
- Test infrastructure macros (`ok`, `todo_wine`, `START_TEST`).
- External network endpoint `test.winehq.org` plus in-process local test server (`server_thread` defined elsewhere).

**Integration role**
- Acts as end-to-end conformance coverage for Wine’s `winhttp` DLL against Windows behavior, including edge/error paths and async state-machine correctness.
- Connects remote integration tests with deterministic local server tests to cover both protocol features and implementation internals like connection reuse.

**Risks / fragility**
- Network-dependent tests (`test.winehq.org`) can be flaky/offline-sensitive.
- Client-cert expectations include expired-cert behavior (`todo_wine`), so platform/runtime differences are explicit.
- Hardcoded local port `7532` can conflict on busy environments.
- Callback `default` case fails on unexpected statuses; extra notifications on some implementations could break test stability.
- Embedded certificate material may age (already expecting expiration-like outcomes).

**Study notes**
- This chunk is best read as three lifecycles: sync request, cert-auth retry, and async callback-driven request progression.
- The decompression assertion about missing `Content-Length` is a key semantic expectation to track when comparing implementations.
- For full context on `/cached` and `/notcached` semantics, cross-reference the local server handler in earlier parts of this file.
