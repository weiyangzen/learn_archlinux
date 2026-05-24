# Folder Research: sources/arch-packaging/mkinitcpio

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 24
- Recursive files: 208
- Direct child folders: 12

## Direct Child Folders

- `sources/arch-packaging/mkinitcpio/hooks`
- `sources/arch-packaging/mkinitcpio/install`
- `sources/arch-packaging/mkinitcpio/kernel-install`
- `sources/arch-packaging/mkinitcpio/libalpm`
- `sources/arch-packaging/mkinitcpio/man`
- `sources/arch-packaging/mkinitcpio/mkinitcpio.d`
- `sources/arch-packaging/mkinitcpio/shell`
- `sources/arch-packaging/mkinitcpio/systemd`
- `sources/arch-packaging/mkinitcpio/test`
- `sources/arch-packaging/mkinitcpio/tmpfiles`
- `sources/arch-packaging/mkinitcpio/tools`
- `sources/arch-packaging/mkinitcpio/udev`

## Direct File Signals

### `sources/arch-packaging/mkinitcpio/.editorconfig`

- Status: `OK`
- Repository-wide editor behavior contract for whitespace, encoding, and indentation in mkinitcpio sources.
- - `root = true` marks this as top-level EditorConfig for the submodule.

### `sources/arch-packaging/mkinitcpio/.git`

- Status: `OK`
- Git indirection file for a submodule-like working tree.
- - Single pointer: `gitdir: ../../../.git/modules/sources/arch-packaging/mkinitcpio`.

### `sources/arch-packaging/mkinitcpio/.git-blame-ignore-revs`

- Status: `OK`
- Configures revision(s) that `git blame` should ignore, usually for bulk reformatting or mechanical changes.
- - Contains one commit hash: `74df59109c9cce3c831c2314b4e8b85afe0f4c25`.

### `sources/arch-packaging/mkinitcpio/.gitignore`

- Status: `OK`
- Excludes generated docs, archives, backups, and build artifacts from version control.
- - Ignores generated manpages: `mkinitcpio.8`, `mkinitcpio.conf.5`, `lsinitcpio.1`.

### `sources/arch-packaging/mkinitcpio/.gitlab-ci.yml`

- Status: `OK`
- Defines GitLab CI quality gates for shell linting, Bats tests, and optional coverage.
- - Single stage: `check`.

### `sources/arch-packaging/mkinitcpio/.mailmap`

- Status: `OK`
- Canonicalizes contributor identities across historical email/name variants.
- - Maps alternate identities for core maintainers (e.g., `heftig`, `tpowa`) to canonical addresses.

### `sources/arch-packaging/mkinitcpio/.shellcheckrc`

- Status: `OK`
- Project-specific ShellCheck policy tuning.
- - Enables rules: `avoid-nullary-conditions`, `deprecate-which`, `quote-safe-variables`, `require-double-brackets`.

### `sources/arch-packaging/mkinitcpio/AUTHORS`

- Status: `OK`
- Human-readable contributor roster for mkinitcpio.
- - Includes a broad historical set of maintainers/contributors plus note to use git log for full list.

### `sources/arch-packaging/mkinitcpio/CHANGELOG`

- Status: `OK`
- Chronological release notes describing features, breaking changes, bugfixes, and contributor credits.
- - Recent major entries: `v41` (2026-04-26), `v40` (2025-11-04), `v39.x`, `v38.x`, etc.

### `sources/arch-packaging/mkinitcpio/CODEOWNERS`

- Status: `OK`
- Assigns reviewer/maintainer ownership by subsystem and path.
- - Sections cover `kernel-install`, `test suite`, `cryptsetup`, `lvm2`, `mdadm`, `systemd`, and `sd-encrypt PKCS11` paths.

### `sources/arch-packaging/mkinitcpio/CONTRIBUTING.adoc`

- Status: `OK`
- Developer style and workflow guide for mkinitcpio contributions.
- - Coding standards: prefer bash-native constructs (`[[ ]]`), strict naming conventions (local/global/API variables), heavy quoting.

### `sources/arch-packaging/mkinitcpio/LICENSE`

- Status: `OK`
- Project licensing terms.
- - Full GNU GPL v2 text (`GPL-2.0-only`), including warranty disclaimer and redistribution/modification terms.

### `sources/arch-packaging/mkinitcpio/Makefile`

- Status: `OK`
- Compatibility wrapper and release helper now that meson is primary build system.
- - `all/prepare/install/check/shellcheck/coverage` print meson guidance instead of performing legacy make builds.

### `sources/arch-packaging/mkinitcpio/PKGBUILD`

- Status: `OK`
- Arch packaging recipe for `mkinitcpio-git` development package.
- - `pkgname=mkinitcpio-git`, `conflicts=('mkinitcpio')`, `provides=("mkinitcpio=$pkgver" "initramfs")`.

### `sources/arch-packaging/mkinitcpio/README.adoc`

- Status: `OK`
- Top-level project overview, dependency summary, contributing entrypoints, and docs pointers.
- - Defines mandatory runtime dependencies (busybox static binary in `/usr/lib/initcpio/busybox`, kmod, util-linux, libarchive, GNU tools, gzip/zstd).

### `sources/arch-packaging/mkinitcpio/functions`

- Status: `OK`
- Core bash function library for mkinitcpio build-time behavior: option parsing, module/file inclusion, dependency resolution, buildroot setup, and hook orchestration.
- - CLI parsing: `parseopts` supports short/long options with ambiguity handling.

### `sources/arch-packaging/mkinitcpio/init`

- Status: `OK`
- Busybox-ash PID1 init script for initramfs boot flow (non-systemd runtime path).
- - Sources `/init_functions` and `/config` generated by mkinitcpio.

### `sources/arch-packaging/mkinitcpio/init_functions`

- Status: `OK`
- Shared ash runtime library for early boot scripts (`init` and runtime hooks).
- - Cmdline parsing stack: `parse_cmdline`, `parse_cmdline_item`, `process_cmdline_param`, `getarg` with `/tmp/cmdline` cache.

### `sources/arch-packaging/mkinitcpio/lsinitcpio`

- Status: `OK`
- Inspection/extraction tool for initramfs and UKI images.
- - Actions: list (`-l` default), analyze (`-a`), show config (`-c`), extract (`-x`).

### `sources/arch-packaging/mkinitcpio/meson.build`

- Status: `OK`
- Primary build/install/test definition for mkinitcpio after meson migration.
- - Project metadata/version from `tools/dist.sh get-version`.

### `sources/arch-packaging/mkinitcpio/meson.options`

- Status: `OK`
- Defines user-facing meson build toggles for packaging/features.
- - `systemd` feature option default enabled.

### `sources/arch-packaging/mkinitcpio/mkinitcpio`

- Status: `OK`
- Main mkinitcpio CLI engine: parses options/presets, assembles buildroot, runs hooks, packages initramfs, optionally builds UKIs, and runs post hooks.
- - Core globals configure library/config/hook paths via templated defaults and `MKINITCPIO_*` env overrides.

### `sources/arch-packaging/mkinitcpio/mkinitcpio.conf`

- Status: `OK`
- Default configuration template for mkinitcpio image composition.
- - Arrays: `MODULES`, `BINARIES`, `FILES`, `HOOKS`.

### `sources/arch-packaging/mkinitcpio/shutdown`

- Status: `OK`
- Initramfs shutdown/kexec helper script to unmount and tear down stacked block devices cleanly before final power action.
- - Device teardown functions:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
