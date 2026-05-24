# Folder Research: sources/arch-packaging/arch-install-scripts

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 13
- Recursive files: 27
- Direct child folders: 3

## Direct Child Folders

- `sources/arch-packaging/arch-install-scripts/completion`
- `sources/arch-packaging/arch-install-scripts/doc`
- `sources/arch-packaging/arch-install-scripts/test`

## Direct File Signals

### `sources/arch-packaging/arch-install-scripts/.editorconfig`

- Status: `OK`
- Defines editor and formatting conventions for this repository subtree to keep generated scripts and build files consistent.
- - `root = true`: stops EditorConfig lookup at this file.

### `sources/arch-packaging/arch-install-scripts/.git`

- Status: `OK`
- Stores the gitdir indirection for a git submodule/worktree-style checkout of `arch-install-scripts` inside the monorepo.
- - Single pointer line: `gitdir: ../../../.git/modules/sources/arch-packaging/arch-install-scripts`.

### `sources/arch-packaging/arch-install-scripts/.gitattributes`

- Status: `OK`
- Controls archive/export behavior for selected repository metadata files.
- - `.gitattributes export-ignore`

### `sources/arch-packaging/arch-install-scripts/.gitignore`

- Status: `OK`
- Prevents generated artifacts and temporary files from being tracked.
- - Editor backup: `*~`

### `sources/arch-packaging/arch-install-scripts/.gitlab-ci.yml`

- Status: `OK`
- Defines CI validation jobs for shell quality and test execution.
- - One stage: `check`.

### `sources/arch-packaging/arch-install-scripts/COPYING`

- Status: `OK`
- Provides the full legal license text governing redistribution/modification of the project.
- - GNU GPL Version 2 (June 1991) full terms.

### `sources/arch-packaging/arch-install-scripts/Makefile`

- Status: `OK`
- Build, test, lint, manpage generation, and install orchestration for `arch-install-scripts`.
- - Version variable: `VER=26`.

### `sources/arch-packaging/arch-install-scripts/README.md`

- Status: `OK`
- Short project overview, dependency list, and license pointer.
- - Describes project as automation helpers for Arch Linux installation tasks.

### `sources/arch-packaging/arch-install-scripts/arch-chroot.in`

- Status: `OK`
- Implements chroot entry utility with two execution strategies: classic mount+`chroot`, or `systemd-run`-based containerized chroot.
- - Includes shared logic via `m4_include(common)`.

### `sources/arch-packaging/arch-install-scripts/common`

- Status: `OK`
- Shared shell utility library for `arch-chroot` and `pacstrap`, handling logging, mount lifecycle, chroot setup modes, and environment/function re-declaration.
- - Logging primitives: `out`, `msg`, `warning`, `error`, `die`.

### `sources/arch-packaging/arch-install-scripts/fstab-helpers`

- Status: `OK`
- Provides reusable helpers and filesystem metadata tables for `genfstab` mount parsing and option normalization.
- - `declare -A pseudofs_types`: extensive pseudo-filesystem registry (derived from util-linux list).

### `sources/arch-packaging/arch-install-scripts/genfstab.in`

- Status: `OK`
- Generates fstab entries from currently mounted filesystems under a target root, including swap handling.
- - Includes helper library: `m4_include(fstab-helpers)`.

### `sources/arch-packaging/arch-install-scripts/pacstrap.in`

- Status: `OK`
- Installs base or user-specified packages into a target root using pacman, including optional keyring/mirrorlist/config propagation.
- - Includes shared mount/namespace helpers via `m4_include(common)`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
