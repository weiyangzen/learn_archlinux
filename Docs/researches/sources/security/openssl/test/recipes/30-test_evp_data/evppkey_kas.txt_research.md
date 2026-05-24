# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_kas.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_kas.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_kas.txt/chunk-b55723d09851-00001-of-00002_research.md` |
| 2 | 262144-406446 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_kas.txt/chunk-b55723d09851-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b55723d09851-00001-of-00002`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_kas.txt` (chunk `...00001-of-00002`)

### Purpose
- Data-driven EVP KAS (key agreement scheme) test vectors for OpenSSL’s `evp_test` framework.
- This chunk is a large set of ECDH known-answer tests (KATs), including a stated NIST SP800-56A cofactor ECDH source note.

### Important symbols / configuration
- Test object definitions:
  - `PrivateKey=...` / PEM block
  - `PublicKey=...` / PEM block
  - `PrivPubKeyPair = private_id:public_id`
- Derive test cases:
  - `Derive=...`
  - `PeerKey=...`
  - `Ctrl=ecdh_cofactor_mode:1` (cofactor ECDH mode enabled)
  - `SharedSecret=...` (expected derived secret)
- Provider gating / expected behavior:
  - `Availablein = default` for normal pass cases.
  - A visible `Availablein = fips` case with `Securitycheck = 1` and expected `Result = KEYOP_INIT_ERROR` (negative/security policy case).

### Content covered in this chunk
- Very large sequence of ECDH vector sets for many curves:
  - Prime curves: `P-192`, `P-224`, `P-256`, `P-384`, `P-521`
  - Binary curves: `K-163`, `K-233`, `K-283`, `K-409`, `K-571`
- Pattern repeats per case index (`C0`..`C24`): local keypair, peer public key, derive command, expected secret.
- Chunk ends mid-entry (`KAS-ECC-CDH_K-571_C19-Peer-PUBLIC`), so this is clearly a partial file view.

### Dependencies and integration role
- Depends on OpenSSL EVP test parser semantics described in-file (`Derive`, `PrivPubKeyPair`, `Availablein`, etc.).
- Exercises EVP_PKEY ECDH derive path across providers (at least `default` and `fips` labels shown), validating:
  - key parsing/loading,
  - curve/domain parameter handling,
  - cofactor-mode control handling,
  - deterministic shared-secret output.

### Risks / maintenance concerns
- High-volume static vector file: easy to introduce formatting or copy/paste errors that silently invalidate many tests.
- Mixed modern + legacy curves means policy/provider behavior can differ; tests must keep provider expectations explicit (`Availablein`, error expectations).
- Because this chunk is truncated, conclusions about full coverage or additional negative tests must wait for chunk 2.

### Study notes
- Treat this as canonical vector data, not algorithm logic.
- When debugging failures, map by test ID (`KAS-ECC-CDH_<curve>_C<n>`) and check:
  - provider selection,
  - `ecdh_cofactor_mode`,
  - curve support/policy,
  - exact expected `SharedSecret` byte string length for each curve family.

### Chunk 2: `chunk-b55723d09851-00002-of-00002`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_kas.txt` (chunk `b55723d09851-00002-of-00002`)

**Purpose**
- Data-driven KAS (key agreement) test vectors for ECC CDH in OpenSSL EVP tests.
- This chunk is mostly exhaustive vector coverage for binary-field curves (`B-163/233/283/409/571`) plus some `K-571` cases, with per-case expected derived secrets.

**Important symbols/configuration**
- `PrivateKey`, `PublicKey`, `PeerKey`, `PrivPubKeyPair`: named key fixtures reused by later test actions.
- `Derive=...`: invokes ECDH derive operation for that fixture.
- `Ctrl=ecdh_cofactor_mode:1`: forces cofactor ECDH mode (approved path in these vectors).
- `Ctrl=ecdh_cofactor_mode:-1`: used in FIPS negative/indicator checks (cofactor omitted).
- `Ctrl=ecdh-cofactor-check:0` + `Unapproved = 1`: explicit FIPS indicator behavior test.
- `Availablein = default|fips`, `FIPSversion = >=3.4.0`: provider/version gating.
- `SharedSecret=...`: expected output oracle.
- `Result = DERIVE_ERROR`, `Reason = cofactor required`: expected failure oracle.

**Dependencies**
- Depends on OpenSSL EVP keymgmt/derive implementations and provider behavior (`default`, `fips`).
- Uses PEM key parsing and the EVP test-file parser format (name/value records + PEM blobs).

**Integration role**
- Acts as a large compliance/regression corpus for ECC CDH derive behavior across many curves and provider policies.
- Final block specifically validates FIPS policy enforcement and FIPS “unapproved” signaling when cofactor rules are bypassed.

**Risks**
- Highly brittle: whitespace, labels, or key-name mismatches can silently invalidate or misroute tests.
- Very large static vector set increases maintenance overhead and review difficulty.
- Provider-policy drift (especially FIPS rules/version gates) can cause widespread failures.
- Binary-curve support differences across builds/providers may produce environment-specific breakage.

**Study notes**
- Case pattern is consistent: define keypair + peer pubkey -> run `Derive` with `PeerKey` -> assert `SharedSecret` (or error).
- Curve families are enumerated with indexed cases (`C0`..`C24`) to broaden coverage rather than test algorithm variety.
- The last three `B-571_C24` blocks are the key policy checks: default success, FIPS rejection when cofactor required, and FIPS unapproved indicator path.
