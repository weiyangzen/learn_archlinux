# Group Research: group-000396-0b1d7341ac80

## Scope summary
This group covers three OpenPGP public key files under `archiso` packaging (`sources/arch-packaging/packages/archiso/keys/pgp/`). Two fingerprints are directly used by `PKGBUILD` `validpgpkeys` for signed source/tag verification, while one appears legacy.

## Key findings
- `991F6E3F0765CF6295888586139B09DA5BF0D338` (David Runge) is actively referenced in `validpgpkeys` but shows expiration at `2026-05-09 UTC`.
- `BB8E6F1B81CF0BB301D74D1CBF425A01E68B38EF` (nl6720) is actively referenced in `validpgpkeys`; a listed signing subkey expired at `2026-01-31 UTC`.
- `C7E7849466FE2358343588377258734B41C31549` (older David Runge key) is expired and not currently referenced by `validpgpkeys`.
- Repository integration points:
  - `sources/arch-packaging/packages/archiso/PKGBUILD` defines active trust fingerprints.
  - `sources/arch-packaging/packages/archiso/REUSE.toml` includes `keys/**` under 0BSD annotation.

## Risks across group
- Time-sensitive key expiry is the primary operational risk for reproducible package verification.
- Co-locating active and legacy keys without explicit status markers can create maintenance mistakes.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/packages/archiso/keys/pgp/991F6E3F0765CF6295888586139B09DA5BF0D338.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/archiso/keys/pgp/BB8E6F1B81CF0BB301D74D1CBF425A01E68B38EF.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/archiso/keys/pgp/C7E7849466FE2358343588377258734B41C31549.asc_research.md`
