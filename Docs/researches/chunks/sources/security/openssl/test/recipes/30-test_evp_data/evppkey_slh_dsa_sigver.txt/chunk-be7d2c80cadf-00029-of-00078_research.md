### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80...00029`)
**Purpose**
- This chunk is negative-test vector data for SLH-DSA signature verification (parameter set `SLH-DSA-SHA2-192f`), targeting failure paths (`VERIFY_ERROR`) in OpenSSL EVP/FIPS testing.

**Important symbols / configuration seen**
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-192f:<hex>`: defines named raw public keys.
- `FIPSversion = >=3.5.0`: gates these cases to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHA2-192f:<alias>`: verification operation bound to key alias.
- `Input = <hex>`, `Output = <hex>`: message/signature payload fields used by the harness.
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy/control input for test reproducibility.
- `Ctrl = message-encoding:0`: explicit encoding mode for message handling in this set.
- `Result = VERIFY_ERROR`: expected outcome for each shown case.
- Case labels in comments include:
  - `# invalid signature - too small`
  - `# modified signature - SIGHT`
  - `# modified message`

**Dependencies**
- Parsed and executed by OpenSSL EVP test infrastructure (`30-test_evp_data` recipe flow).
- Depends on SLH-DSA verification support and FIPS/provider behavior matching the vector format and controls.

**Integration role**
- Acts as data-driven regression coverage for rejection behavior:
  - undersized signature input,
  - tampered signature,
  - tampered message.
- Confirms verifier does not accept malformed/modified tuples for `SHA2-192f`.

**Risks / maintenance concerns**
- Extremely large inline hex blocks are fragile: easy to corrupt during edits/rebases.
- Case intent is comment-driven; accidental field swaps (`Input`/`Output`) would be hard to spot.
- FIPS version gating can reduce coverage on older CI environments.
- `SIGHT` tag meaning is not self-explained in-file, which can slow triage.

**Study notes**
- Treat one case as the block from a comment (or `PublicKeyRaw`) through its `Result`.
- In this chunk, all visible scenarios are expected failures; no success baseline is shown here.
- Useful follow-up: compare nearby chunks with different `message-encoding` values to understand encoding-mode impact.
