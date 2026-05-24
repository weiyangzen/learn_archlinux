### `evppkey_slh_dsa_siggen.txt` (chunk `00033/00080`) research notes

- **Purpose**
  - This chunk is a large block of **EVP test vectors** for `SLH-DSA-SHAKE-256s` signature generation in OpenSSL’s `30-test_evp_data` suite.
  - It encodes deterministic sign cases with fixed private keys, messages, and expected signatures.

- **Visible record structure / important symbols**
  - `Ctrl = deterministic:1` forces reproducible signing output.
  - `Ctrl = message-encoding:1` indicates binary message handling encoded as hex text in-file.
  - `Ctrl = hexcontext-string:...` supplies per-test deterministic context/domain-separation input.
  - `PrivateKeyRaw = <test-id>:SLH-DSA-SHAKE-256s:<hex>` defines raw private key material plus a named key id (e.g., `_254`, `_255`, `_256`, `_257`).
  - `FIPSversion = >=3.5.0` gates these vectors to supported FIPS-capable builds/versions.
  - `Sign-Message = SLH-DSA-SHAKE-256s:<key-id>` defines the operation under test.
  - `Extended-Test = 1` marks heavy/extended vectors.
  - `Input = <hex>` is message bytes.
  - `Output = <hex>` is expected signature bytes.

- **Chunk-local observations**
  - Contains complete cases for `SLH_DSA_SHAKE_256s_254` through `_256`, and begins `_257`.
  - Starts and ends mid-stream (chunk boundary), so the very first/last hex blocks are partial from adjacent records.

- **Dependencies / integration role**
  - Depends on OpenSSL EVP test harness parsing this recipe format (the `evp_test`-style data runner used by `30-test_evp_data` recipes).
  - Depends on provider/algorithm availability for `SLH-DSA-SHAKE-256s`, and version gating via `FIPSversion`.
  - Acts as a regression oracle: implementation must produce exactly these signatures under deterministic controls.

- **Risks / maintenance concerns**
  - Extremely long single-line hex payloads are fragile to accidental edits/line-wrap corruption.
  - Deterministic-output tests can fail from subtle control-path changes (context handling, encoding, key parse rules) even when core math is correct.
  - Name coupling risk: mismatches between `PrivateKeyRaw` ids and `Sign-Message` references will silently invalidate intent.
  - Partial/chunked review makes it easy to miss record separators or malformed boundaries.

- **Study notes**
  - For understanding semantics, map one full record end-to-end in the complete file (outside this chunk) to confirm parser behavior.
  - Verify how `hexcontext-string` and `message-encoding` are consumed in the EVP test engine; these are likely the most behavior-sensitive knobs in this data block.
