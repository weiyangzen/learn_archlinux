# Research: sources/arch-packaging/mkinitcpio/meson.build

## Purpose
Primary build/install/test definition for mkinitcpio after meson migration.

## Important symbols/config
- Project metadata/version from `tools/dist.sh get-version`.
- Configures templated scripts (`mkinitcpio`, `lsinitcpio`, `functions`, `init*`, `shutdown`, `mkinitcpio.conf`) via `configure_file`.
- Build options wired from `meson.options`: systemd, kernel-install, alpm hooks, presets, docs, vconsole filename, systemd hook defaults.
- Creates empty configuration directories under `/etc` and lib paths.
- Defines `shellcheck` test suite target with explicit file allowlist.
- Defines test environment vars (`MKINITCPIO_*`) for development/test against build tree.
- Includes subdirs for hooks/install/kernel-install/libalpm/man/shell/systemd/tests/etc.

## Dependencies
- Meson >=1.4, systemd pkg-config (optional/feature), `systemd-udevd`, optional `shellcheck`.

## Integration role
- Canonical build graph and installation layout; central source of templating variables consumed in scripts.

## Risks
- Misconfigured options can omit critical runtime hooks/features.
- Reliance on systemd paths/tools may complicate non-systemd or cross-distro builds.

## Study notes
- `test_env` is key for running scripts from build tree without installation.
