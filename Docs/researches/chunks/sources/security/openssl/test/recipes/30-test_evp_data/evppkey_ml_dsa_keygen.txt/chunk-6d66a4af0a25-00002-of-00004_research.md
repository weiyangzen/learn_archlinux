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
