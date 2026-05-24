## CHUNK Notes: `sources/security/openssl/test/recipes/10-test_bn_data/bnmod.txt` (chunk 1 of 2)

- **Purpose:** Data-only test vector file for OpenSSL BN modular multiplication validation. Header states invariant: `A * B = ModMul (mod M)` and `0 <= ModMul < M`.
- **Key symbols/format:**
  - `Title = ModMul tests`
  - Repeating triplets: `ModMul = <hex>`, `A = <hex or -hex>`, `B = <hex or -hex>`, `M = <hex>`.
  - Hex values are unprefixed (`0x` not used); negative operands are encoded with a leading `-`.
- **Configuration characteristics:**
  - Large-volume corpus with varied operand sizes and signs.
  - Long runs reuse one modulus `M` for many vectors, then switch to another modulus block (seen at least for moduli starting `c462...`, `8e2b...`, `b18a...`), likely to stress behavior under fixed-modulus workloads.
- **Dependencies:** Consumed by the OpenSSL BN test harness in recipe area `10-test_bn_data`; relies on parser support for key/value records and signed hex integers.
- **Integration role:** Feeds deterministic regression tests for bigint arithmetic internals (`BN_mod_mul`-style paths), including sign handling, normalization, and reduction correctness.
- **Risks if edited:**
  - Any typo in hex digits or sign flips silently invalidates expected results.
  - Record ordering/format deviations can break parser ingestion.
  - Chunk is partial; cross-record integrity must be checked against chunk 2 before making conclusions about file completeness.
- **Study notes:**
  - Good target for parser/loader robustness checks (negative inputs, very large operands, repeated modulus blocks).
  - Useful for tracing failures: each case is self-contained and can be replayed as `(A, B, M) -> ModMul`.

