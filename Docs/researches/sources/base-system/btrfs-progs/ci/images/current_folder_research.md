# Folder Research: sources/base-system/btrfs-progs/ci/images

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 7
- Recursive files: 45
- Direct child folders: 8

## Direct Child Folders

- `sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64`
- `sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64`
- `sources/base-system/btrfs-progs/ci/images/ci-musl-i386`
- `sources/base-system/btrfs-progs/ci/images/ci-musl-x86_64`
- `sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64`
- `sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-16.0-x86_64`
- `sources/base-system/btrfs-progs/ci/images/ci-openSUSE-tumbleweed-x86_64`
- `sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64`

## Direct File Signals

### `sources/base-system/btrfs-progs/ci/images/docker-build`

- Status: `OK`
- Builds a Docker image for the current CI image directory. It is intended to be run from a `ci-*` image folder that contains a `Dockerfile`.
- - `prefix=kdave`: Docker Hub/user namespace prefix used for local image tag naming.

### `sources/base-system/btrfs-progs/ci/images/docker-run`

- Status: `OK`
- Runs a previously built CI Docker image with optional Docker runtime arguments and an optional command payload.
- - `prefix=kdave`, `image=$(basename \`pwd\` | tr '[A-Z]' '[a-z]')`: resolves image tag from current directory.

### `sources/base-system/btrfs-progs/ci/images/images-base-update`

- Status: `OK`
- Updates base images for all local `ci-*` Dockerfiles by pulling each referenced `FROM` image.
- - Loop: `for dir in ci-*; do ...; done` iterates all CI image directories.

### `sources/base-system/btrfs-progs/ci/images/images-build-all`

- Status: `OK`
- Rebuilds all CI Docker images under `ci-*` directories.
- - Loop over `ci-*` directories.

### `sources/base-system/btrfs-progs/ci/images/images-push-all`

- Status: `OK`
- Pushes all `ci-*` images to Docker Hub with `latest` tag under the `kdave` namespace.
- - Safety notice: `echo "WARNING: You are not supposed to run this"`.

### `sources/base-system/btrfs-progs/ci/images/run-tests`

- Status: `OK`
- Runs the core btrfs-progs test suites in a target source/build directory, emitting detailed logs.
- - Shebang: `#!/bin/sh -x` enables command tracing for diagnostics.

### `sources/base-system/btrfs-progs/ci/images/test-build`

- Status: `OK`
- Downloads (or reuses cached) btrfs-progs branch tarball from GitHub, extracts it under `/tmp`, and runs default CI build.
- - Inputs:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
