# Research: sources/security/openssl/test/recipes/90-test_includes_data/conf-includes/includes1.cnf

Source group: `group-027199-88842ced54a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/90-test_includes_data/conf-includes/includes1.cnf`

### Purpose
Defines core CA-related OpenSSL config sections (`[ca]`, `[CA_default]`) used as one fragment of a split/included test configuration.

### Important symbols / configuration
- `[ca]`:
  - `default_ca = CA_default` selects the active CA profile.
- `[CA_default]` key paths and state:
  - `dir = ./demoCA` base directory.
  - `certs`, `crl_dir`, `database`, `new_certs_dir` derive from `$dir`.
  - `certificate`, `serial`, `crl`, `private_key` point to CA assets/state files.
- Issuance defaults:
  - `default_days = 365`
  - `default_crl_days = 30`
  - `default_md = md5`
- Policy linkage:
  - `policy = policy_match` delegates DN validation policy to a section defined elsewhere (in this group, `includes2.cnf`).

### Dependencies
- Relies on OpenSSL config variable expansion (`$dir/...`).
- Requires file-system fixtures under `./demoCA`.
- Depends on external section `policy_match` existing in another included config fragment.

### Integration role
Acts as the CA “infrastructure” half of a multi-file config include test: paths/state/defaults here, policy/request sections elsewhere.

### Risks
- `default_md = md5` is cryptographically obsolete; acceptable for compatibility tests, unsafe for real CA use.
- Relative paths (`./demoCA`) are working-directory sensitive.
- Missing referenced files (index, serial, keys, certs) will break CA operations.

### Study notes
- Good example of legacy `openssl.cnf` CA layout.
- Demonstrates cross-file section coupling (`policy_match`) expected in include-driven parsing tests.

---

## FILE: `sources/security/openssl/test/recipes/90-test_includes_data/conf-includes/includes2.cnf`

### Purpose
Supplies policy and request-generation sections that complement CA defaults from another included fragment.

### Important symbols / configuration
- Policy sections:
  - `[policy_match]`: enforces `match` on country/state/org; `commonName = supplied`; some optional fields.
  - `[policy_anything]`: mostly optional fields; `commonName = supplied`.
- Request section:
  - `[req]`:
    - `default_bits = 2048`
    - `default_keyfile = testkey.pem`
    - `distinguished_name = req_distinguished_name`
    - `encrypt_rsa_key = no`
- DN template:
  - `[req_distinguished_name]` defines labels/default/value fields for C, ST, L, O, OU, CN, email.
  - Mix of `_default` and `_value` entries shows prefilled/noninteractive test-style inputs.

### Dependencies
- Consumed by OpenSSL `req`/CA config parser.
- Intended to be referenced by other sections (e.g., `policy_match` used by `includes1.cnf`).
- Uses no external include inside this file, but semantically depends on being merged with other fragments.

### Integration role
Provides the “policy + CSR template” half of the split config in include tests; validates that section resolution works across included files.

### Risks
- `encrypt_rsa_key = no` creates unencrypted private keys (fine for tests, risky in production).
- Hardcoded identity values (e.g., `Eric Young`, `eay@...`) are test data and may confuse if reused outside tests.
- Policy strictness (`match`) can reject requests if CA/request DN fields differ.

### Study notes
- Useful for understanding OpenSSL policy semantics (`match`, `optional`, `supplied`).
- Shows legacy-style DN prompting/value controls used in automated config-driven request generation.

