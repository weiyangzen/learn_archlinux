# Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-tumbleweed-x86_64/test-build

## Purpose
Build bootstrap script that fetches (or reuses) a branch tarball for `btrfs-progs`, unpacks it in `/tmp`, and runs CI default build configuration.

## Important Symbols / Config
- Usage contract: `$0 [branch name] [configure parameters]`.
- Source URL template: `https://github.com/kdave/btrfs-progs/archive/<branch>.tar.gz`.
- Defaults:
  - `branch=${1:-devel}`
  - filename base sanitization: `${branch/\//-}`.
- Compiler setup loop:
  - Symlinks `gcc`, `cc`, `cpp`, and related binutils wrappers to `/usr/bin/*-16`.
  - Enforces GCC 16 toolchain compatibility with container package set.
- Tarball resolution:
  - Reuses local non-empty tar if present.
  - Otherwise removes stale file and downloads via `wget`.
- Build entry: `ci/build-default "$@"` in extracted source tree.

## Dependencies
- Network access for GitHub download when tarball missing/empty.
- Tools: `wget`, `tar`, `ln`, `gcc`.
- Requires container-provided GCC 16 binaries and writable `/usr/bin` context.
- Upstream tree must contain `ci/build-default`.

## Integration Role
Core build phase used by Dockerfile `CMD`. Produces configured build directory consumed by `run-tests` for subsequent validation.

## Risks
- Mutates `/usr/bin` symlinks in-place; can have side effects if container is reused interactively.
- Branch names with unusual characters beyond `/` are not fully sanitized for file naming.
- Download path assumes GitHub archive endpoint stability and branch existence.
- No checksum/signature verification of downloaded tarball.

## Study Notes
- Script is intentionally optimized for fast iteration by preferring cached local tarballs when available.
- Tight coupling with Dockerfile comment “sync with script test-build” confirms compiler-version coordination is deliberate.
