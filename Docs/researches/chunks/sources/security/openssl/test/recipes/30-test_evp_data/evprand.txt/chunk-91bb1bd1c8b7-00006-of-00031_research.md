## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (bytes `1310720-1572864`)

### Purpose
This chunk is a large block of deterministic known-answer test vectors for OpenSSL EVP_RAND DRBG testing. It encodes expected outputs for multiple DRBG algorithms/configurations so the test harness can verify exact byte-for-byte behavior.

### Important symbols/configuration seen
- `FIPSversion = <=3.1.0`
  - Version gate: these vectors are expected only for specific FIPS behavior.
- `RAND = HASH-DRBG` and `RAND = HMAC-DRBG`
- Digests in this chunk:
  - `SHA-512/256` (HASH-DRBG)
  - `SHA-1` (HMAC-DRBG)
  - `SHA-224` (HMAC-DRBG)
- `PredictionResistance = 0` throughout (no PR path here).
- `GenerateBits` values:
  - `1024` (expects 256 hex chars output)
  - `640` (160 hex chars)
  - `896` (224 hex chars)
- Per-case inputs/outputs keyed by index:
  - `Entropy.N`, `Nonce.N`
  - optional `PersonalisationString.N`
  - optional `AdditionalInputA.N` / `AdditionalInputB.N`
  - `Output.N`
- Includes titled subsection: `HMAC DRBG No Reseed Tests (from NIST test vectors)`.

### Dependencies
- Consumed by OpenSSL’s EVP test recipe/parser for `evprand.txt` format.
- Semantically depends on EVP_RAND implementations for HASH-DRBG/HMAC-DRBG and digest providers.
- Behavior is tied to FIPS/provider/version semantics via `FIPSversion` guards.

### Integration role
- Acts as regression oracle data for DRBG correctness across algorithm/digest/input permutations.
- Validates deterministic generate paths (including personalization/additional-input variants) in provider-backed RAND implementations.
- Supports legacy/compat checks via explicit version constraints.

### Risks / fragility
- Very brittle by design: any DRBG behavior drift (provider change, FIPS policy change, parameter handling) breaks vectors.
- Version gating (`<=3.1.0`) can hide mismatches if misapplied in harness logic.
- File is huge and manually dense; easy to introduce formatting/indexing mistakes.
- This chunk is partial (starts/ends mid-stream), so standalone interpretation can miss surrounding case boundaries.

### Study notes
- Quick sanity checks:
  - Output hex length should match `GenerateBits / 4`.
  - Case indices (`.0` … `.14`) should be complete per block.
- Compare blocks with/without `PersonalisationString` and with/without `AdditionalInput*` to understand update/generate state transitions.
- For debugging failures, first isolate by tuple:
  - `RAND + Digest + GenerateBits + PR + presence/absence of Personalisation/AdditionalInput`.
- Since this is a chunked view, confirm neighboring bytes for complete block headers/footers before editing or attributing failures.
