# Research: sources/base-system/btrfs-progs/ci/images/test-build

## Purpose
Downloads (or reuses cached) btrfs-progs branch tarball from GitHub, extracts it under `/tmp`, and runs default CI build.

## Important symbols/config
- Inputs:
  - Branch: first argument, default `devel`.
  - Extra configure/build params: remaining args passed through to `ci/build-default`.
- URL construction:
  - `urlbase="https://github.com/kdave/btrfs-progs/archive"`
  - `fnbase="${branch/\//-}"` maps `/` in branch names to `-` for local filename/dir compatibility.
  - `url="${urlbase}/${branch}.tar.gz"`.
- Cache behavior in `/tmp`:
  - Reuses non-empty local tarball if present.
  - Otherwise removes stale file and downloads via `wget`.
- Build step: `ci/build-default "$@"` inside extracted tree.

## Dependencies
- Shell: POSIX `sh` with parameter expansion features.
- Tools: `wget`, `tar`, `rm`, `cd`.
- Network access to GitHub.
- Assumes archive extracts to `btrfs-progs-$fnbase` directory.

## Integration role
Developer/CI convenience entrypoint for validating arbitrary branches in standardized build environment, likely used from CI images produced by sibling scripts.

## Risks
- `/tmp` caching may reuse outdated tarball for same branch name if upstream changed.
- Branch-to-directory normalization (`/` -> `-`) assumes GitHub archive naming convention remains stable.
- Limited integrity verification (no checksum/signature validation).

## Study notes
This script complements `docker-build`’s `devel.tar.gz` placeholder behavior and supports branch-centric regression checks without cloning full git history.
