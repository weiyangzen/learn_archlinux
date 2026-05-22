# Research: `sources/arch-packaging/aurweb/docker/scripts/install-deps.sh`

## Purpose
Bootstraps system-level dependencies for aurweb development/CI Docker images on Arch Linux, then hands off to the container command via `exec "$@"`.

## Important symbols and config
- `set -eou pipefail`: fail fast on command errors, unset vars, and pipe failures.
- Keyring initialization sequence:
  - `pacman-key --init`
  - `pacman-key --updatedb`
  - `pacman-key --populate`
  - `pacman -Sy archlinux-keyring`
- Main package install (`pacman -Syu ...`) includes VCS, DB, web stack, test and CA tooling, Python build/test tooling, and git/http tooling (`uwsgi`, `cgit-aurweb`, `mariadb`, `cronie`, `step-ca`, etc.).
- `pip install --break-system-packages --upgrade poetry`: explicitly bypasses Arch packaging split issues between `python-poetry` and `python-poetry-core`.

## Dependencies
- External commands: `pacman-key`, `pacman`, `pip`.
- Arch package repositories and keyring trust chain.
- Network/package mirror access during image build or runtime bootstrap.

## Integration role
- Foundational base-layer installer used by Docker/CI workflows before application setup and test/service scripts.
- Ensures later scripts (`run-fastapi.sh`, `run-tests.sh`, cron/cgit/smartgit runners) have required binaries and libraries installed.

## Risks
- `pacman -Syu` introduces moving-target upgrades; builds can become non-reproducible over time.
- `--break-system-packages` can conflict with distro-managed Python environment if reused outside isolated containers.
- If keyring or mirror state is stale/unavailable, entire environment bootstrap fails early.

## Study notes
- Script intentionally centralizes dependency policy for both CI and Docker to reduce drift.
- The poetry installation comment captures a concrete packaging mismatch hazard on Arch; this is a maintenance hotspot.
