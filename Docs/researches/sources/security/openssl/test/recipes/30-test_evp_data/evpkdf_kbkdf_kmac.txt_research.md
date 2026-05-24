# Research: sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_kbkdf_kmac.txt

Source group: `group-027163-c4785a39735b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `evpkdf_kbkdf_kmac.txt`
- **Purpose:** Large ACVP-style known-answer test set for `KBKDF` using `KMAC128` and `KMAC256`, plus FIPS policy checks for minimum key length.
- **Important symbols/configuration:** `KDF = KBKDF`; `Ctrl.mac`, `Ctrl.hexkey`, `Ctrl.hexsalt`, `Ctrl.hexinfo`; `FIPSversion` gates (`>=3.1.0`, `>=3.4.0`); `Availablein = fips/default`; negative expectations via `Result = KDF_CTRL_ERROR`, `Reason = invalid key length`; policy override via `Ctrl.key-check = key-check:0` and `Unapproved = 1`.
- **Dependencies:** KDF core + KMAC implementations, provider policy engine, FIPS indicator/unapproved reporting, recipe parser.
- **Integration role:** Regression anchor for KBKDF correctness and FIPS-behavior transitions; validates both approved and explicitly-unapproved flows.
- **Risks:** Extremely long hex vectors are typo-prone; duplicated vector block near the end increases maintenance risk; strict `Reason` string matching can break on wording changes.
- **Study notes:** Track where `key-check` is enforced and how `Unapproved` is surfaced; confirm why the repeated KMAC256 block is intentional.

## `evpkdf_krb5.txt`
- **Purpose:** KATs for Kerberos 5 KDF (`KRB5KDF`) from RFC 3961 and krb5 source vectors.
- **Important symbols/configuration:** `Ctrl.cipher` (`DES-EDE3-CBC`, `AES-128-CBC`, `AES-256-CBC`), `Ctrl.hexkey`, `Ctrl.hexconstant`; includes one “no fixup” variant and one deliberate error (`AES-256-XTS` key-size mismatch) expecting `KDF_DERIVE_ERROR`.
- **Dependencies:** Cipher implementations, KRB5 key-derivation logic including DES parity/fixup behavior, parser.
- **Integration role:** Confirms algorithm-specific derivation behavior across old/new cipher families and error handling for invalid cipher key expectations.
- **Risks:** DES “fixup” semantics are easy to regress; one malformed cipher-size case may fail differently if error classification changes.
- **Study notes:** Compare the “same as first but with no fixup” output delta to validate parity/fixup path.

## `evpkdf_pbkdf1.txt`
- **Purpose:** PBKDF1 correctness checks, including empty-password coverage.
- **Important symbols/configuration:** `Availablein = legacy`; `KDF = PBKDF1`; controls `Ctrl.pass`, `Ctrl.salt`, `Ctrl.iter`, `Ctrl.digest` (`md2`, `md5`, `sha1`).
- **Dependencies:** Legacy provider, PBKDF1 implementation, legacy digest availability.
- **Integration role:** Ensures PBKDF1 remains stable in legacy-only context and that empty-input behavior is deterministic.
- **Risks:** Legacy-only algorithms can disappear/disable in builds; digest availability differences can make tests environment-sensitive.
- **Study notes:** PBKDF1 output-length behavior is digest-limited; useful baseline when comparing PBKDF2 migration behavior.

## `evpkdf_pbkdf2.txt`
- **Purpose:** Broad PBKDF2 KATs plus FIPS policy/indicator behavior tests across versions.
- **Important symbols/configuration:** `Ctrl.pkcs5`, `Ctrl.pass`/`Ctrl.hexpass`, `Ctrl.salt`/`Ctrl.hexsalt`, `Ctrl.iter`, `Ctrl.digest` (SHA-1/2/3, SHAKE negative), `Availablein` and `FIPSversion` gating, `Unapproved = 1`, expected `Result`/`Reason` checks (salt length, iteration count, weak password, XOF disallow).
- **Dependencies:** PBKDF2 implementation, digest implementations, provider policy checks, FIPS approval indicator logic.
- **Integration role:** Central compliance + interoperability suite for PBKDF2 under default and FIPS providers, including evolving policy boundaries (`>=3.4.0`, `>=4.0.0`).
- **Risks:** High version-conditional complexity; reason-string brittleness; policy changes can require synchronized vector updates.
- **Study notes:** This file is a strong map of FIPS policy evolution (e.g., SHAKE handling and password-strength enforcement).

## `evpkdf_pvkkdf.txt`
- **Purpose:** Small KAT set for legacy `PVKKDF`.
- **Important symbols/configuration:** `Availablein = legacy`; `Ctrl.pass`, `Ctrl.salt`, `Ctrl.digest` (`md5`, `md4`).
- **Dependencies:** Legacy provider, PVK KDF implementation, MD4/MD5 availability.
- **Integration role:** Minimal regression check for historical PVK key derivation support.
- **Risks:** Narrow coverage; all vectors are “created using OpenSSL,” so less external cross-validation.
- **Study notes:** Good candidate for adding negative/error cases if behavior hardening is needed.

## `evpkdf_scrypt.txt`
- **Purpose:** Scrypt KATs from draft vectors plus an intentional OOM/failure case.
- **Important symbols/configuration:** `KDF = id-scrypt`; controls `Ctrl.N`, `Ctrl.r`, `Ctrl.p`, pass/salt in text and hex; expected `KDF_DERIVE_ERROR` for very large `N`.
- **Dependencies:** Scrypt KDF implementation and memory-cost guards.
- **Integration role:** Verifies deterministic outputs for canonical parameter sets and checks failure path on excessive memory demand.
- **Risks:** OOM behavior can vary by platform/resource limits; error type consistency may vary if memory checks change.
- **Study notes:** Distinguish algorithmic failure from environment memory failure when diagnosing CI variance.

## `evpkdf_snmp.txt`
- **Purpose:** SNMPKDF tests (ACVP-derived) introduced for FIPS 4.x behavior.
- **Important symbols/configuration:** `FIPSversion = >=4.0.0`; `KDF = SNMPKDF`; `Ctrl.digest = SHA1`, `Ctrl.eid` (`hexeid`), `Ctrl.pass`; negative cases for missing fields, bad digest, and short password.
- **Dependencies:** SNMP KDF implementation, SHA1 support in FIPS context, input validation paths.
- **Integration role:** Validates new SNMPKDF API correctness and strict parameter validation under FIPS 4.x.
- **Risks:** Only SHA1 shown; failure expectations (`KDF_DERIVE_ERROR` vs `KDF_CTRL_ERROR`) are sensitive to internal validation ordering.
- **Study notes:** Case variation in hex EID appears intentional; parser normalization behavior is implicitly tested.

## `evpkdf_srtp.txt`
- **Purpose:** SRTPKDF KATs from RFC 3711 and ACVP-style additions, including extensive negative validation tests.
- **Important symbols/configuration:** `FIPSversion = >=4.0.0`; `KDF = SRTPKDF`; `Ctrl.cipher = AES-128-CTR`; `Ctrl.hexkey`, `Ctrl.hexsalt`, `Ctrl.kdr`, `Ctrl.index`, `Ctrl.label`; defaults tested by omitting controls; negative `Reason` checks for missing/invalid cipher/key/salt/index/label/kdr lengths/values.
- **Dependencies:** SRTP KDF implementation, AES-CTR cipher support, strict input-size and semantic checks.
- **Integration role:** Comprehensive conformance and robustness suite for SRTP key schedule derivation (SRTP + SRTCP keys/salts/auth keys).
- **Risks:** Strict size semantics (index length varies by label domain) can regress easily; mixed-case output hex and long dataset increase maintenance burden.
- **Study notes:** This file documents SRTPKDF API contract well, especially defaults and `kdr` constraints (power-of-two and range).

