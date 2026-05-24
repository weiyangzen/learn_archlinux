# Research: sources/security/openssl/test/recipes/75-test_quicapi_data/ssltraceref-zlib.txt

Source group: `group-027183-e30078c9df59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/recipes/75-test_quicapi_data/ssltraceref-zlib.txt`

- **Purpose**: Golden trace for an OpenSSL QUIC API handshake test variant that includes TLS certificate compression negotiation (`compress_certificate` with `zlib`).
- **Important symbols/configuration**:
  - TLS 1.3 negotiated via `supported_versions(43)` with QUIC transport (`Initial` and `Handshake` packets, CRYPTO frames).
  - ALPN is `ossltest`.
  - Hybrid/PQ-capable groups/signatures appear in `supported_groups` and `signature_algorithms` (e.g., `X25519MLKEM768`, `mldsa*`).
  - `key_share` includes `X25519MLKEM768` plus fallback/classic `x25519`.
  - `extension_type=UNKNOWN(57)` is very likely QUIC transport parameters (inference from context).
  - Server cert chain is fixed test material (`CN=server.example`, long-lived test cert).
- **Dependencies**:
  - OpenSSL QUIC stack + TLS 1.3 handshake machinery.
  - Test harness/parser that tolerates redacted/variable fields (`?`, `??`, variable lengths).
  - Build/runtime support for certificate compression extension and zlib.
- **Integration role**:
  - Serves as reference output for `75-test_quicapi` recipe variant where cert compression is enabled.
  - Validates packetization/fragmentation behavior (multiple 1200-byte datagrams, CRYPTO offsets) and handshake message ordering.
- **Risks**:
  - Highly brittle to formatting/protocol-detail drift (extension ordering, lengths, trace text changes).
  - Algorithm list churn (PQ/hybrid IDs) can cause frequent fixture updates.
  - Compression-specific behavior can differ by build flags or zlib availability.
- **Study notes**:
  - Compare with `ssltraceref.txt`: the key delta is `compress_certificate(27): zlib (1)`.
  - Useful for understanding how QUIC CRYPTO frame offsets map to TLS records across packets.

## `sources/security/openssl/test/recipes/75-test_quicapi_data/ssltraceref.txt`

- **Purpose**: Baseline golden trace for the same OpenSSL QUIC API TLS 1.3 handshake without certificate compression extension.
- **Important symbols/configuration**:
  - Same handshake shape as the zlib file: TLS 1.3, ALPN `ossltest`, QUIC Initial/Handshake packet flow, fixed cipher `TLS_AES_128_GCM_SHA256`.
  - Same PQ/hybrid negotiation surface (`X25519MLKEM768`, `mldsa*`) and same likely QUIC transport parameters in `UNKNOWN(57)` (inference).
  - Same fixed test certificate payload and `CertificateVerify` using `rsa_pss_rsae_sha256`.
- **Dependencies**:
  - OpenSSL QUIC/TLS tracing output format and test recipe expectations.
  - Deterministic-enough trace generation despite redacted entropy fields.
- **Integration role**:
  - Canonical non-zlib reference used by the `75-test_quicapi` recipe for regression detection.
  - Acts as control case against `ssltraceref-zlib.txt` when testing extension-specific behavior.
- **Risks**:
  - Fixture maintenance burden when OpenSSL trace formatting or negotiated defaults change.
  - Potential false failures from benign packet sizing/fragmentation differences.
- **Study notes**:
  - Treat this as the control trace; use side-by-side diff with `ssltraceref-zlib.txt` to isolate cert-compression effects.
  - Pay attention to CRYPTO offsets and ACK ranges to understand retransmit/ack timing in QUIC handshake tests.

