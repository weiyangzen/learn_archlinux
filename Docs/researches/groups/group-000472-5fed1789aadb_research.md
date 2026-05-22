# Group Research Trace: group-000472-5fed1789aadb

## Scope Summary
This group covers three OpenPGP public key files under `sources/arch-packaging/packages/mkinitcpio-archiso/keys/pgp/`. All files are readable text armor and function as trust anchors for package/signature verification in Arch packaging workflows.

## Cross-File Observations
- Two files belong to `David Runge <dvzrv@archlinux.org>` and represent different key lifecycles:
- `C7E7...1549` expired in 2023 (legacy key).
- `991F...D338` expired on 2026-05-09 (newer, multi-subkey set).
- One file belongs to `nl6720` with multiple UIDs and an active signing subkey expiring 2026-08-31.
- Operational risk focus is key expiry/rotation and ensuring tooling distinguishes active and legacy verification paths.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/packages/mkinitcpio-archiso/keys/pgp/991F6E3F0765CF6295888586139B09DA5BF0D338.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/mkinitcpio-archiso/keys/pgp/BB8E6F1B81CF0BB301D74D1CBF425A01E68B38EF.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/mkinitcpio-archiso/keys/pgp/C7E7849466FE2358343588377258734B41C31549.asc_research.md`
