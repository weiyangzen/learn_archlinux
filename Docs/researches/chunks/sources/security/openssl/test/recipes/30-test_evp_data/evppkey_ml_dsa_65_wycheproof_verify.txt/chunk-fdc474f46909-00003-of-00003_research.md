## Chunk Notes: `evppkey_ml_dsa_65_wycheproof_verify.txt` (tail, tests `#76`–`#83`)

- **Purpose**
  - This chunk is a vector-driven verify test segment for `ML-DSA-65` in OpenSSL EVP test format.
  - It focuses on deterministic edge cases around rejection sampling and rounding behavior during signature verification.

- **Important symbols / configuration**
  - `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
  - `Verify-Message-Public = ML-DSA-65:<key-id>`: verifies signature `Output` for `Input` using the named raw public key.
  - `PublicKeyRaw = ML_DSA_65_<n>:ML-DSA-65:<hex>`: declares test key material.
  - `Ctrl = message-encoding:1` and `Ctrl = deterministic:1`: forces deterministic test-mode encoding/behavior.
  - Comment labels document targeted internals and edge conditions:
    - `rej_ntt_poly (sample_uniform)` with specific SHAKE-byte demand.
    - `expand_a` with very large SHAKE-byte demand.
    - `rej_bounded_poly (sample_uniform_eta)` with tiny/medium SHAKE consumption.
    - `expand_s` with SHAKE block/byte requirements.
    - `power_2_round` remainder boundaries `4096` and `-4095`.

- **Dependencies**
  - OpenSSL EVP test recipe parser (`evp_test`-style data file consumption).
  - ML-DSA-65 implementation paths (especially SHAKE-based expansion/rejection sampling and rounding logic).
  - FIPS/provider configuration that honors the `FIPSversion` gate.

- **Integration role**
  - Supplies regression vectors to ensure verify-path correctness for difficult deterministic cases, especially where internal sampling/rounding edge behavior could alter signatures or acceptance.

- **Risks / maintenance concerns**
  - Extremely large hex blobs are fragile to formatting edits; a single character change invalidates a vector.
  - Gated by `>=3.5.0`, so older CI matrices may silently skip this coverage.
  - Some outputs are intentionally identical across different labeled cases (`#78`/`#79`, `#82`/`#83`), which is useful for boundary testing but can obscure whether distinct internal branches are truly exercised unless instrumentation is used.

- **Study notes**
  - This is a partial tail chunk; full-file context (earlier key/vector setup and case numbering) is needed for complete coverage mapping.
  - To validate branch coverage claims, correlate these case IDs with ML-DSA implementation traces or coverage reports, not only pass/fail verification output.
