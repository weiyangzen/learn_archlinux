# Folder Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/Dockerfile`

- Status: `OK`
- Defines a CI container image (`opensuse/leap:15.3`) for building and testing `btrfs-progs` branches in a controlled openSUSE Leap 15.3 environment.
- - `FROM opensuse/leap:15.3`: pins distro baseline.

### `sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/docker-build`

- Status: `OK`
- Build helper script that tags the local Docker image for this directory and ensures required build context files exist.
- - `prefix=kdave`: image namespace.

### `sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/docker-run`

- Status: `OK`
- Runtime wrapper for launching the CI image with host-device access and optional forwarded Docker flags/command.
- - `prefix=kdave`, dynamic `image` from current directory.

### `sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/run-tests`

- Status: `OK`
- Executes a curated sequence of `btrfs-progs` test targets from a specified source/build directory.
- - Shebang: `#!/bin/sh -x` enables command trace logging.

### `sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/test-build`

- Status: `OK`
- Build orchestration script that fetches or reuses a branch tarball for `btrfs-progs`, extracts it, and runs default CI build logic.
- - Usage comment: `$0 [branch name] [configure parameters]`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
