### CHUNK Notes: [`evprand.txt`](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt)

**Purpose**
- This chunk is test-vector data for OpenSSL EVP RAND/DRBG recipe tests.
- It encodes deterministic Known Answer Tests (KATs) for DRBG modes, not executable logic.

**Important symbols/configuration seen**
- Section headers:
  - `FIPSversion = <=3.1.0` (appears on many blocks, scoping expected outputs to older FIPS behavior)
  - `RAND = HASH-DRBG` and `RAND = HMAC-DRBG`
  - `Digest = SHA-512/256`, `SHA-1`, `SHA-224`, `SHA-256`
  - `PredictionResistance = 0`
  - `GenerateBits = 640`, `896`, `1024`
- Per-case fields (`.0` to `.14`):
  - `Entropy.N`, `Nonce.N`
  - Optional `PersonalisationString.N`
  - Optional `AdditionalInputA.N` and `AdditionalInputB.N`
  - `Output.N` expected generated bits in hex
- Includes a labeled suite: `Title = HMAC DRBG No Reseed Tests (from NIST test vectors)`.

**Dependencies**
- Depends on OpenSSL test harness/parser for `30-test_evp_data` vector files (format-sensitive key/value parser).
- Cryptographic behavior under test depends on EVP RAND DRBG implementations and digest backends.

**Integration role**
- Acts as authoritative golden-output input for regression tests in OpenSSL’s RAND subsystem.
- Validates correctness across algorithm families and input combinations (with/without personalization and additional input), including FIPS-version-conditioned behavior.

**Risks / maintenance concerns**
- Extremely format-fragile: key names, numbering, and hex lengths must remain exact.
- `FIPSversion <=3.1.0` constraints can become stale if behavior diverges in newer FIPS/provider code paths.
- Large static vector set increases review difficulty and accidental-edit risk.
- This chunk ends mid-record (`Output.14` appears truncated at boundary), so chunk-local validation is incomplete without adjacent chunks.

**Study notes**
- Treat each block as an independent test scenario template:
  - configure DRBG type/digest/options
  - instantiate with `Entropy`/`Nonce` (+ optional personalization)
  - generate with optional additional inputs
  - compare to `Output.N`
- Good anchor points for deeper tracing are transitions between digest families (`SHA-1` -> `SHA-224` -> `SHA-256`) and presence/absence of `AdditionalInput*`.
