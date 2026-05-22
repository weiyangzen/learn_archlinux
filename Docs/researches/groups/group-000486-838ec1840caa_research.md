# Group Research: group-000486-838ec1840caa

## Scope Summary
This group covers five OpenSSL PGP public key artifacts under `sources/arch-packaging/packages/openssl/keys/pgp/`. All files are readable ASCII-armored public keys used by packaging verification workflows; no binary/unreadable files were encountered.

## Group Findings
- The key set mixes individual maintainer keys and organization-level OpenSSL keys.
- Two keys are currently expired relative to `2026-05-22`:
  - `BA5473A2B0587B07FB27CF2D216094DFD0CB81EF` (expired `2026-04-08`)
  - `EFC0A467D613CB83C7ED6D30D894E2CE8B3D79F5` (expired `2024-01-30`)
- One key (`EFC0...79F5`) carries a revoked UID, so revocation-aware processing is required during audits.
- Modern active-looking key material is present (`A21FAB...2D5C`), including explicit subkey expiration boundaries.

## Per-file Research Docs Written
- `Docs/researches/sources/arch-packaging/packages/openssl/keys/pgp/7953AC1FBC3DC8B3B292393ED5E9E43F7DF9EE8C.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/openssl/keys/pgp/8657ABB260F056B1E5190839D9C4D26D0E604491.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/openssl/keys/pgp/A21FAB74B0088AA361152586B8EF1A6BA9DA2D5C.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/openssl/keys/pgp/BA5473A2B0587B07FB27CF2D216094DFD0CB81EF.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/openssl/keys/pgp/EFC0A467D613CB83C7ED6D30D894E2CE8B3D79F5.asc_research.md`

## Integration Notes
These research docs map directly to key files that likely feed `validpgpkeys`/GnuPG verification in Arch packaging. Maintenance priority should focus on fingerprint pinning and timely replacement of expired keys.
