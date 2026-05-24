### CHUNK Notes: `evppkey_slh_dsa_sigver.txt` (partial)
Source file: [sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt)

**Purpose**
- This chunk is a negative-test vector block for SLH-DSA signature verification in OpenSSL EVP tests.
- It validates that invalid signatures/messages are rejected (`Result = VERIFY_ERROR`), not accidentally accepted.

**Important symbols / configuration seen**
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHAKE-256s:<key-id>`: verification operation under test.
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-256s:<hex>`: raw public key registration.
- `Input` / `Output`: very large hex payloads used as message/signature material for verify tests.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>`: deterministic test controls/context for parser/operation behavior.
- Inline case comments indicate intent:
  - `# invalid signature - too small`
  - `# invalid signature - too large`
  - `# modified message`

**Dependencies**
- Consumed by OpenSSL’s EVP data-driven test harness (recipe `30-test_evp_data`).
- Depends on parser support for `PublicKeyRaw`, `Verify-Message-Public`, and `Ctrl` directives.
- Depends on SLH-DSA-SHAKE-256s implementation/provider availability in the tested build.

**Integration role**
- Acts as regression coverage for strict signature-length and message-integrity checks.
- Ensures verifier hard-fails malformed boundary cases across multiple key IDs (`...401` to `...404` shown here).

**Risks / maintenance concerns**
- Extremely large hex literals are typo-prone and hard to review.
- Single-character corruption can silently change test meaning.
- Version gating (`>=3.5.0`) can hide failures on older CI lanes.
- If parser behavior changes, failures may be noisy and hard to localize due to blob size.

**Study notes**
- The stanza pattern is reusable: define key → set verify op → provide input/output/context → expected result.
- For debugging failures, first confirm stanza alignment/order and that `Result = VERIFY_ERROR` matches case intent.
- Boundary-focused labels (`too small`, `too large`, `modified message`) are good anchors for quickly mapping failures to validation class.
