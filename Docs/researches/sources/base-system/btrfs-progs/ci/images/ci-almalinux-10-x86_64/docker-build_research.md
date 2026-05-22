# Research: sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/docker-build

## Purpose
Build helper for the AlmaLinux 10 CI image; normalizes image naming and ensures required build-context artifact presence.

## Important symbols/config
- `prefix=kdave`: fixed Docker namespace prefix.
- `image=$(basename \`pwd\` | tr '[A-Z]' '[a-z]')`: derives image name from current directory, forced lowercase.
- `touch devel.tar.gz`: ensures required file exists even if empty.
- `docker build -t "$prefix/$image" .`: builds current-directory Docker context.

## Dependencies
- Runtime tools: `sh`, `basename`, `tr`, `touch`, Docker CLI/daemon.
- Relies on being run from directory containing `Dockerfile` and matching naming conventions.

## Integration role
Primary image-construction entrypoint for local CI workflow; prepares context for `Dockerfile` `COPY ./devel.tar.gz .` requirement and produces image consumed by `docker-run`.

## Risks
- Directory-name-driven tagging can silently produce unexpected tags when executed from wrong location.
- Empty `devel.tar.gz` is valid but shifts source provenance to runtime network download in `test-build`.
- Uses backticks command substitution (legacy style), acceptable but less robust/readable than `$(...)` nesting conventions.

## Study notes
- Script is intentionally minimal and enforces one key invariant: `devel.tar.gz` must exist for successful `docker build`.
- Naming convention couples filesystem layout directly to image tag identity.
