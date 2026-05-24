# Research: sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-1024-oqskeypair.pem

Source group: `group-027140-8afc032d2eb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [ct-1024.dat](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/ct-1024.dat)
- **Purpose:** Raw ML-KEM-1024 ciphertext test vector.
- **Symbols/config:** Opaque binary payload (no framing); paired with `ss-1024.dat` and 1024 private keys.
- **Dependencies/integration/risk/study:** Consumed by ML-KEM codec/decap tests; byte-exact integrity is critical (newline/transcoding corruption will break deterministic checks).

### [ct-512.dat](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/ct-512.dat)
- **Purpose:** Raw ML-KEM-512 ciphertext vector.
- **Symbols/config:** Binary blob only; no metadata in-file.
- **Dependencies/integration/risk/study:** Used with 512-key fixtures and `ss-512.dat`; treat as immutable KAT artifact.

### [ct-768.dat](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/ct-768.dat)
- **Purpose:** Raw ML-KEM-768 ciphertext vector.
- **Symbols/config:** Opaque bytes.
- **Dependencies/integration/risk/study:** Feeds 768 decapsulation/codec assertions; length/content mismatches indicate parser/encoding regressions.

### [ml-kem.cnf](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/ml-kem.cnf)
- **Purpose:** OpenSSL provider config used by the ML-KEM codec tests.
- **Symbols/config:** `openssl_conf`, `providers_sect`, `ml_kem_sect`, `retain_seed = $ENV::RETAIN_SEED`; applies ML-KEM setting to both `default` and `base` providers.
- **Dependencies/integration/risk/study:** Depends on provider-based OpenSSL init path; behavior changes with `RETAIN_SEED` environment value, so test reproducibility depends on env control.

### [prv-1024-bare-priv.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-1024-bare-priv.pem)
- **Purpose:** PKCS#8 PEM private key fixture for ML-KEM-1024, “bare private” variant.
- **Symbols/config:** Encoded private component; no human-readable field labels in-file.
- **Dependencies/integration/risk/study:** Used to verify private-key decode/encode paths; compare against `prv-1024-priv.txt` for byte-level field meaning (`dk`/`ek`).

### [prv-1024-bare-seed.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-1024-bare-seed.pem)
- **Purpose:** ML-KEM-1024 private key fixture carrying only seed material.
- **Symbols/config:** Compact PKCS#8 payload; corresponds to deterministic seed `00..3f`.
- **Dependencies/integration/risk/study:** Exercises seed-only reconstruction logic; failures often indicate seed-retention or expansion-path bugs.

### [prv-1024-oqskeypair.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-1024-oqskeypair.pem)
- **Purpose:** Interop-style ML-KEM-1024 keypair fixture (OQS-style naming).
- **Symbols/config:** Larger PEM payload than “priv-only”; appears to embed full keypair representation.
- **Dependencies/integration/risk/study:** Useful for compatibility tests across key encodings; risk is assuming identical layout with OpenSSL-native variants.

### [prv-1024-priv-only.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-1024-priv-only.pem)
- **Purpose:** ML-KEM-1024 private-key-only encoding fixture.
- **Symbols/config:** PKCS#8 private payload without explicit seed block.
- **Dependencies/integration/risk/study:** Confirms parser behavior when only private material is present; cross-check with `prv-1024-seed-priv.pem` to isolate seed effects.

### [prv-1024-priv.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-1024-priv.txt)
- **Purpose:** Human-readable oracle for ML-KEM-1024 private key internals.
- **Symbols/config:** Explicit `dk` and `ek` hex dumps.
- **Dependencies/integration/risk/study:** Used for manual verification and debugging encode/decode drift; safest reference when PEM decoding is ambiguous.

### [prv-1024-seed-only.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-1024-seed-only.pem)
- **Purpose:** Seed-only private key fixture for ML-KEM-1024.
- **Symbols/config:** Contains deterministic seed (matches `prv-1024-seed.txt`).
- **Dependencies/integration/risk/study:** Validates key regeneration from seed; regression risk if provider ignores/strips seed.

### [prv-1024-seed-priv.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-1024-seed-priv.pem)
- **Purpose:** ML-KEM-1024 private key containing both seed and expanded private data.
- **Symbols/config:** Hybrid representation, larger than seed-only/priv-only.
- **Dependencies/integration/risk/study:** Core fixture for round-trip codec tests with seed retention on; useful for checking canonicalization rules.

### [prv-1024-seed.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-1024-seed.txt)
- **Purpose:** Human-readable ML-KEM-1024 seed-based private-key breakdown.
- **Symbols/config:** `seed` (`00..3f`), `dk`, and `ek` fields.
- **Dependencies/integration/risk/study:** Best file for understanding derived-key relationships; use to validate whether seed and expanded fields stay consistent.

### [prv-512-bare-priv.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-512-bare-priv.pem)
- **Purpose:** ML-KEM-512 “bare private” PKCS#8 fixture.
- **Symbols/config:** Private component encoding for 512 parameter set.
- **Dependencies/integration/risk/study:** Tests same code path as 768/1024 but size-specific; catches parameter-size handling errors.

### [prv-512-bare-seed.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-512-bare-seed.pem)
- **Purpose:** ML-KEM-512 seed-only private key fixture.
- **Symbols/config:** Compact seed encoding.
- **Dependencies/integration/risk/study:** Used to verify deterministic expansion for 512; compare against `prv-512-seed.txt`.

### [prv-512-oqskeypair.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-512-oqskeypair.pem)
- **Purpose:** OQS-labeled ML-KEM-512 keypair fixture.
- **Symbols/config:** Extended payload likely carrying full pair state.
- **Dependencies/integration/risk/study:** Interop regression sentinel; risk is serializer differences between OQS/OpenSSL expectations.

### [prv-512-priv-only.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-512-priv-only.pem)
- **Purpose:** ML-KEM-512 private-only encoding.
- **Symbols/config:** PKCS#8 without explicit seed field.
- **Dependencies/integration/risk/study:** Confirms decode works when only expanded private component exists.

### [prv-512-priv.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-512-priv.txt)
- **Purpose:** Readable ML-KEM-512 private-key oracle.
- **Symbols/config:** `dk` and `ek` byte dumps.
- **Dependencies/integration/risk/study:** High-value debug source for byte-for-byte comparison with PEM-derived output.

### [prv-512-seed-only.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-512-seed-only.pem)
- **Purpose:** Seed-only ML-KEM-512 private fixture.
- **Symbols/config:** Deterministic 64-byte seed encoding.
- **Dependencies/integration/risk/study:** Used in tests that toggle seed retention and regeneration behavior.

### [prv-512-seed-priv.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-512-seed-priv.pem)
- **Purpose:** ML-KEM-512 private key with both seed and private data present.
- **Symbols/config:** Hybrid representation for codec round-trip coverage.
- **Dependencies/integration/risk/study:** Useful for checking whether writer preserves both components under config switches.

### [prv-512-seed.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-512-seed.txt)
- **Purpose:** Readable ML-KEM-512 seed/private decomposition.
- **Symbols/config:** `seed`, `dk`, `ek`.
- **Dependencies/integration/risk/study:** Primary study file for field semantics and deterministic derivation checks.

### [prv-768-bare-priv.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-768-bare-priv.pem)
- **Purpose:** ML-KEM-768 bare private PKCS#8 fixture.
- **Symbols/config:** Private-material-only encoding for 768 set.
- **Dependencies/integration/risk/study:** Exercises 768-specific size handling and buffer bounds in codec code.

### [prv-768-bare-seed.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-768-bare-seed.pem)
- **Purpose:** ML-KEM-768 seed-only private fixture.
- **Symbols/config:** Compact seed payload.
- **Dependencies/integration/risk/study:** Validates deterministic key expansion and seed serialization.

### [prv-768-oqskeypair.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-768-oqskeypair.pem)
- **Purpose:** OQS-labeled ML-KEM-768 keypair fixture.
- **Symbols/config:** Large PKCS#8 body; appears to include full pair-style data.
- **Dependencies/integration/risk/study:** Interop coverage for alternative key layout expectations.

### [prv-768-priv-only.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-768-priv-only.pem)
- **Purpose:** ML-KEM-768 private-only fixture.
- **Symbols/config:** No explicit seed block.
- **Dependencies/integration/risk/study:** Complements seed-inclusive variants to ensure decode/encode path parity.

### [prv-768-priv.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-768-priv.txt)
- **Purpose:** Readable ML-KEM-768 private key oracle.
- **Symbols/config:** `dk` and `ek` hex sections.
- **Dependencies/integration/risk/study:** Manual ground truth for troubleshooting serializer differences.

### [prv-768-seed-only.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-768-seed-only.pem)
- **Purpose:** Seed-only ML-KEM-768 PKCS#8 key.
- **Symbols/config:** Deterministic seed encoded.
- **Dependencies/integration/risk/study:** Used to test regeneration-only workflows.

### [prv-768-seed-priv.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-768-seed-priv.pem)
- **Purpose:** ML-KEM-768 combined seed + private material fixture.
- **Symbols/config:** Hybrid private key encoding.
- **Dependencies/integration/risk/study:** Important for testing `retain_seed`-sensitive codec behavior.

### [prv-768-seed.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/prv-768-seed.txt)
- **Purpose:** Human-readable ML-KEM-768 field dump.
- **Symbols/config:** `seed`, `dk`, `ek`.
- **Dependencies/integration/risk/study:** Best for studying how fixed seed maps to derived private/public components.

### [pub-1024.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/pub-1024.pem)
- **Purpose:** ML-KEM-1024 public key fixture (SPKI PEM).
- **Symbols/config:** Encoded public component corresponding to 1024 private vectors.
- **Dependencies/integration/risk/study:** Used for public-key import/export and pair-consistency checks.

### [pub-512.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/pub-512.pem)
- **Purpose:** ML-KEM-512 public key fixture.
- **Symbols/config:** SPKI PEM.
- **Dependencies/integration/risk/study:** Validates 512 public codec path and pairing with 512 private fixtures.

### [pub-768.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/pub-768.pem)
- **Purpose:** ML-KEM-768 public key fixture.
- **Symbols/config:** SPKI PEM representation.
- **Dependencies/integration/risk/study:** Used in encode/decode and keypair consistency assertions for 768 set.

### [ss-1024.dat](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/ss-1024.dat)
- **Purpose:** Expected shared secret output for ML-KEM-1024 vector.
- **Symbols/config:** Short opaque binary secret.
- **Dependencies/integration/risk/study:** Compared against decapsulation output from `ct-1024.dat`; any byte drift indicates cryptographic or codec regression.

### [ss-512.dat](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/ss-512.dat)
- **Purpose:** Expected shared secret for ML-KEM-512.
- **Symbols/config:** Raw binary secret bytes.
- **Dependencies/integration/risk/study:** Deterministic KAT comparator for 512 decapsulation path.

### [ss-768.dat](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/15-test_ml_kem_codecs_data/ss-768.dat)
- **Purpose:** Expected shared secret for ML-KEM-768.
- **Symbols/config:** Raw secret blob.
- **Dependencies/integration/risk/study:** Final-output oracle in 768 test flow; treat as immutable binary fixture.

