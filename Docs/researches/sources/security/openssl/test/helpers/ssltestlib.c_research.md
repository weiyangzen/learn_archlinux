# Research: sources/security/openssl/test/helpers/ssltestlib.c

Source group: `group-027115-3da0010a67dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/helpers/ssltestlib.c`

**Purpose**
- Test helper implementation for OpenSSL `libssl` tests: builds client/server contexts and SSL objects, simulates transport behavior, and drives handshake progression (including DTLS edge cases).
- Provides custom BIOs to inject faults/retries/packet mutations for deterministic protocol-path testing.

**Important symbols / configuration**
- Custom BIO types:
  - `bio_f_tls_dump_filter()`: DTLS record/handshake-fragment parser + stdout dumper (debug visibility).
  - `bio_s_mempacket_test()`: in-memory packet queue with mutation controls.
  - `bio_s_always_retry()`: every operation returns retry condition.
  - `bio_s_maybe_retry()`: retries for configurable count (`MAYBE_RETRY_CTRL_SET_RETRY_AFTER_CNT`), then forwards.
- Packet mutation helpers:
  - `mempacket_swap_epoch`, `mempacket_move_packet`, `mempacket_find_record`,
    `mempacket_split_packet_at`, `mempacket_append_to_record`, `mempacket_dup_last_packet`,
    `mempacket_test_inject`.
- Handshake helpers:
  - `create_ssl_ctx_pair`, `create_ssl_objects`, `create_ssl_objects2`,
    `create_bare_ssl_connection_ex`, `create_ssl_connection_ex`, `shutdown_ssl_connection`.
- Conditional socket path:
  - `OSSL_USE_SOCKETS` gated by KTLS/QUIC + POSIX IO + SOCK macros.
  - `create_test_sockets`, `wait_until_sock_readable` available only in socket-capable builds.
- Test constants:
  - `MAXLOOPS` abort guard for handshake loop.
  - `NUM_EXTRA_CERTS` for oversized chain-certificate testing.

**Dependencies**
- OpenSSL internals and test framework: `SSL_*`, `BIO_*`, `X509_*`, `TEST_*`, DTLS record constants.
- System socket APIs when enabled (`select`, `bind`, `listen`, `accept`, etc.).
- Uses OpenSSL stack macros (`DEFINE_STACK_OF(MEMPACKET)` in header).

**Integration role**
- Core reusable test harness used by many ssl/dtls tests to avoid per-test transport scaffolding.
- Encapsulates packet-level fault injection and retry semantics needed to validate retransmit logic, epoch transitions, record sequencing, and post-handshake ticket behavior.

**Risks / caveats**
- Explicitly not thread-safe for BIO method singleton setup/free.
- Many helpers assume structurally valid DTLS records; malformed buffers can trigger early failure paths (intended for tests, not hardened runtime input).
- `create_bare_ssl_connection_ex` can spin until `MAXLOOPS`; DTLS sleep backoff reduces but does not eliminate timing sensitivity.
- Mutation helpers alter record sequence/length fields; incorrect use can produce hard-to-debug test artifacts.

**Study notes**
- Read in this order for understanding flow:
  1. `create_ssl_ctx_pair` / `create_ssl_objects*`
  2. `create_bare_ssl_connection_ex` loop mechanics (`want`, `listen`, DTLS retransmit trigger reads)
  3. `mempacket_test_read` + injection/mutation helpers
  4. Retry BIOs (`always_retry`, `maybe_retry`) for nonblocking/error-path tests
- Good anchor for learning how OpenSSL tests emulate unreliable DTLS transport without real network.

---

### `sources/security/openssl/test/helpers/ssltestlib.h`

**Purpose**
- Public test-helper interface for `ssltestlib.c`: declares setup APIs, custom BIO factories/controls, packet injection utilities, and PSK/large-cert-chain helpers.

**Important symbols / configuration**
- TLS 1.3 cipher-suite byte constants (for `SSL_CIPHER_find` in tests), e.g.:
  - `TLS13_AES_128_GCM_SHA256_BYTES`, `TLS13_AES_256_GCM_SHA384_BYTES`, etc.
- Custom BIO control codes:
  - `MAYBE_RETRY_CTRL_SET_RETRY_AFTER_CNT`
  - `MEMPACKET_CTRL_SET_DROP_EPOCH`, `...DROP_REC`, `...GET_DROP_REC`, `...SET_DUPLICATE_REC`
- Packet type constants:
  - `INJECT_PACKET`, `INJECT_PACKET_IGNORE_REC_SEQ`
- Exposed APIs for:
  - SSL context/object/socket setup
  - handshake execution and shutdown
  - mempacket manipulation and packet injection
  - synthetic PSK session creation (`create_a_psk`)
  - oversized certificate-chain construction (`ssl_ctx_add_large_cert_chain`)

**Dependencies**
- `<openssl/ssl.h>` and OpenSSL stack macros.
- Coupled tightly to OpenSSL test code expectations and `ssltestlib.c` implementation details.

**Integration role**
- Contract layer used across test files; centralizes helper signatures and test-specific control namespace to avoid collisions with standard BIO ctrl values.

**Risks / caveats**
- Exposes non-thread-safe helpers (documented for TLS dump BIO).
- Control-code values are large but manually managed; extensions must avoid overlap.
- One byte-string macro uses mixed escape style (`"\x13\05"`), valid but easy to misread during maintenance.

**Study notes**
- Treat this header as the map of available test primitives; then cross-reference each declaration to `ssltestlib.c` for behavior and assumptions.
- For new tests, prefer these helpers over ad hoc transport mocks to stay consistent with existing OpenSSL DTLS/TLS test patterns.

