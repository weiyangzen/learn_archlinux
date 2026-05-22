# Research: sources/arch-packaging/packages/networkmanager/keys/pgp/3D10AD045AB4AAFF8E8F36AF9B980AC2FB874FEB.asc

## Purpose
ECC OpenPGP public key used to validate signatures from Ana Cabral for NetworkManager source authenticity.

## Important symbols/config
- Primary fingerprint: `3D10AD045AB4AAFF8E8F36AF9B980AC2FB874FEB`.
- UID: `Ana Cabral <acabral@redhat.com>`.
- Key type/capabilities: Ed25519 primary signing/certification key, CV25519 encryption subkey.
- Creation date (UTC): `2022-07-15`.

## Dependencies
- Runtime dependency on `gpg` trust operations in `makepkg`.
- Statically linked to `PKGBUILD` through matching `validpgpkeys` fingerprint.

## Integration role
Acts as one accepted signer identity for verifying signed upstream git tag retrieval (`source=...signed#tag=...`).

## Risks
- Trust chain breaks if key is revoked/expired without timely package metadata updates.
- ECC support assumptions require reasonably modern GnuPG (typically true in Arch build environments).

## Study notes
- Smaller armored payload indicates modern ECC adoption in upstream maintainer keyring.
