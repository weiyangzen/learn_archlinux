# Group Research: group-000443-b66ee9fc3114

## Scope summary
This group covers four ASCII-armored OpenPGP public keys under `sources/arch-packaging/packages/gnupg/keys/pgp/`. These keys are the local trust anchors for validating upstream GnuPG release signatures during Arch package source verification.

## Cross-file integration
- All four fingerprints are pinned in `validpgpkeys` in [`sources/arch-packaging/packages/gnupg/PKGBUILD:182`](/Users/wangweiyang/GitHub/learn_archlinux/sources/arch-packaging/packages/gnupg/PKGBUILD:182) through [`sources/arch-packaging/packages/gnupg/PKGBUILD:185`](/Users/wangweiyang/GitHub/learn_archlinux/sources/arch-packaging/packages/gnupg/PKGBUILD:185).
- Key set composition is mixed: one RSA 3072 key and three ECC-based keys (brainpool/ed25519), providing multiple accepted signer identities.
- Operational dependency chain: local key files -> `gpg` import/verification -> `makepkg` source integrity gate.

## Group risks
- Key expiration management is mandatory (notably 2027 expirations for two keys).
- Any mismatch between filename fingerprint, key material, and PKGBUILD `validpgpkeys` can break verification or indicate tampering.
- Upstream signer rotation requires synchronized updates across key files and PKGBUILD allowlist.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/packages/gnupg/keys/pgp/02F38DFF731FF97CB039A1DA549E695E905BA208.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/keys/pgp/5B80C5754298F0CB55D8ED6ABCEF7E294B092E28.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/keys/pgp/6DAA6E64A76D2840571B4902528897B826403ADA.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/keys/pgp/AC8E115BF73E2D8D47FA9908E98E9B2D19C6C8BD.asc_research.md`
