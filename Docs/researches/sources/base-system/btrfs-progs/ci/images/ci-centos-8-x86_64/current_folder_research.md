# Folder Research: sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/Dockerfile`

- Status: `OK`
- Defines a CentOS 8-based CI container image for building and testing `btrfs-progs` branches, including toolchain, build dependencies, and test/runtime utilities.
- - `FROM centos:8`: pinned major platform baseline for compatibility testing.

### `sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/docker-build`

- Status: `OK`
- Build helper script to create the Docker image from the current directory, with naming derived from directory basename.
- - `prefix=kdave`: Docker image namespace prefix.

### `sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/docker-run`

- Status: `OK`
- Wrapper to run the CI container with optional Docker flags and command passthrough, while enabling privileged device access required by filesystem tests.
- - `prefix=kdave` and inferred `image` naming mirror `docker-build`.

### `sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/run-tests`

- Status: `OK`
- Runs a defined sequence of `btrfs-progs` test targets from a specified source/build directory.
- - `#!/bin/sh -x`: enables command tracing for easier CI diagnostics.

### `sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/test-build`

- Status: `OK`
- Fetches or reuses a branch tarball of `btrfs-progs`, unpacks it under `/tmp`, and runs the project’s default CI build script with forwarded configure options.
- - `urlbase="https://github.com/kdave/btrfs-progs/archive"`: source archive root.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
