# Group Research: group-000424-f6227eca3881

## Scope Summary
This group covers 8 ASCII-armored PGP public key files under `sources/arch-packaging/packages/devtools/keys/pgp/`. All files are trust/provenance data (not executable code) used by packaging/signature verification toolchains that rely on imported Arch packager keys.

## Cross-File Findings
- Mix of cryptographic generations is present: older RSA-2048 keys, RSA-4096 keys, and modern Ed25519/Cv25519 keys.
- Several files contain multiple UIDs for one identity; one file (`B81...`) includes many historical UIDs with explicit revocations.
- At least one file (`E240...`) currently parses as expired (`pub:e` / `uid:e` / `sub:e`) and triggered `gpg` warning about no valid encryption subkey.
- This directory acts as a curated trust set; correctness depends on key lifecycle hygiene (refresh, revocation awareness, and expiry monitoring).

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/packages/devtools/keys/pgp/4AA4767BBC9C4B1D18AE28B77F2D434B9741E8AC.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/devtools/keys/pgp/6645B0A8C7005E78DB1D7864F99FFE0FEAE999BD.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/devtools/keys/pgp/86CFFCA918CF3AF47147588051E8B148A9999C34.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/devtools/keys/pgp/8FC15A064950A99DD1BD14DD39E4B877E62EB915.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/devtools/keys/pgp/A2FF3A36AAA56654109064AB19802F8B0D70FC30.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/devtools/keys/pgp/B81B051F2D7FC867AAFF35A58DBD63B82072D77A.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/devtools/keys/pgp/E240B57E2C4630BA768E2F26FC1B547C8D8172C8.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/devtools/keys/pgp/F00B96D15228013FFC9C9D0393B11DAA4C197E3D.asc_research.md`

## Method Notes
- Files were read directly from local workspace.
- Metadata extraction used local `file`, `wc`, `sha256sum`, and `gpg --with-colons --show-keys` / `gpg --list-packets` against an isolated temporary `GNUPGHOME`.
