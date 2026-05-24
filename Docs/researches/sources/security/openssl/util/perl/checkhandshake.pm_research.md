# Research: sources/security/openssl/util/perl/checkhandshake.pm

Source group: `group-027228-b41724dcd22c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/util/perl/checkhandshake.pm`

### Purpose
Perl helper module for OpenSSL TLSProxy-based tests that validates:
1. Handshake message sequence (`@handmessages`) against expected flow variants.
2. Extension presence/count in key handshake messages (`@extensions`) for selected scenarios.

It exports shared constants + arrays + `checkhandshake()` so test scripts can declaratively define expected protocol behavior and reuse one verifier.

### Important symbols / configuration
- Handshake bitmask constants: `DEFAULT_HANDSHAKE`, `OCSP_HANDSHAKE`, `RESUME_HANDSHAKE`, `CLIENT_AUTH_HANDSHAKE`, `RENEG_HANDSHAKE`, `NPN_HANDSHAKE`, `EC_HANDSHAKE`, `HRR_HANDSHAKE`, `HRR_RESUME_HANDSHAKE`, cert-compression variants, and `ALL_HANDSHAKES`.
- Extension bitmask constants: default + specific client/server extension flags (SNI, ALPN, status_request, NPN, PSK, key_share, post-handshake auth, cert compression, etc.).
- Exported mutable globals:
  - `@handmessages`: expected message type + applicability mask list, sentinel-terminated.
  - `@extensions`: expected extension rules, sentinel-terminated.
- Core API: `checkhandshake($proxy, $handtype, $exttype, $testname)` runs a `subtest`, precomputes `plan tests`, then performs assertions.

### Dependencies
- `OpenSSL::Test` / `OpenSSL::Test::Utils`: test harness utilities (`subtest`, `ok`, `fail`, `plan` via test environment).
- `TLSProxy::Proxy` and `TLSProxy::Message`: handshake capture and message/extension introspection.
- Assumes constants like `MT_CLIENT_HELLO`, `MT_SERVER_HELLO`, etc., and `is_tls13()` behavior from TLSProxy.

### Integration role
Acts as a reusable assertion engine inside OpenSSL’s protocol test suite:
- Consumes handshake transcripts (`$proxy->message_list`).
- Applies scenario masks (`$handtype`, `$exttype`) to expected tables.
- Handles TLS 1.2 vs TLS 1.3 differences, including:
  - HRR-induced second ClientHello/ServerHello logic.
  - Renegotiation handling in non-TLS1.3.
  - TLS1.3-only certificate-message extension checking behavior nuances.

### Risks / edge cases
- Heavy reliance on mutable global arrays (`@handmessages`, `@extensions`): cross-test contamination risk if not reset by caller.
- Sentinel-based iteration (`... [1] != 0`, `[3] != 0`) is fragile if malformed entries are supplied.
- Extension count assertion (`$extcount == keys %$msgexts`) may fail when unexpected but benign extensions are added by future protocol/library changes.
- TLS1.3 CH/SH indexing logic (`$extchnum/$extshnum`) is nontrivial and prone to off-by-one mistakes for HRR/resumption combinations.
- Mutating `$exttype` during execution (adding renegotiate extension after first ClientHello) couples validation behavior to message traversal state.

### Study notes
- Data model inference:
  - `@handmessages` entries look like `[message_type, handshake_mask]`.
  - `@extensions` entries look like `[message_type, extension_id, server_flag, extension_mask]`.
- Two-pass structure is deliberate:
  1. Count dynamic number of assertions for accurate `plan`.
  2. Re-run full checks with identical filtering logic.
- Good candidate for future refactor: replace globals/sentinels with structured objects and explicit lengths to improve safety/readability.

