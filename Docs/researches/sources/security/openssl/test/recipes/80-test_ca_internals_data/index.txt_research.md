# Research: sources/security/openssl/test/recipes/80-test_ca_internals_data/index.txt

Source group: `group-027185-13a74ca24f40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/recipes/80-test_ca_internals_data/index.txt`

### Purpose
Test fixture for OpenSSL CA-internals tests: a minimal CA database `index.txt` with controlled certificate status/expiry values, especially around date-encoding boundaries.

### Important symbols / configuration
- File uses the classic OpenSSL CA index row format (tab-separated), with fields consistent with:
  `status | notAfter | revocationDate | serial | filename | subjectDN`.
- All rows have status `V` (valid), serials `1000`–`1003`, filename placeholder `unknown`, and similar subject DNs.
- Expiry values are the key test vector:
  - `990501230004Z` (1999)
  - `200430230003Z` (2020)
  - `490501230003Z` (2049)
  - `20500501230003Z` (2050, 4-digit year form)

### Dependencies
- Consumed by the `80-test_ca_internals` recipe data path.
- Depends on OpenSSL test tooling that reads CA database files in `index.txt` format.

### Integration role
Provides deterministic CA database input so test logic can validate date parsing/handling behavior, including the UTCTime-era range and the 2050 transition case.

### Risks
- Format is brittle: tab/field order must remain exact.
- Boundary-date intent can be obscured without comments; accidental “cleanup” may break coverage.
- Placeholder `unknown` is acceptable for tests but could mislead if reused outside test context.

### Study notes
- This fixture is mainly about **time-format boundary behavior** (not certificate diversity).
- The 2049 vs 2050 split is likely the core assertion surface in the corresponding test recipe.

