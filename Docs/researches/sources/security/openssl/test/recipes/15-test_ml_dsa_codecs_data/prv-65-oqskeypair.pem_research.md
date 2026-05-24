# Research: sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-65-oqskeypair.pem

Source group: `group-027139-3aa14539a7a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/ml-dsa.cnf`
- **Purpose:** Test-time OpenSSL config enabling ML-DSA provider parameters for codec tests.
- **Important symbols/config:** `openssl_conf=openssl_init`; `[ml_dsa_sect] retain_seed=$ENV::RETAIN_SEED`; both `default` and `base` provider sections map `ml-dsa` to `ml_dsa_sect`.
- **Dependencies/integration:** Consumed by OpenSSL app/test harness via `OPENSSL_CONF` or `-config`; depends on providers supporting ML-DSA controls.
- **Risks/study notes:** Behavior changes with environment (`RETAIN_SEED` set/unset); tests can silently diverge if provider loading differs.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-44-bare-priv.pem`
- **Purpose:** PKCS#8 private key test vector for ML-DSA-44 in a “bare private material” variant.
- **Important symbols/config:** PEM label `PRIVATE KEY`; DER header indicates ML-DSA-44 algorithm ID.
- **Dependencies/integration:** Used by decode/encode round-trip tests for ML-DSA-44 private-key codecs.
- **Risks/study notes:** Large opaque blob; easy to break with whitespace/line-ending edits.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-44-bare-seed.pem`
- **Purpose:** Minimal seed-based PKCS#8 vector for ML-DSA-44.
- **Important symbols/config:** Contains short deterministic seed payload (`00..1f` pattern after decode).
- **Dependencies/integration:** Validates seed-only/bare-seed decode paths.
- **Risks/study notes:** Confusable with `seed-only` variant; both are short but structurally different DER.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-44-oqskeypair.pem`
- **Purpose:** ML-DSA-44 private key vector in OQS-style keypair encoding form.
- **Important symbols/config:** Much larger than non-OQS variants; includes extra keypair material.
- **Dependencies/integration:** Interop regression vector for oqsprovider-style serialization.
- **Risks/study notes:** High chance of parser mismatch if codec expects OpenSSL-native structure only.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-44-priv-only.pem`
- **Purpose:** ML-DSA-44 PKCS#8 vector emphasizing private component only.
- **Important symbols/config:** Similar base payload to other 44 private vectors, different wrapping/options.
- **Dependencies/integration:** Exercises private-only codec branch.
- **Risks/study notes:** Easy to misclassify versus `bare-priv`; DER tags matter.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-44-priv.txt`
- **Purpose:** Human-readable hex dump reference for ML-DSA-44 private/public fields.
- **Important symbols/config:** `priv:` and `pub:` sections; canonical expected bytes.
- **Dependencies/integration:** Used for exact-value assertions and debugging failed decode tests.
- **Risks/study notes:** Manual edits are error-prone; keep synchronized with PEM vectors.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-44-seed-only.pem`
- **Purpose:** ML-DSA-44 PKCS#8 vector containing seed-only representation.
- **Important symbols/config:** Deterministic 32-byte seed embedded in key structure.
- **Dependencies/integration:** Verifies seed-retention and regeneration behavior.
- **Risks/study notes:** Test outcomes depend on `retain_seed` provider setting.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-44-seed-priv.pem`
- **Purpose:** Combined seed + expanded private representation for ML-DSA-44.
- **Important symbols/config:** Contains both seed and full private payload in one object.
- **Dependencies/integration:** Checks bidirectional conversion between compact and expanded forms.
- **Risks/study notes:** Can expose inconsistencies in canonical re-encoding order.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-44-seed.txt`
- **Purpose:** Hex reference for ML-DSA-44 seed + private + public.
- **Important symbols/config:** Explicit `seed:`, `priv:`, `pub:` sections; seed is `00..1f`.
- **Dependencies/integration:** Ground truth for deterministic key-derivation checks.
- **Risks/study notes:** Any provider algorithm drift will surface here first.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-65-bare-priv.pem`
- **Purpose:** PKCS#8 “bare private” vector for ML-DSA-65.
- **Important symbols/config:** `PRIVATE KEY` PEM; ML-DSA-65 algorithm identifier.
- **Dependencies/integration:** Same codec-path coverage as 44 set, at 65 security level.
- **Risks/study notes:** Large corpus can mask small corruption; validate with DER tooling.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-65-bare-seed.pem`
- **Purpose:** Bare-seed private key vector for ML-DSA-65.
- **Important symbols/config:** Short deterministic seed payload form.
- **Dependencies/integration:** Tests compact key decoding and regeneration for 65 profile.
- **Risks/study notes:** Similar naming/size to `seed-only`; treat as separate format case.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-65-oqskeypair.pem`
- **Purpose:** OQS-style keypair-encoded private key vector for ML-DSA-65.
- **Important symbols/config:** Very large payload, includes additional keypair data beyond private scalar blob.
- **Dependencies/integration:** Interop codec coverage for OQS/OpenSSL boundary.
- **Risks/study notes:** Likely to fail if parser enforces strict OpenSSL-native shape.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-65-priv-only.pem`
- **Purpose:** Private-only representation vector for ML-DSA-65.
- **Important symbols/config:** Variant wrapper around same underlying deterministic test material.
- **Dependencies/integration:** Exercises private-only serialization branch at 65 level.
- **Risks/study notes:** Confusion with `bare-priv` can cause false positives in tests.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-65-priv.txt`
- **Purpose:** Hex reference for ML-DSA-65 private/public bytes.
- **Important symbols/config:** `priv:` + `pub:` canonical dumps.
- **Dependencies/integration:** Baseline for expected-value assertions in recipe scripts.
- **Risks/study notes:** Keep in sync with all 65 PEM variants.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-65-seed-only.pem`
- **Purpose:** Seed-only PKCS#8 vector for ML-DSA-65.
- **Important symbols/config:** Encodes only seed material (deterministic vector seed).
- **Dependencies/integration:** Tests whether provider can derive full key from seed.
- **Risks/study notes:** Sensitive to `retain_seed` behavior and provider defaults.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-65-seed-priv.pem`
- **Purpose:** Combined seed+private representation vector for ML-DSA-65.
- **Important symbols/config:** Contains both compact seed and expanded private data.
- **Dependencies/integration:** Round-trip/canonicalization tests across representation types.
- **Risks/study notes:** Cross-provider output differences can appear in re-encode ordering.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-65-seed.txt`
- **Purpose:** Human-readable reference for ML-DSA-65 seed/private/public.
- **Important symbols/config:** Explicit sectioned dump (`seed`, `priv`, `pub`).
- **Dependencies/integration:** Deterministic derivation and compare-against-text testing.
- **Risks/study notes:** Any byte drift indicates real codec or derivation regression.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-87-bare-priv.pem`
- **Purpose:** “Bare private” PKCS#8 vector for ML-DSA-87.
- **Important symbols/config:** ML-DSA-87 algorithm identifier; largest security profile in set.
- **Dependencies/integration:** Codec coverage for highest parameter set.
- **Risks/study notes:** Very large object; fragile to accidental line edits.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-87-bare-seed.pem`
- **Purpose:** Bare-seed private vector for ML-DSA-87.
- **Important symbols/config:** Compact deterministic seed payload.
- **Dependencies/integration:** Validates seed-based decode path for 87 profile.
- **Risks/study notes:** Similar to other short seed vectors; exact DER form still matters.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-87-oqskeypair.pem`
- **Purpose:** OQS-style keypair encoding vector for ML-DSA-87.
- **Important symbols/config:** Extremely large payload; includes additional keypair-form data.
- **Dependencies/integration:** Interop regression guard for non-native format handling.
- **Risks/study notes:** Parser incompatibility risk is highest here due size/complex wrapper.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-87-priv-only.pem`
- **Purpose:** Private-only key representation for ML-DSA-87.
- **Important symbols/config:** OpenSSL PKCS#8 private vector without seed-focused wrapping.
- **Dependencies/integration:** Ensures private-only decode/encode path works for 87.
- **Risks/study notes:** Can be mistaken for bare/private+seed variants if only size is checked.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-87-priv.txt`
- **Purpose:** Canonical hex dump for ML-DSA-87 private/public bytes.
- **Important symbols/config:** Two sections: `priv` and `pub`.
- **Dependencies/integration:** Debug and assertion source for codec regression failures.
- **Risks/study notes:** Manual update burden is high due length.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-87-seed-only.pem`
- **Purpose:** Seed-only ML-DSA-87 PKCS#8 vector.
- **Important symbols/config:** Deterministic seed (`00..1f`) encoded in key object.
- **Dependencies/integration:** Tests seed-retained key semantics at 87 level.
- **Risks/study notes:** Behavior can differ if provider discards seed on export.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-87-seed-priv.pem`
- **Purpose:** Combined seed + expanded private vector for ML-DSA-87.
- **Important symbols/config:** Encodes both compact and expanded private material.
- **Dependencies/integration:** Round-trip equivalence tests across representations.
- **Risks/study notes:** Canonical encoding differences can trigger false regressions if expected bytes stale.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/prv-87-seed.txt`
- **Purpose:** Hex reference containing seed/private/public for ML-DSA-87.
- **Important symbols/config:** `seed`, `priv`, `pub` structured dump.
- **Dependencies/integration:** Deterministic test oracle for 87 profile.
- **Risks/study notes:** Most expensive file to audit manually; use tooling for diffs.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/pub-44.pem`
- **Purpose:** SubjectPublicKeyInfo PEM vector for ML-DSA-44.
- **Important symbols/config:** `PUBLIC KEY` PEM with ML-DSA-44 algorithm ID.
- **Dependencies/integration:** Public-key decode/encode and verify-path tests.
- **Risks/study notes:** Must match `pub-44.txt` and corresponding private-key-derived public bytes.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/pub-44.txt`
- **Purpose:** Hex reference for ML-DSA-44 public key.
- **Important symbols/config:** Single `pub:` byte array.
- **Dependencies/integration:** Bytewise validation against decoded PEM or derived pubkey.
- **Risks/study notes:** Any mismatch often indicates wrong parameter-set mapping.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/pub-65.pem`
- **Purpose:** SubjectPublicKeyInfo PEM vector for ML-DSA-65.
- **Important symbols/config:** `PUBLIC KEY` PEM, 65-profile algorithm identifier.
- **Dependencies/integration:** Public-key codec and signature-verify setup tests.
- **Risks/study notes:** Should align with 65 private vectors’ derived public portion.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/pub-65.txt`
- **Purpose:** Human-readable public key bytes for ML-DSA-65.
- **Important symbols/config:** `pub:` hex dump.
- **Dependencies/integration:** Expected-value source for decode and derivation checks.
- **Risks/study notes:** Drift here usually means upstream vector regeneration changed.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/pub-87.pem`
- **Purpose:** SubjectPublicKeyInfo PEM vector for ML-DSA-87.
- **Important symbols/config:** Largest public vector set; ML-DSA-87 algorithm wrapper.
- **Dependencies/integration:** High-parameter public codec/verify tests.
- **Risks/study notes:** Large payload makes review hard; use checksum-based verification in workflows.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/pub-87.txt`
- **Purpose:** Hex dump oracle for ML-DSA-87 public key.
- **Important symbols/config:** `pub:` only, long deterministic byte list.
- **Dependencies/integration:** Verifies decoded PEM and key-derivation outputs.
- **Risks/study notes:** Parameter-set confusion (44/65/87) is a common failure mode.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/sig-44.dat`
- **Purpose:** Raw binary ML-DSA-44 signature test vector.
- **Important symbols/config:** Non-text `.dat`; likely exact-signature bytes for fixed message/key.
- **Dependencies/integration:** Consumed by signature decode/verify tests.
- **Risks/study notes:** Binary-safe handling required; editors may corrupt bytes/encoding.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/sig-65.dat`
- **Purpose:** Raw binary ML-DSA-65 signature vector.
- **Important symbols/config:** Opaque binary blob, expected exact length/contents.
- **Dependencies/integration:** Used with 65-profile public/private vectors in verify/codec tests.
- **Risks/study notes:** CRLF conversion or UTF-8 assumptions will break it.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs_data/sig-87.dat`
- **Purpose:** Raw binary ML-DSA-87 signature vector.
- **Important symbols/config:** Largest signature blob among the three profiles.
- **Dependencies/integration:** Validation data for high-profile signature parse/verify logic.
- **Risks/study notes:** Treat as immutable fixture; diff with hex/`xxd`, not text tools.



