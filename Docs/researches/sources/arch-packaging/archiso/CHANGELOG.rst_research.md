# Research: sources/arch-packaging/archiso/CHANGELOG.rst

## Purpose
Chronological release history describing additions, changes, deprecations, fixes, and removals for archiso.

## Important Symbols/Config
- Uses structured sections per release: `Added`, `Changed`, `Deprecated`, `Fixed`, `Removed`.
- Top unreleased template section: `[XX] - YYYY-MM-DD`.
- Documented releases span from `51` (2021-02-01) to `88` (2026-03-26).
- Tracks major technical transitions: buildmodes (`iso/bootstrap/netboot`), boot mode consolidation, UEFI/systemd-boot evolution, architecture expansion, CI and reproducibility updates.

## Dependencies
- Contributor discipline per `CONTRIBUTING.rst` to update unreleased section.
- Release process that increments and finalizes entries.

## Integration Role
Primary change provenance for maintainers, packagers, and downstream users evaluating compatibility and migration steps.

## Risks
- High-volume manual edits can introduce omissions or inconsistent phrasing.
- Deprecation notices require careful downstream follow-up; missed migrations can break custom profiles.

## Study Notes
For behavior regressions, locate first version mention and correlate with scripts/config under `archiso/`, `configs/`, and CI definitions.
