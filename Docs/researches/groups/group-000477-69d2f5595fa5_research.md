# Group Research Trace: group-000477-69d2f5595fa5

## Scope summary
This group covers 12 ASCII-armored OpenPGP public key files under `sources/arch-packaging/packages/networkmanager/keys/pgp/`. All are direct trust anchors for the NetworkManager Arch package, mapped to `validpgpkeys` in `sources/arch-packaging/packages/networkmanager/PKGBUILD`.

## Integration summary
- Packaging source uses a signed upstream git tag (`source=...signed#tag=...`) and relies on `gpg` verification in `makepkg`.
- Each key file corresponds to one fingerprint entry in `validpgpkeys`.
- The key set mixes legacy RSA and newer ECC keys, reflecting maintainer rotation.

## Risk summary
- Two keys are currently expired as of `2026-05-22`:
  - `E472337703D0C46002928B5790617850A125DE59` (expired `2025-01-08`).
  - `49EA7C670E0850E7419514F629C2366E4DFC5728` (expired `2026-04-03`).
- Additional time-bound keys nearing medium-term expiry (2027) should be monitored (`48FD...`, `F07F...`).
- Verification in sandboxed environments may need explicit writable `GNUPGHOME`.

## Per-file docs written
- `Docs/researches/sources/arch-packaging/packages/networkmanager/keys/pgp/07F9AEC86144386D9576210B66A44781B4EBC2D0.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/networkmanager/keys/pgp/1CFF865BDF957BE935765BBD2E1878D078DEF7C6.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/networkmanager/keys/pgp/2B5F3B2028801E15F57AAA309906C97AA15D984F.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/networkmanager/keys/pgp/3D10AD045AB4AAFF8E8F36AF9B980AC2FB874FEB.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/networkmanager/keys/pgp/48FD6FAE515A77B48436821C8789567B8715CEBC.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/networkmanager/keys/pgp/49EA7C670E0850E7419514F629C2366E4DFC5728.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/networkmanager/keys/pgp/4B8EF9745A973724E965939189A2DA5AF73D5E3D.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/networkmanager/keys/pgp/8353041CB75BD30380E0C97CBB71790DF5ADC65C.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/networkmanager/keys/pgp/8D1F4C471D38D59A56301CEBE1974C8D8DD6ED2A.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/networkmanager/keys/pgp/ACFA41513D2854D0A72F55BE9A2C77A85F2D72FE.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/networkmanager/keys/pgp/E472337703D0C46002928B5790617850A125DE59.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/networkmanager/keys/pgp/F07F7C1EABD382F81CBFBA3B998D4828CD7E1656.asc_research.md`
