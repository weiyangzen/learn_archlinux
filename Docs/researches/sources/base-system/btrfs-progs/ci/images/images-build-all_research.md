# Research: sources/base-system/btrfs-progs/ci/images/images-build-all

## Purpose
Rebuilds all CI Docker images under `ci-*` directories.

## Important symbols/config
- Loop over `ci-*` directories.
- `rm devel.tar.gz`: removes cached/stale branch snapshot before each build.
- `./docker-build`: delegates actual image build to per-directory build wrapper.

## Dependencies
- Shell: POSIX `sh`.
- Tools: `rm`.
- Requires each `ci-*` directory to contain executable `docker-build` script.

## Integration role
Batch orchestrator that enforces a clean image build state. It is designed to run after `images-base-update`.

## Risks
- `rm devel.tar.gz` without `-f` may error if file is absent; flow depends on shell error handling/defaults.
- Assumes `docker-build` exists and is executable in every `ci-*` directory.
- No guardrails for partial build failures across directories.

## Study notes
The stale-snapshot cleanup suggests developers can locally inject branch tarballs, but CI image rebuilds should not embed outdated artifacts by default.
