# Research: sources/security/gnutls/fuzz/gnutls_server_rawpk_fuzzer.in/997a15aa064990ba1aaa79fab59b1f344abdef03

Source group: `group-026591-6f9c8a79f1ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_rawpk_fuzzer.in/997a15aa064990ba1aaa79fab59b1f344abdef03`

- **Purpose**: Seed corpus input for `gnutls_server_rawpk_fuzzer`; it is a realistic, multi-record TLS handshake transcript meant to drive server-side raw-public-key negotiation code paths.
- **Important symbols / configuration (byte-level)**:
- Starts with a TLS Handshake record: `16 03 01 01 6a`, then `ClientHello` (`01`) of length `0x0166`.
- Cipher list includes TLS 1.3 suites (`13 01..13 04`) plus many pre-1.3 ECDHE/ECDSA/RSA suites, giving broad negotiation surface.
- Extensions include `00 13` and `00 14` with payload `01 02` (certificate type lists carrying value `2`), matching raw public key negotiation used by this harness.
- Includes `00 33` (`key_share`) with two entries (one uncompressed EC point share and one 32-byte share), `00 2b` (`supported_versions`), SNI `localhost`, and `00 1c` (`record_size_limit`, value `0x4001`).
- After ClientHello, data includes `14 03 03 00 01 01` (compatibility CCS) and multiple encrypted-looking `17 03 03 ...` records, so parser/state-machine logic beyond initial hello is exercised.
- **Dependencies**:
- Loaded by `fuzz/main.c` test harness from the `*.in` corpus directory matching binary name.
- Consumed through memory transport helpers in `fuzz/mem.h` (`mem_pull`, `mem_push`, `mem_pull_timeout`).
- Interpreted by `fuzz/gnutls_server_rawpk_fuzzer.c`, which enables `GNUTLS_SERVER | GNUTLS_ENABLE_RAWPK` and priority `:-CTYPE-ALL:+CTYPE-CLI-RAWPK:+CTYPE-SRV-RAWPK`.
- **Integration role**: High-value “structured seed” that anchors mutation around valid rawpk-capable TLS handshakes, improving reachability in GnuTLS server handshake, extension parsing, and post-handshake record processing.
- **Risks**:
- Single dominant seed can bias fuzzing toward one handshake style; edge cases in fragmented/truncated/out-of-order rawpk extensions may be underexplored.
- Seed mixes legacy and modern version/cipher offers; failures may be version-path dependent and harder to triage without minimizing.
- **Study notes**:
- Good base for targeted mutations: extension lengths/orders, rawpk type vectors, key_share group/data mismatch, record boundary fragmentation, and post-CH record truncation.
- Pair with negative seeds that keep rawpk extensions but break internal consistency to stress extension/state validation paths.

External references used for extension ID mapping:  
- https://www.rfc-editor.org/rfc/rfc7250  
- https://www.rfc-editor.org/rfc/rfc8449

