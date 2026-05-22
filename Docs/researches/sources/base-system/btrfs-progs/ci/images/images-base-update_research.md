# Research: sources/base-system/btrfs-progs/ci/images/images-base-update

## Purpose
Updates base images for all local `ci-*` Dockerfiles by pulling each referenced `FROM` image.

## Important symbols/config
- Loop: `for dir in ci-*; do ...; done` iterates all CI image directories.
- Base image extraction: ``awk '/^FROM/ {print $2}' < Dockerfile``.
- Pull step: `docker pull <base-image>`.

## Dependencies
- Shell: POSIX `sh`.
- Tools: `awk`, Docker CLI.
- File/layout assumptions: each `ci-*` directory has a readable `Dockerfile` with `FROM` line(s).

## Integration role
Pre-step for `images-build-all`; refreshes upstream base layers before rebuilding all custom CI images.

## Risks
- Multi-stage Dockerfiles: pulls every `FROM` entry; may pull extra stages unintentionally.
- No strict error mode; failed `cd`/pull in one directory may affect continuation behavior.
- Uses backticks instead of modern command substitution.

## Study notes
Script documentation explicitly says it should run before `images-build-all`, indicating a two-phase maintenance flow: refresh base images, then rebuild local layers.
