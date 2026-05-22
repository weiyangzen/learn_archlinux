# Group Research Trace: group-000451-f0872027e32e

## Scope
Manifest includes 3 text artifacts under:
- `sources/arch-packaging/packages/iptables/keys/pgp/`

All three are ASCII-armored OpenPGP public keys for Netfilter Core Team and are referenced by `iptables` package signing policy.

## Summary
- Read all listed key files directly and parsed them with local `gpg --show-keys` in an isolated temporary `GNUPGHOME`.
- Confirmed integration point in `sources/arch-packaging/packages/iptables/PKGBUILD` `validpgpkeys` with explicit signer rotation comments (`2020`, `2024`, `2028` expiry windows).
- Key-set posture: one revoked legacy key, one expired intermediate key, one currently valid key; together they provide historical and current signature coverage.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/packages/iptables/keys/pgp/37D964ACC04981C75500FB9BD55D978A8A1420E4.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/keys/pgp/8C5F7146A1757A65E2422A94D70D1A666ACF2B21.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/keys/pgp/C09DB2063F1D7034BA6152ADAB4655A126D292E4.asc_research.md`

## Notes
- No binary/unreadable files in this group; all artifacts were readable text.
- Only `Docs/researches` outputs for this group were created/modified.
