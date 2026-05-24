# Folder Research: sources/base-system/btrfs-progs/ci

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 10
- Recursive files: 65
- Direct child folders: 2

## Direct Child Folders

- `sources/base-system/btrfs-progs/ci/actions`
- `sources/base-system/btrfs-progs/ci/images`

## Direct File Signals

### `sources/base-system/btrfs-progs/ci/README.md`

- Status: `OK`
- This file documents the `btrfs-progs` CI strategy: local container-based build/test workflows and hosted GitHub Actions usage. It serves as operator guidance for building CI images, running build-only checks, and runn...
- - CI branches called out: `devel`, `release-test`, `coverage-test`, `devel-ci`, and PR-triggered workflows.

### `sources/base-system/btrfs-progs/ci/build-default`

- Status: `OK`
- Minimal local CI build driver executed from repository top-level. It regenerates build system files, configures, compiles in parallel, and builds selected test/helper binaries.
- - Guard clause: requires `./autogen.sh` in current directory.

### `sources/base-system/btrfs-progs/ci/ci-build-almalinux10`

- Status: `OK`
- Build wrapper for validating a branch/tip of `btrfs-progs` inside the AlmaLinux 10 CI container image.
- - Source-root detection via `configure.ac` in `.` or `..`; exits on failure.

### `sources/base-system/btrfs-progs/ci/ci-build-centos8`

- Status: `OK`
- Containerized build wrapper for CentOS 8 compatibility checks from a selected git branch (default `HEAD`).
- - Source directory detection using `configure.ac` in current or parent directory.

### `sources/base-system/btrfs-progs/ci/ci-build-leap153`

- Status: `OK`
- Build validation wrapper targeting openSUSE Leap 15.3 container image, packaging a specified branch and running in-image build checks.
- - `CIIMAGEDIR=ci/images/ci-openSUSE-Leap-15.3-x86_64`.

### `sources/base-system/btrfs-progs/ci/ci-build-leap160`

- Status: `OK`
- Containerized CI build wrapper for openSUSE Leap 16.0, using a branch-generated tarball and image-local build scripts.
- - `CIIMAGEDIR=ci/images/ci-openSUSE-Leap-16.0-x86_64`.

### `sources/base-system/btrfs-progs/ci/ci-build-musl`

- Status: `OK`
- CI wrapper for building `btrfs-progs` against musl libc on x86_64, primarily to validate non-glibc portability.
- - `CIIMAGEDIR=ci/images/ci-musl-x86_64`.

### `sources/base-system/btrfs-progs/ci/ci-build-musl-i386`

- Status: `OK`
- 32-bit musl-oriented build wrapper that packages a selected branch and builds inside `ci-musl-i386` container.
- - `CIIMAGEDIR=ci/images/ci-musl-i386`.

### `sources/base-system/btrfs-progs/ci/ci-build-rockylinux9`

- Status: `OK`
- Packages selected source state and executes a build check in the Rocky Linux 9 CI image.
- - `CIIMAGEDIR=ci/images/ci-rockylinux-9-x86_64`.

### `sources/base-system/btrfs-progs/ci/ci-build-tumbleweed`

- Status: `OK`
- Build wrapper for openSUSE Tumbleweed container, validating current/selected branch on a rolling distribution profile.
- - `CIIMAGEDIR=ci/images/ci-openSUSE-tumbleweed-x86_64`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
