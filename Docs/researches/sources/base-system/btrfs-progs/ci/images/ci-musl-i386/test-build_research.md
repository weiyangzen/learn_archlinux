# Research: sources/base-system/btrfs-progs/ci/images/ci-musl-i386/test-build

## Purpose
Container-side build-test driver that fetches or reuses a btrfs-progs source tarball for a given branch and runs the standard CI build routine.

## Important symbols/config
- Shebang: `#!/bin/sh`.
- Usage contract: `$0 [branch name] [configure parameters]`.
- Source location:
  - `urlbase="https://github.com/kdave/btrfs-progs/archive"`.
  - `branch=${1:-devel}` default branch `devel`.
  - `fnbase="${branch/\//-}"` transforms first `/` to `-` for local filename/dir compatibility.
  - `fname="${fnbase}.tar.gz"`, `url="${urlbase}/${branch}.tar.gz"`.
- Cache/reuse logic in `/tmp`:
  - If tar exists and non-empty: reuse.
  - Else: remove stale file and `wget` new tarball.
- Build execution:
  - Extract tar, `cd "btrfs-progs-$fnbase"`.
  - Invoke `ci/build-default "$@"` with remaining configure args.

## Dependencies
- Runtime tools: `wget`, `tar`, shell utilities.
- Network access to GitHub when tarball cache is absent/empty.
- Expected archive layout `btrfs-progs-<fnbase>`.
- Presence of `ci/build-default` script in downloaded source tree.

## Integration role
- Default `CMD` entrypoint of the CI Docker image.
- Connects image toolchain with upstream source snapshot and standardized build procedure.

## Risks
- Relies on external network availability and GitHub URL stability unless cached tarball exists.
- `${branch/\//-}` only replaces first slash; unusual branch names with multiple slashes could mismatch expected extracted directory naming.
- No checksum/signature verification for downloaded tarballs.

## Study notes
- Script supports deterministic offline-ish reruns when tarball is pre-seeded in image/context.
- Remaining CLI args are forwarded directly, enabling per-run configure matrix testing.
