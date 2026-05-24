# Research: sources/security/openssl/test/recipes/30-test_evp_data/evpciph_rc4_stitched.txt

Source group: `group-027161-cdff16435b37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [evpciph_cast5.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_cast5.txt)
- **Purpose:** EVP cipher regression vectors for CAST5, mainly legacy-provider coverage.
- **Important fields:** `Availablein=legacy`, `Cipher` (`CAST5-CBC/CFB/OFB/ECB`), `Key`, `IV`, `Plaintext`, `Ciphertext`; RFC2144 ECB cases included.
- **Dependencies:** Requires legacy provider; parsed by EVP test recipe stanza format.
- **Integration role:** Confirms provider migration compatibility and mode behavior parity against known vectors (pyca + RFC vectors).
- **Risks/study notes:** Mostly positive-path vectors; no explicit failure stanzas here, so error-path behavior is validated elsewhere.

### [evpciph_chacha.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_chacha.txt)
- **Purpose:** Comprehensive ChaCha20 and ChaCha20-Poly1305 test corpus (RFC7539 + long continuity/self-generated vectors).
- **Important fields:** `NextIV` sequencing (counter progression), AEAD fields (`AAD`, `Tag`), negative results (`INVALID_IV_LENGTH`, `CIPHERFINAL_ERROR`), long-stream multi-block cases.
- **Dependencies:** EVP cipher + AEAD controls; parser must accept very large hex payloads and mixed hex casing.
- **Integration role:** Verifies counter/nonce handling, keystream continuity across long outputs, AEAD tag validation, and policy change “truncated IV no longer allowed”.
- **Risks/study notes:** Very large vectors are brittle to manual edits; some entries intentionally probe boundary and failure semantics, so copy/paste drift can silently break expectations.

### [evpciph_des.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_des.txt)
- **Purpose:** Legacy DES/3DES-family smoke/regression vectors from classic sources (`destest`, FIPS PUB 81).
- **Important fields:** `Availablein=legacy`, modes `DES-ECB/CBC/CFB/CFB8`, `DES-EDE3-CFB1`, `DESX-CBC`; includes `Operation=DECRYPT` and `NextIV`.
- **Dependencies:** Legacy provider algorithms (DES family).
- **Integration role:** Maintains old-cipher compatibility and mode-specific feedback-chain checks.
- **Risks/study notes:** Security-obsolete primitives are intentionally still tested for backward compatibility, not for modern recommendation.

### [evpciph_des3_common.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_des3_common.txt)
- **Purpose:** DES-EDE/EDE3 behavior across default/fips providers with version-gated expectations.
- **Important fields:** `FIPSversion` gates, `Result=CIPHERINIT_ERROR` for disallowed FIPS operations, `Unapproved=1`, `CtrlInit=encrypt-check:0`.
- **Dependencies:** EVP FIPS indicator framework and provider policy enforcement (not just algorithm correctness).
- **Integration role:** Validates both hard-fail policy and “allowed but flagged unapproved” indicator pathways in newer FIPS versions.
- **Risks/study notes:** Version-conditional tests can flip behavior across releases; this file is policy-sensitive and likely high churn.

### [evpciph_idea.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_idea.txt)
- **Purpose:** Large IDEA legacy vector suite (`CBC/ECB/OFB/CFB`) from pyca and historical sources.
- **Important fields:** `Availablein=legacy`, broad key/plaintext length variation, many block/multiblock vectors.
- **Dependencies:** Legacy provider + EVP test parser robustness for dense datasets.
- **Integration role:** Ensures IDEA implementation parity and protects against regressions in mode logic.
- **Risks/study notes:** File is huge and repetition-heavy; high risk of transcription errors during manual maintenance.

### [evpciph_rc2.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_rc2.txt)
- **Purpose:** RC2 mode/effective-key-bits equivalence tests, including generated vectors from deprecated code.
- **Important fields:** `KeyBits` coverage (`63`, etc.), multiple modes (`ECB/CBC/CFB/OFB`, `RC2-40/64-CBC`), `INVALID_IV_LENGTH` negative case.
- **Dependencies:** Legacy provider; RC2-specific effective key length control path.
- **Integration role:** Confirms new provider implementation remains byte-for-byte compatible with legacy behavior.
- **Risks/study notes:** Since some vectors are OpenSSL-generated (not external standards), they validate compatibility, not independent correctness.

### [evpciph_rc4.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_rc4.txt)
- **Purpose:** RC4 keystream regression vectors (including RFC6229 subset).
- **Important fields:** `RC4` and `RC4-40`, varying key lengths including self-generated long-key case.
- **Dependencies:** Legacy provider stream cipher path.
- **Integration role:** Guards stream state/key scheduling behavior and legacy naming variants.
- **Risks/study notes:** RC4 is deprecated/insecure; tests are compatibility-only.

### [evpciph_rc4_stitched.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_rc4_stitched.txt)
- **Purpose:** TLS-style `RC4-HMAC-MD5` “stitched” cipher tests.
- **Important fields:** Dual keys (`Key`, `MACKey`), `TLSAAD`, `TLSVersion`, separate `Operation=ENCRYPT/DECRYPT` entries due AAD length differences.
- **Dependencies:** Legacy provider + TLS record-format-aware EVP path.
- **Integration role:** Validates combined cipher+MAC interop behavior used by old TLS stacks.
- **Risks/study notes:** Very protocol-coupled; small metadata mistakes (`TLSAAD` length/value) can invalidate expected ciphertext.

### [evpciph_rc5.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_rc5.txt)
- **Purpose:** RC5 legacy compatibility tests across modes and configurable rounds.
- **Important fields:** `Rounds` control (`8`, `16`, invalid `9`), multiple key sizes, `Result=INVALID_ROUNDS`.
- **Dependencies:** Legacy provider RC5 implementation with control parsing.
- **Integration role:** Confirms both nominal outputs and parameter validation behavior.
- **Risks/study notes:** Includes self-generated vectors, so trust model is implementation-compatibility rather than external standard proof.

### [evpciph_seed.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_seed.txt)
- **Purpose:** SEED vectors from RFC4196/RFC4269 plus extensive pyca-derived CFB/OFB coverage.
- **Important fields:** `SEED-CBC/ECB/CFB/OFB`, explicit encrypt/decrypt ECB pairs, many `NextIV` checks.
- **Dependencies:** Legacy provider algorithm support and IV/state update semantics.
- **Integration role:** Cross-validates block and stream-like mode behavior for SEED across data lengths.
- **Risks/study notes:** Large, repetitive dataset; good for regression depth, but expensive to maintain manually.

### [evpciph_sm4.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_sm4.txt)
- **Purpose:** Modern SM4 coverage including classic modes and AEAD/XTS.
- **Important fields:** `SM4-ECB/CBC/OFB/CFB/CTR/GCM/CCM/XTS`, `AAD`/`Tag` for AEAD, `XTSStandard` toggle (`GB` vs `IEEE`) with distinct ciphertext.
- **Dependencies:** Default provider SM4 support plus XTS-standard selection control.
- **Integration role:** Ensures conformance across regional standard differences and mode families.
- **Risks/study notes:** Mixed-case hex appears; parser must be case-insensitive and strict on byte lengths.

### [evpencod.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpencod.txt)
- **Purpose:** Base64 encoder/decoder correctness and robustness tests.
- **Important fields:** `Encoding=canonical|valid|invalid`, padding/newline rules, malformed bytes, CVE-2015-0292 regression case, `B64_EOF ('-')` behavior.
- **Dependencies:** EVP encoding subsystem, not cipher/KDF providers.
- **Integration role:** Verifies strict/canonical output plus tolerant-but-safe decode acceptance rules.
- **Risks/study notes:** Security-sensitive parser edge cases; easy to regress with permissiveness changes.

### [evpkdf_argon2.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_argon2.txt)
- **Purpose:** Argon2d/i/id derivation vectors plus parameter-constraint failure tests.
- **Important fields:** `Ctrl.*` knobs (`lanes`, `threads`, `iter`, `memcost`, `salt`, `pass`, `secret`, `ad`, `version`, `size`, `early_clean`), expected `KDF_CTRL_ERROR`/`KDF_DERIVE_ERROR`.
- **Dependencies:** Argon2 KDF implementation and control validation logic.
- **Integration role:** Validates deterministic outputs, threading behavior, and RFC-like bounds enforcement.
- **Risks/study notes:** Includes intentionally invalid control combinations; some malformed-looking control lines are likely deliberate parser/validation probes.

### [evpkdf_hkdf.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_hkdf.txt)
- **Purpose:** HKDF test matrix (RFC5869, SHA1/SHA256, fixed-digest variants, FIPS policy cases).
- **Important fields:** `Ctrl.mode` (`EXTRACT_ONLY`, `EXPAND_ONLY`, `EXTRACT_AND_EXPAND`), multi-`Ctrl.info` concatenation, `Availablein`, `FIPSversion`, `Unapproved`, `Reason`.
- **Dependencies:** HKDF EVP_KDF interface, digest fetch rules, FIPS indicator and policy checks.
- **Integration role:** Confirms correctness, mode semantics, missing-input handling, digest restrictions (e.g., XOF rejection), and new fixed-digest aliases (`HKDF-SHA256/384/512`).
- **Risks/study notes:** Policy-gated expectations may vary by module version; high-value file for compatibility and compliance regression detection.

### [evpkdf_hmac_drbg.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_hmac_drbg.txt)
- **Purpose:** `HMAC-DRBG-KDF` derivation tests using known entropy/nonce inputs.
- **Important fields:** `Ctrl.hexentropy`, `Ctrl.hexnonce`, digest selection, missing-input failures, XOF-digest rejection.
- **Dependencies:** KDF wrapper around DRBG derivation path plus digest policy checks.
- **Integration role:** Ensures deterministic derivation and required-input enforcement.
- **Risks/study notes:** Positive vectors are derived from another internal test corpus; independence from external standard vectors is limited.

### [evpkdf_ikev2.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_ikev2.txt)
- **Purpose:** Extensive IKEv2 KDF validation for GEN, DKM, Child SA/DH, and rekey flows, including ACVP-style vectors.
- **Important fields:** `FIPSversion>=4.1.0`, `Ctrl.mode` (`0/1/2`), nonces (`ni`,`nr`), `secret`, SPI values, seed/key fields, many negative tests with explicit `Reason`.
- **Dependencies:** New IKEV2KDF implementation, strict parameter gating, FIPS build/version behavior.
- **Integration role:** High-coverage protocol KDF conformance + robust error-path verification for malformed/missing inputs.
- **Risks/study notes:** Very large vectors and many similarly named controls (`hexni` vs `ni`, etc.) increase maintenance risk; strongest candidate for automated linting of stanza schema consistency.

