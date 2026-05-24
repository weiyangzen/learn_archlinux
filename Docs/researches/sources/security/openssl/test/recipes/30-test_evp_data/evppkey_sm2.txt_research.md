# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_sm2.txt

Source group: `group-027171-c27c47ebf697`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [evppkey_sm2.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_sm2.txt)

**Purpose**
- EVP data-driven test recipe for SM2 `EVP_PKEY` behavior in OpenSSL.
- Covers positive and negative paths for `Verify`, `Decrypt`, `Sign`, and `KeyGen`.

**Important symbols/configuration**
- `Title` blocks segment scenarios: core SM2 tests, keygen, XOF rejection, and additional signing vectors.
- Named keys: `SM2_key1`, `SM2_key2` (embedded PKCS#8 private keys), plus generated `SM2_genkey1/2`.
- Controls: `Ctrl = digest:SM3` (expected path), `digest:SHA512` (expected control error), `digest:SHAKE128` (expected key op error), `group:sm2` for keygen.
- Expected failures are explicit via `Result = PKEY_CTRL_ERROR`, `KEYOP_ERROR`, `KEYOP_MISMATCH`.
- `Test-Entropy` forces deterministic nonce/entropy for reproducible signature vectors.

**Dependencies**
- OpenSSL EVP test harness parser for recipe keywords and stanza format.
- SM2 asymmetric implementation, SM3 digest integration, ASN.1/DER signature and ciphertext decoding.
- RNG test hook used by `Test-Entropy`.

**Integration role**
- Regression guard for SM2 provider/core behavior, including edge parsing cases in SM2 ciphertext (`C1x/C1y` shorter/longer than 32-byte nominal size).
- Verifies both functional outcomes (known plaintext/signatures) and API contract errors for unsupported digest controls.

**Risks / caveats**
- Vector brittleness: byte-exact signature outputs can fail if nonce derivation/provider internals change.
- One `Sign` test is intentionally “fake” (`KEYOP_MISMATCH`), so it checks operation success path only, not cryptographic validity.
- Static private keys are test fixtures; safe in test context but unsuitable outside it.
- Minor comment typo (`valuey`) may reduce clarity but not behavior.

**Study notes**
- File format is stanza-based: operation keyword starts a test; blank line terminates it.
- Good reference for how OpenSSL expects SM2 digest policy: SM3 allowed, SHAKE XOF rejected, and some digest controls rejected at PKEY control layer.
- Includes deterministic cross-key comparisons: same entropy/message can yield same `r` but different `s`, useful for debugging SM2 signing math paths.

