# Research: sources/base-system/btrfs-progs/ci/images/ci-musl-x86_64/test-build

## Purpose
In-container build driver that fetches (or reuses) a `btrfs-progs` branch tarball, unpacks it under `/tmp`, and runs the project CI build script with forwarded configure/build options.

## Important Symbols / Config
- `urlbase="https://github.com/kdave/btrfs-progs/archive"`: source archive base.
- `branch=${1:-devel}`: branch argument defaults to `devel`.
- `fnbase="${branch/\//-}"`: converts slash in branch names to dash for directory/file naming.
- `fname="${fnbase}.tar.gz"`, `url="${urlbase}/${branch}.tar.gz"`: local tarball filename and download URL.
- Cache logic:
  - If file exists and non-empty (`-f` and `-s`), reuse local tarball.
  - Else remove stale/empty file and `wget` fresh archive.
- Build invocation:
  - `tar xf "$fname"`
  - `cd "btrfs-progs-$fnbase"`
  - `ci/build-default "$@"` with remaining args.

## Dependencies
- Tools: `wget`, `tar`, POSIX shell.
- Network access to GitHub when local cache absent/empty.
- Assumes extracted directory naming pattern `btrfs-progs-<fnbase>`.
- Assumes upstream repo includes executable `ci/build-default` script.

## Integration Role
- Default `CMD` target inside the Docker image.
- Bridges container provisioning (Dockerfile) and actual compilation pipeline (project CI scripts).

## Risks
- Branch tarball URL is mutable; builds are not commit-pinned.
- Directory name assumption may break if upstream archive naming changes.
- No checksum/signature verification on downloaded source archive.
- Uses `/tmp` and repeated extraction; stale state can affect debugging unless cleaned manually.

## Study Notes
- Supports offline/repeat runs when `devel.tar.gz` is pre-provided in build context.
- Forwarded args make it flexible for feature toggles (as used by Dockerfile default CMD).
