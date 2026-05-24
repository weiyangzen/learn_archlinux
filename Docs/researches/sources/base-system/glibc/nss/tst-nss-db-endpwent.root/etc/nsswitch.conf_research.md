# Research: sources/base-system/glibc/nss/tst-nss-db-endpwent.root/etc/nsswitch.conf

Source group: `group-002499-28322da7eb24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/nss/tst-nss-db-endpwent.root/etc/nsswitch.conf`

### Purpose
Defines Name Service Switch behavior for this test root: user account lookups (`passwd`) must use only the `db` NSS backend.

### Important symbols / configuration
- `passwd: db`
  - `passwd` database scope: APIs like `getpwent`, `getpwnam`, `getpwuid`.
  - `db` service module: `libnss_db` backend (hashed local DB files), not `files`, `ldap`, etc.

### Dependencies
- Runtime availability of `libnss_db` in glibc NSS module path.
- Presence of the corresponding passwd DB artifact (typically `passwd.db`) expected by `nss_db`.
- glibc NSS dispatcher honoring this root-local `nsswitch.conf` during the test.

### Integration role
- Forces deterministic test behavior for `tst-nss-db-endpwent` by isolating passwd resolution to the `db` module.
- Helps validate end-of-enumeration behavior (`endpwent`) without interference from other NSS sources.

### Risks / edge cases
- If `libnss_db` or DB files are missing/mislocated, passwd lookups can fail hard in the test environment.
- No fallback source is configured; this is intentional for test strictness but brittle outside controlled fixtures.
- Behavior may differ from real systems that usually include `files` or other fallback entries.

### Study notes
- Compare with neighboring test fixtures that use `passwd: files` or mixed chains to understand NSS ordering effects.
- For debugging, trace which NSS module is loaded and which DB file path is read under this test root.

