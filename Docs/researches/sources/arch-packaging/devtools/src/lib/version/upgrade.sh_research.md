# Research: sources/arch-packaging/devtools/src/lib/version/upgrade.sh

## Purpose
Implements `pkgctl version upgrade`: checks each package against upstream, updates `PKGBUILD` (`pkgver`, reset `pkgrel`), and refreshes checksums, while reporting upgraded/up-to-date/failure outcomes.

## Important symbols and config
- `pkgctl_version_upgrade_usage()`: CLI help and options.
- `pkgctl_version_upgrade()`:
  - Flags: `--no-update-checksums`, `--verbose`.
  - Requires `nvchecker` command.
  - Defaults target to `.` when local `PKGBUILD` exists.
  - Starts spinner (`term_spinner_start`) and updates per-package status via `pkgctl_version_upgrade_spinner()`.
  - Per package:
    - Source `PKGBUILD`, derive `pkgbase`.
    - Call shared `get_upstream_version()` from `check.sh`.
    - Compare with `vercmp`.
    - If outdated: `pkgbuild_set_pkgver <new>`, `pkgbuild_set_pkgrel 1`.
    - Optional checksum refresh via `pkgbuild_update_checksums /dev/null`.
  - Prints grouped sections and summary; returns non-zero when failures exist.
- `pkgctl_version_upgrade_summary()`: aggregate counts.
- `pkgctl_version_upgrade_spinner()`: writes temp status file with current package phase and progress percentage.

## Dependencies
- Internal libs: `lib/common.sh`, `lib/version/check.sh`, `lib/util/pkgbuild.sh`, `lib/util/term.sh`.
- makepkg util: `/usr/share/makepkg/util/message.sh`.
- External commands/utilities: `nvchecker`, `vercmp`, `mktemp`, `mv`, and shell builtins.
- Runtime files: `PKGBUILD`, `.nvchecker.toml` (through `get_upstream_version`), package sources (for checksum updates).

## Integration role
- Mutation stage of the version-management pipeline.
- Consumes upstream resolution/policy logic from `check.sh` and edit/checksum utilities from `util/pkgbuild.sh`.
- Typically follows `version setup` (config generation) and/or `version check` (audit) in maintainer workflows.

## Risks and edge cases
- In-place PKGBUILD mutation is not transactional; failures during checksum update can leave partial upgrades (version bumped but checksum step failed).
- `pkgbuild_update_checksums` depends on source fetchability and tooling; network/source issues become failure entries.
- Uses direct `source ./PKGBUILD`; fragile PKGBUILD shell can break automation.
- When only one package is targeted, verbose mode auto-enables, which may be noisy for scripted callers expecting minimal output.
- Spinner temp-dir lifecycle depends on normal execution path; abrupt termination may leave artifacts.

## Study notes
- Clear separation: detection (`get_upstream_version` + `vercmp`) vs mutation (`pkgbuild_set_*`, checksum refresh).
- `--no-update-checksums` is useful for quick dry-ish upgrades but increases follow-up maintenance risk if forgotten.
- Summary categories differ slightly from check mode (`Upgraded` instead of `Out-of-date`) but share similar reporting structure.
