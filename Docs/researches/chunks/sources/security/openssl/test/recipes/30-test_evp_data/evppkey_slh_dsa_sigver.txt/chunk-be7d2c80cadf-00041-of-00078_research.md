## Chunk Notes: `evppkey_slh_dsa_sigver.txt` (partial view)

### Purpose
This chunk is negative verification test data for **SLH-DSA-SHAKE-192f** in OpenSSL EVP data tests.  
It encodes cases where signature verification is expected to fail (`Result = VERIFY_ERROR`).

### Important symbols/configuration
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS/provider versions that include this algorithm support.
- `Verify-Message-Public = SLH-DSA-SHAKE-192f:<key-id>`: selects verify operation + key reference.
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-192f:<hex>`: inline raw public key material.
- `Input = <hex>`: message bytes (hex-encoded).
- `Output = <hex>`: signature bytes (hex-encoded) used for verify.
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy control for harness behavior/reproducibility.
- `Ctrl = message-encoding:0`: explicit message encoding mode.
- `Result = VERIFY_ERROR`: expected outcome for these malformed/tampered cases.

### Observed cases in this chunk
- `# modified message` with key `SLH_DSA_SHAKE_192f_228` → verify must fail.
- `# invalid signature - too large` with key `..._229` → verify must fail.
- `# modified signature - R` with key `..._230` → verify must fail.

### Dependencies / integration role
- Consumed by OpenSSL EVP test harness (recipe `30-test_evp_data`).
- Exercises provider-side SLH-DSA verify path, especially reject-path correctness.
- Helps ensure strict signature validation (size/structure/content checks), not only happy-path acceptance.

### Risks / gotchas
- This is a **mid-file chunk**: it starts with raw hex continuation, so stanza boundaries before this excerpt are missing.
- Very large vectors increase parsing/runtime cost and can make failures hard to localize.
- If `FIPSversion` gating or algorithm naming drifts, tests may silently skip instead of failing.
- Mutation labels (`modified message`, `modified signature - R`) should stay aligned with actual mutated field; mismatches reduce diagnostic value.

### Study notes
- Treat each stanza as: key setup + controls + `Input/Output` + expected `Result`.
- When debugging failures, first confirm parser alignment (hex length, stanza separation, key-id references).
- For deeper understanding, compare these negative stanzas against adjacent valid-signature stanzas in the same file.
