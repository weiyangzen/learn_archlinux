# Group Research Trace: group-000480-fd10d8263e59

## Scope
Manifest contains 2 text files under:
- `sources/arch-packaging/packages/nftables/keys/pgp/`

Both files are ASCII-armored OpenPGP public keys for Netfilter Core Team used in nftables packaging trust material.

## Summary
- Read both key files fully from local workspace.
- Verified packaging linkage in `sources/arch-packaging/packages/nftables/PKGBUILD` where active signer is pinned via `validpgpkeys`.
- Key posture in this package: one expired historical key (`37D964...`) and one currently active key (`8C5F71...`, valid until 2028-10-12).

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/packages/nftables/keys/pgp/37D964ACC04981C75500FB9BD55D978A8A1420E4.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/nftables/keys/pgp/8C5F7146A1757A65E2422A94D70D1A666ACF2B21.asc_research.md`

## Notes
- No binary or unreadable files in this group.
- Changes limited to `Docs/researches` outputs for this group.
