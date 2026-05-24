# Folder Research: sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/Dockerfile`

- Status: `OK`
- Defines a Rocky Linux 9 CI container image used to build and test `btrfs-progs` branches in a reproducible environment.
- - `FROM rockylinux:9`: base OS for CI parity.

### `sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/docker-build`

- Status: `OK`
- Build wrapper for the local CI Docker image, deriving the image tag from the current directory name.
- - `prefix=kdave`: namespace for image tags.

### `sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/docker-run`

- Status: `OK`
- Runs the CI image with optional Docker flags and an optional in-container command, while preserving interactive TTY behavior when available.
- - `prefix=kdave`, `image=<cwd basename lowercased>`: resolves container image tag.

### `sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/run-tests`

- Status: `OK`
- Executes the key `btrfs-progs` test targets from a given build directory, with shell tracing enabled for diagnostics.
- - Shebang `#!/bin/sh -x`: enables command echo tracing.

### `sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/test-build`

- Status: `OK`
- Build bootstrap script that fetches (or reuses) a branch tarball for `btrfs-progs`, unpacks it under `/tmp`, and runs `ci/build-default` with optional configure flags.
- - `urlbase="https://github.com/kdave/btrfs-progs/archive"`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
