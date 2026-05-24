### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00031-of-00031)

**Purpose**
- This chunk is a large set of deterministic EVP_RAND test vectors and policy checks for DRBGs in FIPS mode.
- It validates output reproducibility for `HMAC-DRBG` / `HASH-DRBG` under specific entropy/nonce/additional-input/personality inputs, plus FIPS compliance behavior for digest selection.

**Important symbols/configuration in this chunk**
- Core keys repeated across cases: `FIPSversion`, `RAND`, `Digest`, `PredictionResistance`, `GenerateBits`, `Entropy.N`, `Nonce.N`, `PersonalisationString.N`, `AdditionalInputA/B.N`, `EntropyPredictionResistanceA/B.N`, `Output.N`.
- Version gating:
  - `FIPSversion = <=3.1.0` for many legacy vectors.
  - `FIPSversion = >=3.1.0` and `>=3.4.0` for newer policy/indicator behavior.
- Compliance-result fields:
  - `Result = EVP_RAND_CTX_set_params`
  - `Reason = digest not allowed`
  - `Unapproved = 1`
  - `CtrlInit = digest-check:0` (explicitly bypasses digest restriction for unapproved operation tests).

**Dependencies**
- Parsed by OpenSSL EVP test recipe machinery (`30-test_evp_data` framework).
- Depends on EVP RAND implementations (`HASH-DRBG`, `HMAC-DRBG`) and FIPS provider policy logic.
- For `>=3.4.0` entries, depends on FIPS indicator callback/reporting paths.

**Integration role**
- Acts as a regression corpus ensuring DRBG behavior is stable and standards-aligned across FIPS provider versions.
- Confirms truncated-digest policy transitions: rejected in approved mode, optionally allowed only when explicit unapproved controls are set.

**Risks / maintenance concerns**
- Very high-volume hex vectors are fragile to manual edits; one byte drift breaks determinism.
- Version-gated behavior can silently go stale if provider policy changes without updating vector expectations.
- `Reason` strings are assertion-sensitive; wording changes can cause test failures without semantic regressions.
- Mixed approved/unapproved test intent in one file requires careful review to avoid misreading policy expectations.

**Study notes**
- Case numbering (`.0` … `.14`) denotes independent vector instances within one parameter block.
- Distinguish “functional vector tests” from “policy rejection tests” by presence of `Result`/`Reason`.
- `CtrlInit = digest-check:0` is the key knob to understand why otherwise disallowed digests are accepted in designated unapproved tests.
