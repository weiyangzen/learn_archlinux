# Research: sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.repro/d757b818210bcaec5e297cdb5e30cee9059f9bc3

Source group: `group-026582-5426c20a7c9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.repro/d757b818210bcaec5e297cdb5e30cee9059f9bc3`

- **Purpose**: Binary repro input for `gnutls_psk_server_fuzzer`; likely a minimized TLS handshake message used to reproduce a parser edge case/crash in PSK-server handling.
- **Important symbols/config (observable bytes only)**:
  - Starts with `0x16 0x03 0x01` (TLS Handshake record over TLS 1.0 record layer form).
  - Contains multiple short fields that look like TLS extension blocks.
  - Visible extension-like IDs include `0x002b` (supported versions, common in TLS 1.3 ClientHello), `0x002d` (PSK key exchange modes), and `0x002f` (present as raw ID; exact semantic should be verified from a full decode).
- **Dependencies**: Consumed by fuzz harness + GnuTLS parser code paths; meaningful only when fed through the corresponding repro runner/fuzzer target.
- **Integration role**: Corpus/regression artifact to keep a previously discovered PSK-server parsing path covered during fuzz and CI regression replay.
- **Risks**:
  - Raw binary fixture is opaque; accidental mutation or newline conversion can invalidate it.
  - Partial snippet prevents confirming full extension lengths/consistency; malformed-length behavior may be the key trigger.
- **Study notes**:
  - Decode with `xxd -g1` and a TLS-aware parser (e.g., Wireshark/tshark with raw TLS record framing) to confirm extension map and length fields.
  - Compare against nearby repros to identify which single field differs and likely triggers the target behavior.

## FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.repro/e40a8cc4e868b450a442d905d914aee402b57a15`

- **Purpose**: Second binary repro sample for the same PSK server fuzz target; appears to exercise a related but distinct handshake variant.
- **Important symbols/config (observable bytes only)**:
  - Also begins with `0x16 0x03 0x01` (Handshake TLS record).
  - Contains `0x13 0x04` in cipher-suite area (`TLS_AES_128_CCM_SHA256` in TLS 1.3 naming), suggesting TLS 1.3-oriented negotiation data.
  - Includes extension-like IDs `0x002b`, `0x001d` (x25519 group ID appears in TLS contexts), `0x000a` (supported groups), and `0x002f` in visible fragment; exact structure requires full binary decode.
- **Dependencies**: Same harness/path dependencies as above; useful only via fuzz target replay.
- **Integration role**: Differential repro likely retained to preserve coverage over an alternate extension/cipher/group combination in PSK-related parsing.
- **Risks**:
  - High brittleness of binary repro fixtures; tooling that assumes text can corrupt bytes.
  - If this repro is near-duplicate, corpus dedup/minimization policy should ensure it still adds unique coverage.
- **Study notes**:
  - Run corpus minimization coverage check to verify unique edge/BB contribution versus the previous file.
  - Inspect parser decisions around cipher/extension ordering and length validation, since those are common crash roots in handshake fuzzing.

