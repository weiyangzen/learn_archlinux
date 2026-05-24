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
