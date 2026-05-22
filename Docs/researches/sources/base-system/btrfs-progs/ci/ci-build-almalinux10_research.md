# Research: sources/base-system/btrfs-progs/ci/ci-build-almalinux10

## Purpose
Build wrapper for validating a branch/tip of `btrfs-progs` inside the AlmaLinux 10 CI container image.

## Important Symbols / Config
- Source-root detection via `configure.ac` in `.` or `..`; exits on failure.
- `CIIMAGEDIR=ci/images/ci-almalinux-10-x86_64`.
- Branch argument handling:
  - `BRANCH=${1:-HEAD}`
  - Shifts first arg so remaining args pass to `configure` layer in container.
- Provenance stamping:
  - `HASH=$(git log -1 --format='%h %s' "$BRANCH")`
  - Writes `GITCOMMIT` and appends it into `devel.tar`.
- Archive/build flow:
  - `git archive --prefix=btrfs-progs-devel/ -o devel.tar "$BRANCH"`
  - `gzip --force --best devel.tar`
  - copy tarball to image dir, run `./docker-build`, then `./docker-run -- ./test-build devel --disable-documentation "$@"`.

## Dependencies
- Git repo history availability for selected branch.
- Container helper scripts in the target image directory.
- `tar`, `gzip`, and Docker runtime.

## Integration Role
Implements distro-specific compatibility check by reusing common tarball packaging logic and invoking standardized image-local build commands.

## Risks
- `HERE` variable is set but unused (minor maintenance smell).
- Tarball + `GITCOMMIT` staging mutates workspace artifacts (`devel.tar.gz`, `GITCOMMIT`) and may conflict with concurrent runs.
- Lacks `set -e`; failure behavior depends on shell default and command return propagation.

## Study Notes
- This script is a template pattern shared by multiple distros; key differences usually sit in `CIIMAGEDIR` and extra configure-disable flags.
