# Research: sources/arch-packaging/mkinitcpio-archiso/CHANGELOG.rst

## Purpose
Release history and unreleased-entry template documenting behavior and maintenance changes over versions.

## Important symbols/config
- Uses Keep-a-Changelog-like sections: `Added`, `Changed`, `Deprecated`, `Fixed`, `Removed`.
- Contains unreleased placeholder `[XX] - YYYY-MM-DD`.
- Tracks versions from `v58` onward as standalone project era.
- Notable themes:
  - boot device discovery and timeout logic (`archisosearchuuid`, `archisosearchfilename`, `rootdelay`).
  - copy-to-RAM heuristics and optical-drive handling.
  - migration to mkinitcpio helper APIs (`getarg`, `add_udev_rule`, symlink handling).
  - signature verification evolution (GPG/CMS, cert handling).
  - deprecation/removal of hooks moved into mkinitcpio core.

## Dependencies
- Coupled to contributor workflow in `CONTRIBUTING.rst` (mandatory changelog updates).
- Reflects compatibility surface with `mkinitcpio`, `lvm2`, boot protocols and initramfs runtime behaviors.

## Integration role
Acts as the primary behavioral audit trail for maintainers, package integrators, and downstream debugging.

## Risks
- If entries are incomplete, release-impact analysis and regression triage degrade.
- Dense technical changes require cross-reading hook scripts for full operational implications.

## Study notes
- File reveals strong emphasis on early-userspace reliability and reducing custom logic in favor of upstream mkinitcpio capabilities.
