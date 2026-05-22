# Research: sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/test-build

## Purpose
Fetches (or reuses) a branch tarball of `btrfs-progs`, extracts it in `/tmp`, and runs the project’s CI build helper with optional configure/build parameters.

## Important symbols/config
- `urlbase="https://github.com/kdave/btrfs-progs/archive"`: remote tarball source.
- `branch=${1:-devel}`: default branch/tag namespace.
- `fnbase="${branch/\//-}"`: maps `/` to `-` for local filename and extracted directory assumptions.
- `fname="${fnbase}.tar.gz"`, `url="${urlbase}/${branch}.tar.gz"`: computed artifact naming.
- `shift`: passes remaining args to downstream build step.
- Reuse/download logic:
  - Uses existing non-empty tarball if present.
  - Otherwise deletes stale file and downloads via `wget`.
- Build invocation: `ci/build-default "$@"` inside extracted tree.

## Dependencies
- Tools: `wget`, `tar`, POSIX shell utilities.
- Network access to GitHub when local tarball is missing or empty.
- Archive layout assumption: extraction creates `btrfs-progs-$fnbase`.
- Upstream project script `ci/build-default` must exist in selected branch.

## Integration role
Acts as container default command from Dockerfile; establishes build artifacts and compile validation before optional `run-tests` execution.

## Risks
- Branch name transformation (`/` -> `-`) must match GitHub archive extraction naming; unusual refs may break path expectation.
- No checksum/signature verification of downloaded tarball.
- Build reproducibility depends on mutable branch head when non-pinned branch names are used.

## Study notes
- The local tarball fast-path is designed for offline/repeat builds and faster iteration.
- Supports passing configure/build switches transparently to `ci/build-default` (e.g., `--disable-documentation`).
