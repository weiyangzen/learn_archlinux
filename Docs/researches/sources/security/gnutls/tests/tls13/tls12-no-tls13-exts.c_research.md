# Research: sources/security/gnutls/tests/tls13/tls12-no-tls13-exts.c

Source group: `group-026743-026c20bae4de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/tests/tls13/tls12-no-tls13-exts.c`

### Purpose
Regression-style TLS test ensuring a client constrained to pre-TLS 1.3 does **not** send TLS 1.3-only ClientHello extensions, specifically `supported_versions` (TLS 1.3 form) and `post_handshake_auth`.

### Important symbols and configuration
- `client(int fd)`: Creates a client session, sets priorities to `NORMAL:-VERS-ALL:+VERS-TLS1.2:+VERS-TLS1.0`, performs handshake.
- `server(int fd)`: Creates server session with `NORMAL`, installs handshake hook.
- `client_hello_callback(...)`: Parses incoming ClientHello and fails if TLS 1.3 extensions are found.
- `find_client_extension(...)` and constants `TLS_EXT_SUPPORTED_VERSIONS`, `TLS_EXT_POST_HANDSHAKE`: Core extension-detection path from `tls13/ext-parse.h`.
- `client_hello_ok`: Guard flag verifying callback actually ran.
- `doit(void)`: Test harness using `socketpair` + `fork`, parent as server, child as client.
- `_WIN32` path: test skipped via exit code `77`.

### Dependencies
- GnuTLS APIs: session init, priorities, credentials, transport binding, handshake hooks.
- Test harness helpers: `global_init`, `get_timeout`, `fail`, `success`, `check_wait_status`, `debug`.
- Embedded cert/key test material from `cert-common.h`.
- POSIX process/signal/socket APIs (`fork`, `socketpair`, `signal`, `wait`, `kill`).

### Integration role
Part of TLS 1.3 test suite validating protocol-version negotiation hygiene: even if server supports modern defaults, a client that does not advertise TLS 1.3 must not leak TLS 1.3 extension semantics in ClientHello.

### Risks / edge cases
- Comment says “TLS 1.2 is the only protocol supported by client,” but priority string also enables TLS 1.0; intent is really “no TLS 1.3,” not strict TLS 1.2-only.
- Failure text for `TLS_EXT_POST_HANDSHAKE` check repeats “supported versions” wording (diagnostic clarity issue).
- Uses signal/fork timing and `GNUTLS_E_INTERRUPTED` handling; generally fine for test code but can be timing-sensitive on unusual environments.

### Study notes
- Good example of using `gnutls_handshake_set_hook_function` with `GNUTLS_HOOK_PRE` to inspect raw handshake messages.
- Demonstrates negative testing by asserting *absence* of extensions rather than only success/failure of handshake.
- Shows typical GnuTLS test structure: in-memory certs, local socketpair transport, parent/child split, and explicit skip on Windows.

