## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (CHUNK `...00035-of-00078`)

- **Purpose**
  - This chunk is part of OpenSSL EVP KAT-style verification data for **SLH-DSA** signature verification.
  - It focuses on **negative verification cases** (`Result = VERIFY_ERROR`) where message/signature data is intentionally modified.

- **Important symbols/configuration seen**
  - `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
  - `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-id>`: selects algorithm + named key fixture.
  - `PublicKeyRaw = <key-id>:SLH-DSA-SHA2-256f:<hex>`: embeds raw public key material.
  - `Input = <hex>` and `Output = <hex>`: very large message/signature-related blobs used by the EVP test parser.
  - `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: harness controls for deterministic hex handling/encoding behavior.
  - Comment markers indicate mutation classes, e.g. `# modified message`, `# modified signature - R`, `# modified signature - SIGHT`.

- **Dependencies**
  - Depends on OpenSSL’s EVP test infrastructure (the `evp_test` parser/executor used by `30-test_evp_data` recipes).
  - Depends on provider support for `SLH-DSA-SHA2-256f` and corresponding EVP_PKEY verify path.
  - Version/FIPS gating implies dependency on runtime/provider configuration matching `FIPSversion`.

- **Integration role**
  - Serves as regression and conformance coverage for **rejecting tampered inputs** in post-quantum signature verification.
  - Helps ensure verify failures are consistent across provider/FIPS paths and key variants (`..._204`, `..._205`, `..._206` in this chunk).

- **Risks / maintenance concerns**
  - Extremely large inline hex vectors are hard to audit manually and easy to damage via whitespace/line-wrap edits.
  - Minor label typos/comments (for example `SIGHT`) can confuse intent during review.
  - Heavy dependence on parser exactness means formatting mistakes may produce misleading failures unrelated to crypto logic.

- **Study notes**
  - Treat this as **data-driven tests**, not algorithm code; value is in mutation intent + expected result.
  - For deeper analysis, map each mutation label to the exact field changed (message vs signature component) and confirm the harness interprets `Input`/`Output` as intended for SLH-DSA verify cases.
