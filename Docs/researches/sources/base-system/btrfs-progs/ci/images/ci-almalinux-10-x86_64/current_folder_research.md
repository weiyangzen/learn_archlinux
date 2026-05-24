# Folder Research: sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/Dockerfile`

- Status: `OK`
- Defines a CI container image (`almalinux:10`) used to build and test `btrfs-progs` branches in a controlled AlmaLinux 10 x86_64 environment.
- - `FROM almalinux:10`: base OS and package ecosystem.

### `sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/docker-build`

- Status: `OK`
- Build helper for the AlmaLinux 10 CI image; normalizes image naming and ensures required build-context artifact presence.
- - `prefix=kdave`: fixed Docker namespace prefix.

### `sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/docker-run`

- Status: `OK`
- Runs the previously built CI image with optional Docker runtime flags and optional command override, while preserving host device visibility needed by filesystem tests.
- - `prefix=kdave`, `image=$(basename \`pwd\` | tr '[A-Z]' '[a-z]')`: computes target image tag.

### `sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/run-tests`

- Status: `OK`
- Executes the btrfs-progs test targets in sequence from a prepared source tree directory, with shell tracing enabled.
- - Shebang `#!/bin/sh -x`: enables command trace for debugging/logging.

### `sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/test-build`

- Status: `OK`
- Fetches (or reuses) a branch tarball of `btrfs-progs`, extracts it in `/tmp`, and runs the project’s CI build helper with optional configure/build parameters.
- - `urlbase="https://github.com/kdave/btrfs-progs/archive"`: remote tarball source.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
