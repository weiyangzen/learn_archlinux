# Research: `sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/test-build`

## Purpose
Fetches or reuses a branch tarball of `btrfs-progs`, unpacks it under `/tmp`, and runs the project’s default CI build script with forwarded configure options.

## Important Symbols / Config
- `urlbase="https://github.com/kdave/btrfs-progs/archive"`: source archive root.
- `branch=${1:-devel}`: default branch is `devel`.
- `fnbase="${branch/\//-}"`: branch slash normalized to filename-friendly form.
- Tarball naming:
  - local filename: `${fnbase}.tar.gz`
  - download URL: `${urlbase}/${branch}.tar.gz`
- Reuse/download logic:
  - if local tar exists and non-empty, reuse
  - else remove stale file and `wget` fresh tar
- Build step: `ci/build-default "$@"` inside unpacked source directory.

## Dependencies
- Network access to GitHub when local tar is absent/empty.
- `wget`, `tar`, shell utilities (provided by Dockerfile).
- Existence of `ci/build-default` in fetched source tree.

## Integration Role
Primary in-container build orchestrator used as default container `CMD`; prepares branch builds for optional `run-tests` execution.

## Risks
- Downloads unauthenticated branch archives by HTTPS only; no checksum pinning.
- Branch name input affects URL/path construction and could break on unusual refs.
- Assumes archive layout `btrfs-progs-<fnbase>` remains unchanged.

## Study Notes
- Designed for CI convenience and local reproducibility: pre-seeding `devel.tar.gz` allows offline/repeat runs without re-downloading.
