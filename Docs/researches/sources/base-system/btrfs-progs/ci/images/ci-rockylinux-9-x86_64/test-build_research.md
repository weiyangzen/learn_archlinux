# Research: sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/test-build

## Purpose
Build bootstrap script that fetches (or reuses) a branch tarball for `btrfs-progs`, unpacks it under `/tmp`, and runs `ci/build-default` with optional configure flags.

## Important Symbols / Config
- `urlbase="https://github.com/kdave/btrfs-progs/archive"`.
- `branch=${1:-devel}` default branch selector.
- `fnbase="${branch/\//-}"`: normalizes one `/` in branch name for filename/dir compatibility.
- `fname="$fnbase.tar.gz"`, `url="$urlbase/$branch.tar.gz"`.
- Tarball reuse check: `-f` and non-empty (`-s`) avoids re-download.
- Build entry: `ci/build-default "$@"` after `shift` to pass remaining parameters as build options.

## Dependencies
- POSIX shell, `wget`, `tar`, and network access to GitHub unless local tarball exists.
- Expected extracted directory naming pattern `btrfs-progs-$fnbase`.
- Upstream `ci/build-default` script inside downloaded source tree.

## Integration Role
- Default `CMD` target of the Docker image; first stage in CI lifecycle.
- Provides deterministic handoff to `run-tests` by creating a compiled source tree.

## Risks
- Uses live branch tarballs; reproducibility changes as branch tip moves.
- String substitution only replaces first slash in branch name; unusual branch paths could mismatch extracted names.
- Minimal integrity checks (download success implied by `wget`/`tar` exit codes only).

## Study Notes
- Supports offline-ish reuse when tarball already present in container build context.
- Clear split between source acquisition and canonical upstream build routine (`ci/build-default`).
