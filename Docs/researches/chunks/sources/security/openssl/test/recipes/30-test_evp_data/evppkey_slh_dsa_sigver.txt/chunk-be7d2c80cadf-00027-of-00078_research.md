### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `...00027/00078`)

This chunk is a **partial slice of SLH-DSA verify vectors** for `SLH-DSA-SHA2-128f`, containing both positive and negative verification cases.

- **Purpose**
  - Feed deterministic EVP verify tests with large fixed hex vectors (message/signature/public key).
  - Validate both acceptance of known-good signatures and rejection of malformed/tampered signatures.

- **Important symbols / configuration**
  - `PublicKeyRaw = <label>:<paramset>:<hexpk>` defines a reusable raw public key fixture.
  - `Verify-Message-Public = <paramset>:<label>` binds verify operation to that key.
  - `Input = ...` and `Output = ...` are message/signature hex payloads used by the verify test.
  - `Ctrl = message-encoding:0` indicates raw-message mode (no pre-hash mode in this case).
  - `Ctrl = hextest-entropy:...` provides fixed entropy input used by the test harness path.
  - `FIPSversion = >=3.5.0` gates execution to newer FIPS-capable builds.
  - `Result = VERIFY_ERROR` marks expected-failure cases.
  - Inline reasons/comments in this chunk include:
    - valid signature (should pass),
    - modified signature (`SIGHT`, `SIGFORS`),
    - invalid signature size (too large / too small).

- **Dependencies**
  - Consumed by OpenSSL EVP data-test machinery (`30-test_evp_data` recipe / `evp_test` parser).
  - Depends on provider-side SLH-DSA verify implementation and control-string handling.

- **Integration role**
  - Regression coverage for:
    - core SLH-DSA verify correctness,
    - signature-structure tamper detection,
    - boundary checks on signature length,
    - stable behavior under raw-message encoding mode.

- **Risks / maintenance concerns**
  - Extremely large inline hex literals are fragile (copy/edit corruption risk, hard diffs/reviews).
  - Partial FIPS-version gating can hide regressions on older build matrices.
  - Dense repetitive blocks make accidental key/label mismatch easy during manual edits.

- **Study notes**
  - For debugging, track failures by test label suffixes (`..._177` to `..._182` in this slice).
  - Negative cases here are valuable for distinguishing parser/size failures vs cryptographic verify failures.
  - This chunk starts mid-stream (first visible data appears to be tail content from a prior block), so full-case context requires adjacent chunks.

Reference used for field semantics:  
- https://sources.debian.org/src/openssl/3.5.5-1/test/slhdsa_parse.py
