# Research: sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_kbkdf_counter.txt

Source group: `group-027162-aa20d2737100`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_kbkdf_counter.txt`

**Purpose**
- Data-driven EVP test vector suite for KBKDF in `COUNTER` mode, primarily validating OpenSSL’s SP800-108-style counter KDF behavior against known-answer vectors.
- Includes both positive known-answer tests and targeted policy/error-path tests (notably FIPS minimum key length handling).

**Important symbols/configuration**
- Core directives repeated per case:
  - `KDF = KBKDF`
  - `Ctrl.mode = mode:COUNTER`
  - `Ctrl.mac = mac:CMAC` with `Ctrl.cipher = cipher:AES{128,192,256}`, or `Ctrl.mac = mac:HMAC` with `Ctrl.digest = digest:SHA{1,224,256,384,512}`
  - `Ctrl.use-l = use-l:0`, `Ctrl.use-separator = use-separator:0`
  - `Ctrl.r = r:{8,16,24,32}` (counter length variants)
  - `Ctrl.hexkey`, `Ctrl.hexinfo`, `Output`
- Coverage dimensions:
  - PRFs: CMAC-AES and HMAC families.
  - Output sizes (`L`): 128, 160, 256, 320 bits across many vector sets.
  - Counter-size permutations via `r`.
- Special test semantics:
  - Multiple `Ctrl.hexinfo` lines in one case (concat behavior), gated by `FIPSversion = >=3.2.0`.
  - Negative/FIPS policy cases with:
    - `Availablein = fips`
    - `FIPSversion = >=3.4.0`
    - expected `Result = KDF_CTRL_ERROR`, `Reason = invalid key length`
  - One explicit override path: `Ctrl.key-check = key-check:0`, `Unapproved = 1`, still deriving output with short key.
  - `Availablein = default` companion case shows same short-key derivation accepted outside FIPS constraints.

**Dependencies**
- OpenSSL EVP KDF test parser format (the recipe/evidence-file harness).
- KBKDF implementation and its controls (`mode`, `mac`, `digest`/`cipher`, `r`, key-check policy).
- Crypto primitives/providers: AES-CMAC and HMAC with SHA digests.
- Provider/policy gating fields (`Availablein`, `FIPSversion`, `Unapproved`).

**Integration role**
- Acts as authoritative regression corpus for KBKDF counter mode behavior.
- Verifies both cryptographic correctness (KAT outputs) and provider-policy enforcement differences between FIPS and default providers.
- Confirms parser/control-layer behavior for repeated `hexinfo` concatenation.

**Risks / gaps**
- Scope is narrow to counter mode with `CTRLOCATION=BEFORE_FIXED`; no other placement/mode variants in this file.
- `use-l` and separator are fixed off (`0`), so alternate encodings are not covered here.
- Negative tests focus mainly on short-key policy; broader malformed-control/error combinations are limited.
- Large static vector file is maintainability-heavy and easy to desync if control semantics evolve.

**Study notes**
- Treat this as a matrix: `(PRF family) x (r size) x (L size)` plus policy edge cases.
- For debugging failures, first check provider context (`fips` vs `default`) and `FIPSversion` gating before crypto math.
- The concat test is important for understanding how repeated `Ctrl.hexinfo` fields are assembled by the harness.

