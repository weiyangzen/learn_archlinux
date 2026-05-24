# Research: sources/security/gnutls/tests/test-chains.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnutls/tests/test-chains.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnutls/tests/test-chains.h/chunk-d91caa83f60f-00001-of-00002_research.md` |
| 2 | 262144-293710 | `Docs/researches/chunks/sources/security/gnutls/tests/test-chains.h/chunk-d91caa83f60f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d91caa83f60f-00001-of-00002`

## Chunk Notes: `sources/security/gnutls/tests/test-chains.h` (bytes 0–262144)

### Purpose
This header is a large **test vector corpus** for GnuTLS certificate-chain validation tests.  
It defines many `static const char *...[]` arrays containing PEM-encoded certificates arranged as chains, with labels indicating expected pass/fail behavior and targeted edge cases.

### Important symbols / configuration
- `#define MAX_CHAIN 17`
  - Implies test code consuming this header expects chain structures up to 17 entries.
- Include guard: `GNUTLS_TESTS_TEST_CHAINS_H`
- Data model:
  - Each test vector is a `const char *` array of PEM blobs.
  - `NULL` entries are used as separators/terminators (often separating presented chain from trust anchor material).
- Conditional compilation:
  - `#ifdef ENABLE_GOST` gates GOST-specific vectors.

### What this chunk covers (major vector families)
- Basic/pathological chains:
  - `chain_with_no_subject_id_in_ca_ok`
- RSA-PSS policy and parameter validation:
  - `rsa_pss_chain_smaller_salt_in_sig_fail`
  - `rsa_pss_chain_with_sha1_fail`
  - `rsa_pss_chain_with_diff_mgf_oid_fail`
  - `rsa_pss_chain_increasing_salt_size_ok`
  - `rsa_pss_chain_pkcs11_pss_pkcs1_ok`
  - `rsa_pss_chain_sha{256,384,512}_ok`
  - `rsa_pss_invalid_*`
- Unknown critical extension handling:
  - `unknown_critical_extension_on_{endcert,intermediate,root}`
- Key purpose / EKU constraints:
  - `kp_fail1`, `kp_fail2`, `kp_ok`
- Name constraints:
  - `nc_bad0..nc_bad6`, `nc_good0..nc_good2`
- Historical CVE regressions / legacy chain behavior:
  - `cve_2014_0092_check`, `cve_2008_4989_chain`
- Legacy/public real-world chain fixtures:
  - `verisign_com_chain`, `citibank_com_chain`, `hbci_chain`, etc.
- TLS feature extension behavior:
  - `tls_feat_*` (missing/subset/unrelated/superset/ok)
- Algorithm coverage:
  - Small RSA (`rsa_512`), Ed448 (`ed448`), optional GOST vectors.
- Trust/superseding behavior:
  - `superseding`, `superseding_ca`
- SHA-1 trust-path edge cases:
  - `rsa_sha1_in_trusted*`, `rsa_sha1_not_in_trusted*`
- Cross-signing:
  - `cross_signed` begins here and is cut off by chunk boundary.

### Dependencies and integration role
- Direct dependency is the GnuTLS test harness that includes this header and feeds arrays into certificate verification routines.
- This file is **data-only**, but tightly coupled to verifier semantics in surrounding C tests (not shown in this chunk).

### Risks / maintenance concerns
- Very high fragility: formatting errors in PEM strings or `NULL` placement can silently change test meaning.
- Hard to review diffs due to massive inline blobs.
- Real-world chains and weak/legacy algorithms can become policy-sensitive over time, causing drift/failures across crypto policy changes.
- Potentially high static binary/data size impact in tests.

### Study notes
- Treat names as contracts: `_ok` vs `_fail` reflects expected verifier outcome.
- First parse array structure (`certs ... NULL ... anchors`) before cryptographic details.
- Grouped reading by prefix (`rsa_pss_`, `nc_`, `tls_feat_`, `cve_`) is the fastest way to understand test intent.
- `cross_signed` is incomplete in this chunk; full interpretation requires chunk 2.

### Chunk 2: `chunk-d91caa83f60f-00002-of-00002`

## `sources/security/gnutls/tests/test-chains.h` (chunk `00002/00002`)

### Purpose
This chunk defines later test fixtures for X.509 chain validation in GnuTLS and a large `chains[]` test matrix mapping each chain to expected verification outcomes.

### Important Symbols / Configuration
- `cross_signed[]`, `cross_signed_ca[]`:
  - Cross-signing scenario (chain vs trust anchor) used to verify alternate trust-path resolution.
- `many_icas[]`, `many_icas_ca[]`:
  - Deep chain fixture (`Server` + `ICA16..ICA1`) with explicit note: assumes `DEFAULT_MAX_VERIFY_DEPTH == 16`.
- `chains[]`:
  - Central table-driven test definition:
    - `name`
    - `chain`
    - `ca`
    - `verify_flags`
    - `expected_verify_result`
    - `purpose`
    - `expected_time`
    - `notfips`
- Compiler guards:
  - `#pragma GCC diagnostic push/pop` + `-Wunused-variable` suppression around static fixtures.
- Conditional coverage:
  - `#ifdef ENABLE_GOST` adds GOST-specific cases.
- Profile/verification policy knobs heavily used:
  - `GNUTLS_VERIFY_*` flags
  - `GNUTLS_PROFILE_TO_VFLAGS(...)`
  - `GNUTLS_CERT_*` expected result bitmasks
  - Optional key-purpose checks (`GNUTLS_KP_*`).

### Dependencies
- Depends on GnuTLS public constants/macros/types (`time_t`, verification flags/results, profiles, key purposes).
- Depends on many certificate arrays defined earlier in this header (e.g., `v1ca`, `ecc_cert`, `rsa_pss_*`, `nc_*`, etc.).

### Integration Role
- Acts as data source for certificate-chain verification tests (likely consumed by test runner C files that iterate `chains[]`).
- Encodes regression coverage for:
  - historical CVEs
  - weak/legacy algorithm handling
  - profile enforcement
  - name constraints
  - TLS feature constraints
  - unknown critical extensions
  - RSA-PSS parameter validation
  - chain depth and cross-signing behavior.

### Risks
- High brittleness: expected bitmask results are tightly coupled to verifier behavior; internal policy changes can break many cases.
- Time-sensitive semantics rely on `expected_time`; wrong test time context can produce false failures.
- Depth test relies on default max verify depth assumption; config changes can invalidate `"many intermediates - ok"`.
- Large embedded PEM blobs are hard to audit/maintain; comment/data drift is possible.

### Study Notes
- Treat this as a declarative spec for expected verifier behavior under different policy flags.
- For failures, inspect three fields first: `verify_flags`, `expected_verify_result`, `expected_time`.
- For profile-related regressions, compare paired cases (`... ok` vs `... not ok due to profile`) to isolate policy deltas quickly.
