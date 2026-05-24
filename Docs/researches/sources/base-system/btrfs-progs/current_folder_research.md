# Folder Research: sources/base-system/btrfs-progs

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 30
- Recursive files: 959
- Direct child folders: 18

## Direct Child Folders

- `sources/base-system/btrfs-progs/.github`
- `sources/base-system/btrfs-progs/Documentation`
- `sources/base-system/btrfs-progs/check`
- `sources/base-system/btrfs-progs/ci`
- `sources/base-system/btrfs-progs/cmds`
- `sources/base-system/btrfs-progs/common`
- `sources/base-system/btrfs-progs/config`
- `sources/base-system/btrfs-progs/convert`
- `sources/base-system/btrfs-progs/crypto`
- `sources/base-system/btrfs-progs/image`
- `sources/base-system/btrfs-progs/include`
- `sources/base-system/btrfs-progs/kernel-lib`
- `sources/base-system/btrfs-progs/kernel-shared`
- `sources/base-system/btrfs-progs/libbtrfs`
- `sources/base-system/btrfs-progs/libbtrfsutil`
- `sources/base-system/btrfs-progs/mkfs`
- `sources/base-system/btrfs-progs/tests`
- `sources/base-system/btrfs-progs/tune`

## Direct File Signals

### `sources/base-system/btrfs-progs/.codespellrc`

- Status: `OK`
- Defines repository spell-check behavior for `codespell`, including skip paths and project-specific accepted words.
- - `[codespell]` section with `skip=.git*,*.svg,*.css,.codespellrc,fsck-tests`.

### `sources/base-system/btrfs-progs/.editorconfig`

- Status: `OK`
- Enforces baseline formatting conventions across editors for this codebase.
- - Global: `end_of_line=lf`, `insert_final_newline=true`, `trim_trailing_whitespace=true`, `charset=utf-8`.

### `sources/base-system/btrfs-progs/.git`

- Status: `OK`
- Marks this directory as a Git submodule/worktree pointer rather than a standalone `.git/` directory.
- - Single line: `gitdir: ../../../.git/modules/sources/base-system/btrfs-progs`.

### `sources/base-system/btrfs-progs/.gitignore`

- Status: `OK`
- Defines ignored build artifacts, generated files, test outputs, and tooling byproducts for btrfs-progs.
- - Ignores compiled binaries (`btrfs`, `mkfs.btrfs`, static variants, tests utilities).

### `sources/base-system/btrfs-progs/.readthedocs.yaml`

- Status: `OK`
- Configures Read the Docs build pipeline for project documentation.
- - `version: 2` RTD config schema.

### `sources/base-system/btrfs-progs/64-btrfs-dm.rules`

- Status: `OK`
- Udev rule for Btrfs on device-mapper devices; notifies btrfs built-in helper once mapper name exists.
- - Guards: `SUBSYSTEM==block`, `KERNEL==dm-*`, `ACTION add|change`, `ID_FS_TYPE==btrfs`.

### `sources/base-system/btrfs-progs/64-btrfs-zoned.rules`

- Status: `OK`
- Udev rule that sets a safe I/O scheduler for host-managed zoned Btrfs devices.
- - Guards: `SUBSYSTEM==block`, `ACTION add|change`, `ID_FS_TYPE==btrfs`.

### `sources/base-system/btrfs-progs/CHANGES`

- Status: `OK`
- Primary historical changelog for btrfs-progs releases and point releases.
- - 158 release headers from `btrfs-progs-3.12 (2013-11-25)` through `btrfs-progs-7.0 (2026-05-09)`.

### `sources/base-system/btrfs-progs/COPYING`

- Status: `OK`
- Provides full GNU GPL v2 license text governing btrfs-progs distribution/modification.
- - License version: GNU General Public License, Version 2 (June 1991).

### `sources/base-system/btrfs-progs/INSTALL`

- Status: `OK`
- Canonical build/install instructions and dependency matrix for btrfs-progs.
- - Core deps: `libuuid`, `libblkid`, `liblzo2`, `zlib`, `libzstd>=1.0.0`.

### `sources/base-system/btrfs-progs/Makefile`

- Status: `OK`
- Primary build orchestration for tools, libraries, tests, docs, install, and cleanup in btrfs-progs.
- - Includes generated `Makefile.inc`; hard-fails if absent (`please configure first`).

### `sources/base-system/btrfs-progs/Makefile.extrawarn`

- Status: `OK`
- Encapsulates compiler warning policy and feature-detection helpers for optional strict warning modes.
- - Helper macros: `try-run`, `cc-option`, `cc-disable-warning`.

### `sources/base-system/btrfs-progs/Makefile.inc.in`

- Status: `OK`
- Autoconf template for generated `Makefile.inc` containing environment paths, feature toggles, and dependency/link settings.
- - Tool/path placeholders: `@CC@`, `@AR@`, `@INSTALL@`, `@prefix@`, `@bindir@`, `@libdir@`.

### `sources/base-system/btrfs-progs/README.md`

- Status: `OK`
- Top-level project overview: scope, release model, contribution workflow, compatibility policy, and references.
- - Declares utilities: `btrfs`, `mkfs.btrfs`, `btrfs.box`, `libbtrfsutil` (C/Python).

### `sources/base-system/btrfs-progs/TODO.md`

- Status: `OK`
- Backlog-style note of future work areas across core, UX, mkfs/convert, tests, docs, and integrations.
- - Stability items emphasize error propagation and transaction I/O handling.

### `sources/base-system/btrfs-progs/VERSION`

- Status: `OK`
- Stores project version identifier consumed by release/build tooling.
- - Current value: `v7.0`.

### `sources/base-system/btrfs-progs/autogen.sh`

- Status: `OK`
- Bootstrap script that generates autotools build system files from SCM checkout.
- - Validates top-level invocation by checking `btrfs.c` presence.

### `sources/base-system/btrfs-progs/btrfs-completion`

- Status: `OK`
- Bash completion script for `btrfs` command groups and selected subcommand argument patterns.
- - Entry function `_btrfs` plus helper `_btrfs_mnts` (mountpoint discovery via `mount -t btrfs | awk '{print $3}'`).

### `sources/base-system/btrfs-progs/btrfs-corrupt-block.c`

- Status: `OK`
- Implements a destructive test utility to intentionally corrupt Btrfs on-disk structures for validation/recovery testing.
- - Main operation switches: extent/chunk record corruption, full extent/chunk tree corruption, inode/file-extent metadata edits, key/item/dir-item/block-group corruption, checksum deletion.

### `sources/base-system/btrfs-progs/btrfs-crc.c`

- Status: `OK`
- Small utility to compute Btrfs CRC32C for strings or brute-force strings matching a target checksum.
- - Usage modes:

### `sources/base-system/btrfs-progs/btrfs-debugfs`

- Status: `OK`
- Python debug utility that queries Btrfs metadata via search ioctl to print file extent mappings or data block-group usage.
- - Defines ctypes structs for `btrfs_ioctl_search_args`, `btrfs_ioctl_search_header`, extent/block-group items.

### `sources/base-system/btrfs-progs/btrfs-find-root.c`

- Status: `OK`
- Scans metadata/system block groups to locate plausible historical tree roots by generation/level, useful for recovery analysis.
- - Core data model: per-generation cache (`btrfs_find_root_gen_cache`) storing highest-level blocks and candidate extents.

### `sources/base-system/btrfs-progs/btrfs-map-logical.c`

- Status: `OK`
- Maps logical Btrfs addresses to physical device stripes and can optionally dump extent data to a file/stdout.
- - CLI: `-l` logical offset (required), `-c` mirror, `-b` bytes, `-o` output path (`-` for stdout data + stderr mapping info).

### `sources/base-system/btrfs-progs/btrfs-sb-mod.c`

- Status: `OK`
- `btrfs-sb-mod` is a low-level offline superblock editor for Btrfs images/devices. It reads the primary superblock at `BTRFS_SUPER_INFO_OFFSET`, applies field-level operations, recalculates checksum if needed, and writ...
- - `BLOCKSIZE` and static `buf[4096]`: fixed-size read/write unit for superblock I/O.

### `sources/base-system/btrfs-progs/btrfs-select-super.c`

- Status: `OK`
- `btrfs-select-super` restores the primary superblock by copying from a selected mirror superblock (`-s 1` or `-s 2` style selection constrained by `BTRFS_SUPER_MIRROR_MAX`).
- - `select_super_usage[]` and `select_super_cmd`: usage/help metadata.

### `sources/base-system/btrfs-progs/btrfs.c`

- Status: `OK`
- Primary CLI entrypoint for `btrfs-progs`. It parses global options, resolves command groups/subcommands (with abbreviation support), enforces command capability flags (format/dry-run), and dispatches execution.
- - Help/usage text:

### `sources/base-system/btrfs-progs/configure.ac`

- Status: `OK`
- Autoconf build configuration for `btrfs-progs`. It defines package metadata, probes compiler/platform capabilities, selects optional features, validates required libraries/functions, and emits build-time configuration...
- - Package/version setup:

### `sources/base-system/btrfs-progs/fsck.btrfs`

- Status: `OK`
- Compatibility wrapper script for the `fsck.btrfs` interface expected by generic system fsck flows. It intentionally performs no filesystem repair/check action and exits success for existing devices, while guiding user...
- - Shebang: `#!/bin/sh -f`.

### `sources/base-system/btrfs-progs/inject-error`

- Status: `OK`
- Developer utility script to manage and inspect `inject_error(0x...)` cookies in the source tree. It validates uniqueness of existing cookies and can generate new random cookie values.
- - Shebang: `#!/usr/bin/python3`.

### `sources/base-system/btrfs-progs/show-blocks`

- Status: `OK`
- Legacy Python visualization tool that plots Btrfs block distribution (metadata vs data, with metadata grouped by root) into a 2D scatter-style image. Input comes from `btrfs inspect-internal dump-tree -e <device>` or...
- - Shebang: `#!/usr/bin/env python` (Python 2-era style code).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
