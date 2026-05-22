# Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-16.0-x86_64/test-build

## Purpose
Downloads (or reuses cached) branch tarballs from `kdave/btrfs-progs`, unpacks them in `/tmp`, then runs the project CI build helper.

## Important Symbols / Config
- `urlbase="https://github.com/kdave/btrfs-progs/archive"`.
- `branch=${1:-devel}`: default branch/ref is `devel`.
- `fnbase="${branch/\//-}"`: normalizes slashes in ref names for filesystem-safe tar directory expectations.
- `fname="${fnbase}.tar.gz"`, `url="${urlbase}/${branch}.tar.gz"`.
- Cache logic:
  - Reuses local tar if file exists and size > 0.
  - Otherwise removes stale file and downloads via `wget`.
- Build handoff:
  - `tar xf "$fname"`
  - `cd "btrfs-progs-$fnbase"`
  - `ci/build-default "$@"` forwards remaining configure/build arguments.

## Dependencies
- POSIX shell.
- Network access to GitHub archive endpoint when cache is missing.
- `wget`, `tar`, and writable `/tmp`.
- Extracted source must include executable `ci/build-default` script.

## Integration Role
Core build bootstrap script referenced by Docker `CMD`. It bridges external source retrieval and in-tree standardized CI build procedure.

## Risks
- Depends on GitHub availability and branch/ref validity.
- Branch-to-directory naming assumption (`btrfs-progs-$fnbase`) must match archive layout.
- Limited integrity guarantees: no checksum/signature verification for downloaded tarball.
- Uses `/tmp` shared workspace; concurrent runs can collide on identical branch filenames.

## Study Notes
- `docker-build` intentionally creates placeholder `devel.tar.gz`; this script handles empty-file replacement safely.
- Optional extra arguments enable testing alternate configure flags (e.g., `--disable-zoned` from Docker CMD).
