### FILE: `sources/security/gnutls/fuzz/gnutls_handshake_server_fuzzer.in/455834990de124995c50d9d19439062dcedd17249ff24f5ed93bf74d72f3b2db`

- **Purpose**: Seed input for the GnuTLS server-handshake fuzzer. The byte pattern strongly resembles a TLS `ClientHello`-driven handshake transcript, intended to exercise server-side parsing/state transitions.
- **Important symbols / configuration in bytes**:
  - TLS handshake markers appear present: `0x01` (ClientHello), `0x03 0x03` (legacy TLS version field), large cipher-suite vector.
  - Cipher IDs appear to include TLS 1.3 suites (`13 01/02/03/04`) plus legacy ECDHE suites (`c02b/c02c/...`), suggesting mixed-version negotiation coverage.
  - Extension IDs appear to include common negotiation paths: `000a` (supported groups), `000b` (EC point formats), `000d` (signature algs), `0010`/`0017`/`0023`/`002b`/`002d`/`0033`, and `ff01`-style renegotiation-related data.
  - Contains key-share-like structure (`0033` with group/key bytes), useful for TLS 1.3 server path coverage.
- **Dependencies**: Consumed by the fuzz harness and GnuTLS handshake parser/state machine; effectiveness depends on build-time enabled TLS versions, groups, and extension handlers.
- **Integration role**: High-value corpus seed that pushes many handshake branches in one sample (version negotiation, suite parsing, extension parsing, key-share handling).
- **Risks**:
  - Binary-only artifact with no inline metadata; hard to maintain/triage without decoding notes.
  - If parser behavior changes, this seed may become less interesting (early reject) and lose coverage value.
  - Potential truncation/opaque tail bytes can make crash reproduction harder without harness framing context.
- **Study notes**:
  - Keep a decoded annotation (record/handshake/extension offsets) alongside this seed for faster regression analysis.
  - Track whether this sample still reaches deep states after parser changes (coverage-guided corpus minimization can accidentally drop critical variants).

---

### FILE: `sources/security/gnutls/fuzz/gnutls_handshake_server_fuzzer.in/e42772ece86289ff9a1387235c19361d767d41ebbcdbbac22abac9b4435fda57`

- **Purpose**: Minimal/degenerate seed for the same server-handshake fuzzer; appears to target extension/vector parsing with sparse and zero-filled structures.
- **Important symbols / configuration in bytes**:
  - Contains extension-like TLV fragments (`0017`, `0023`, `0036`, `006b`, `0069`, `0017`, `0041`) followed by long zero runs.
  - Ends abruptly with bytes resembling renegotiation/handshake-like markers (`ff 01 03 00 00 3a 13 0a`), indicating intentionally malformed or partial framing.
- **Dependencies**: Exercises robustness of low-level length/value parsing in GnuTLS handshake code paths used by the server fuzzer.
- **Integration role**: Complements “valid-ish” seeds by stressing short, malformed, and partially structured inputs that should fail safely.
- **Risks**:
  - Very short/fragmentary data may get rejected too early in newer parsers, reducing mutation utility.
  - Ambiguous framing makes it harder to map coverage gains to specific protocol features.
- **Study notes**:
  - Useful as a negative test seed for bounds/length checks.
  - Consider pairing with nearby minimally-different variants to keep this failure class represented during corpus curation.
