## `evppkey_slh_dsa_sigver.txt` (chunk `...00076-of-00078`)

- **Purpose:** This chunk is a data-driven verification corpus for `SLH-DSA-SHAKE-256s` in OpenSSL EVP tests, focused on signature verification behavior (both pass and fail paths) under FIPS-gated conditions.
- **Key test directives present:**
  - `FIPSversion = >=3.5.0` gates cases to newer/FIPS-capable builds.
  - `PublicKeyRaw = <label>:SLH-DSA-SHAKE-256s:<hex>` defines named raw public keys.
  - `Verify-Message-Public = SLH-DSA-SHAKE-256s:<label>` selects verify operation + key.
  - `Input = <hex>` and `Output = <hex>` carry large message/signature payloads (EVP test harness consumes both for verification scenarios).
  - `Result = VERIFY_ERROR` marks expected failures.
  - `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0` set deterministic/format controls for parser behavior.
- **Observed scenario types in this chunk:**
  - Modified-message verification failure (`VERIFY_ERROR`).
  - Invalid signature length (“too small”) failure (`VERIFY_ERROR`).
  - A labeled valid signature/message case expected to verify successfully.
- **Dependencies and integration role:**
  - Consumed by OpenSSL’s EVP data-test framework (`test/recipes/30-test_evp_data` pipeline).
  - Depends on SLH-DSA algorithm availability and FIPS/provider feature set in the tested build.
  - Integrates as regression coverage for PQ signature verification correctness and strict rejection cases.
- **Risks / maintenance concerns:**
  - Extremely large hex vectors are brittle; minor formatting damage can invalidate whole blocks.
  - Negative tests rely on exact `Result` annotations; accidental edits can silently invert intent.
  - FIPS version gating can hide regressions on older CI lanes if coverage is skipped.
- **Study notes:**
  - The structure is repetitive and machine-oriented; safest edits are adding/removing whole case blocks, not hand-editing long hex lines.
  - Case labels (`SLH_DSA_SHAKE_256s_495` etc.) are central for cross-referencing between `PublicKeyRaw` and `Verify-Message-Public`.

