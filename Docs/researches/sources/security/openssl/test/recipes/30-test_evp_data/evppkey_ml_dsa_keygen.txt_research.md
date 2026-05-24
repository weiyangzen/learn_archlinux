# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_keygen.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_keygen.txt`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_keygen.txt/chunk-6d66a4af0a25-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_keygen.txt/chunk-6d66a4af0a25-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_keygen.txt/chunk-6d66a4af0a25-00003-of-00004_research.md` |
| 4 | 786432-916230 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_keygen.txt/chunk-6d66a4af0a25-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6d66a4af0a25-00001-of-00004`

### CHUNK Notes: [evppkey_ml_dsa_keygen.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_keygen.txt) (chunk-6d66a4af0a25-00001-of-00004)

- **Purpose**
  - Deterministic ACVP-based test vectors for ML-DSA key generation in OpenSSL EVP tests.
  - Validates that a fixed `hexseed` produces exact expected `hexpub` and `hexpriv` outputs.

- **Important symbols / configuration**
  - `FIPSversion = >=3.5.0` and `>=3.6.0`: version-gated expectations.
  - `KeyGen = ML-DSA-44` and `ML-DSA-65`: parameter sets covered in this chunk.
  - `KeyName = tcIdN`: per-test-case identifier.
  - `Ctrl = hexseed:<...>`: deterministic seed input.
  - `CtrlOut = hexpub:<...>` and `CtrlOut = hexpriv:<...>`: expected generated key material.
  - `Security-Category = 2` / `3`: appears only in `>=3.6.0` cases to validate new control-path behavior.

- **Dependencies**
  - OpenSSL EVP test recipe parser (`evp_test`) and keygen control plumbing (`Ctrl`/`CtrlOut` semantics).
  - ML-DSA implementation/provider behavior (likely FIPS provider path, given FIPS gates).
  - ACVP source alignment (header cites NIST ACVP server projection, versioned data).

- **Integration role**
  - Regression/compatibility oracle for post-quantum keygen output encoding and determinism.
  - Ensures provider/API changes do not alter canonical key outputs for known seeds.
  - Confirms version-dependent feature support (`Security-Category`) without breaking prior expectations.

- **Risks**
  - Very large embedded hex blobs are brittle; minor formatting or truncation breaks tests.
  - Version gating can hide regressions if CI matrix does not exercise both `<3.6` and `>=3.6` paths.
  - Duplicate-seed cases with and without `Security-Category` require exact parser behavior; control handling bugs can cause false failures.
  - Hardcoded expected private/public encodings may fail if serialization format changes intentionally.

- **Study notes**
  - In this chunk, `tcId1` is repeated with/without `Security-Category`, same seed and outputs: useful to isolate control-path support from algorithm output.
  - Chunk is a partial file view; likely additional parameter sets/test IDs continue in later chunks.
  - If debugging failures, first confirm parser interpretation of repeated `CtrlOut` lines and control ordering.

### Chunk 2: `chunk-6d66a4af0a25-00002-of-00004`

## Chunk Notes — [evppkey_ml_dsa_keygen.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_keygen.txt) (bytes 262144–524288)

- **Purpose**
  - This chunk is deterministic test-vector data for EVP_PKEY ML-DSA key generation, not implementation code.
  - It maps fixed seeds to expected public/private key encodings for regression/KAT-style validation.

- **Important symbols / configuration fields**
  - `FIPSversion = >=3.5.0`: gates cases to FIPS-capable builds/contexts at or above 3.5.0.
  - `KeyGen = ML-DSA-65` (majority in this chunk), then start of `ML-DSA-87` at `tcId51`.
  - `KeyName = tcId30 ... tcId50` (and beginning of `tcId51`): unique per-test identifiers.
  - `Ctrl = hexseed:<...>`: deterministic seed input for keygen.
  - `CtrlOut = hexpub:<...>` and `CtrlOut = hexpriv:<...>`: expected outputs checked by the test harness.

- **Dependencies**
  - OpenSSL EVP test recipe/parser that understands `Ctrl`/`CtrlOut` directives.
  - ML-DSA provider/algorithm support in the tested OpenSSL build.
  - FIPS-mode/version handling matching the `FIPSversion` constraint.

- **Integration role**
  - Serves as a data source for `30-test_evp_data` recipe execution.
  - Ensures keygen output stability across provider changes, serialization changes, and FIPS-path behavior.

- **Risks / fragility**
  - Very high risk of silent breakage from tiny text corruption (single hex nibble, missing line, spacing).
  - Chunk begins in the middle of a long hex blob, so partial-view analysis cannot validate record boundaries at the chunk start.
  - Version gate can mask failures if runtime/FIPS context does not satisfy `>=3.5.0`.

- **Study notes**
  - Treat this file as authoritative vector fixtures; edits should be generator-driven, not manual.
  - Check whether `hexpriv` format intentionally includes/depends on embedded public material (as suggested by shared prefixes in many cases).
  - When debugging failures, first diff seed and exact `hexpub`/`hexpriv` lengths/content before assuming algorithmic regression.

### Chunk 3: `chunk-6d66a4af0a25-00003-of-00004`

## CHUNK Research Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_keygen.txt` (chunk-6d66a4af0a25-00003-of-00004)

- **Purpose**
  - This chunk is a large block of deterministic KAT-style test vectors for `ML-DSA-87` key generation in OpenSSL EVP test data format.
  - It validates that, given a fixed `hexseed`, keygen produces exact expected outputs (`hexpub` and `hexpriv`).

- **Important symbols / configuration seen**
  - Repeated per-test fields: `FIPSversion`, `KeyGen = ML-DSA-87`, `KeyName = tcIdNN`, `Ctrl = hexseed:...`, `CtrlOut = hexpub:...`, `CtrlOut = hexpriv:...`.
  - Test IDs in this chunk are mainly `tcId51` through `tcId67` (with one labeled `tcId51-security-category`).
  - `FIPSversion` gates are mostly `>=3.5.0`; one case is `>=3.6.0`.
  - `Security-Category = 5` appears explicitly for `tcId51-security-category`.
  - The chunk begins mid-stream with raw hex, indicating continuation from previous chunk (partial record at boundary).

- **Dependencies**
  - Depends on OpenSSL EVP data-driven test harness/parser behavior for `Ctrl`/`CtrlOut` directives.
  - Depends on ML-DSA implementation/provider determinism for seeded key generation.
  - Depends on FIPS-version-aware test gating (cases conditionally active by module version).

- **Integration role**
  - Serves as regression and conformance coverage for post-quantum signature keygen (`ML-DSA-87`) in OpenSSL test recipes.
  - Ensures stable serialized key material generation across versions/builds when deterministic seeds are provided.

- **Risks / fragility**
  - Extremely large inline hex vectors are hard to review and easy to corrupt via formatting or wrap/edit mistakes.
  - Chunk-boundary context loss can hide malformed record starts/ends.
  - Incorrect `FIPSversion` gating can cause false pass/fail in mixed-version CI.
  - Duplicate-looking long prefixes between `hexpub`/`hexpriv` make manual validation error-prone.

- **Study notes**
  - `hexseed` lengths appear fixed-size and deterministic; verify expected seed size rules for ML-DSA keygen API.
  - `hexpriv` entries appear to include/align with public material prefix plus private encoding payload; useful when tracing serialization format behavior.
  - For deeper understanding, pair this with surrounding file regions that define earlier/later `tcId` blocks and any parser comments/header conventions.

### Chunk 4: `chunk-6d66a4af0a25-00004-of-00004`

## Chunk Notes: `evppkey_ml_dsa_keygen.txt` (tail section)

- **Purpose**
  - This chunk is test-vector data for OpenSSL EVP PKEY keygen tests, specifically deterministic ML-DSA key generation cases.
  - It validates that a fixed seed (`Ctrl = hexseed:...`) produces exact expected public/private outputs (`CtrlOut = hexpub:...`, `CtrlOut = hexpriv:...`).

- **Key structure/symbols in this chunk**
  - `FIPSversion = >=3.5.0`: version gate; these cases are only active for that FIPS-capable version range.
  - `KeyGen = ML-DSA-87`: algorithm/parameter set under test.
  - `KeyName = tcId68` through at least `tcId75`: individual test case IDs.
  - `Ctrl = hexseed:...`: deterministic input seed for keygen.
  - `CtrlOut = hexpub:...` and `CtrlOut = hexpriv:...`: expected exact outputs.
  - The leading unlabeled hex block at the top appears to be continuation data from the prior test case (consistent with this being a partial chunk).

- **Dependencies**
  - OpenSSL EVP test-data parser (the `evp_data` recipe format).
  - ML-DSA keygen implementation in the loaded provider(s), including FIPS behavior for supported versions.
  - Test harness that matches generated keys byte-for-byte against these vectors.

- **Integration role**
  - Acts as KAT/regression coverage for ML-DSA-87 keygen in OpenSSL’s security test suite.
  - Helps detect behavioral drift across provider changes, serialization changes, or algorithm implementation bugs.

- **Risks / maintenance concerns**
  - Extremely large hex blobs are fragile: small formatting/edit mistakes can invalidate vectors.
  - High review difficulty due to long opaque data; regressions may look like “blob diffs” with low readability.
  - Because this is deterministic vector data, any implementation-side encoding or ordering change can cause broad test failures.

- **Study notes**
  - Treat this file as authoritative fixture data, not logic.
  - For debugging failures, compare seed + algorithm tuple first, then isolate whether mismatch is in pubkey derivation, private key packing, or output encoding.
  - Keep line wrapping/formatting stable; parser expectations are strict in these recipe files.
