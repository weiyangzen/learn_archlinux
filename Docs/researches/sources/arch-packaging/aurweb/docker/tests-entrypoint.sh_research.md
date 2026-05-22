# Research: sources/arch-packaging/aurweb/docker/tests-entrypoint.sh

## Purpose
Thin orchestration entrypoint that applies MySQL test config and then launches the requested test command.

## Important Symbols / Config
- Resolves script dir: `dir="$(dirname $0)"`.
- Runs prerequisite: `bash $dir/test-mysql-entrypoint.sh`.
- Final handoff: `exec "$@"`.

## Dependencies
- Requires sibling script `test-mysql-entrypoint.sh` and `bash` availability.
- Upstream command arguments must provide the actual test runner.

## Integration Role
Composes test environment setup with service runtime command in one deterministic startup path.

## Risks
- If invoked without command args, container exits with exec error.
- Relative script resolution assumes standard filesystem layout inside image.

## Study Notes
- Delegation pattern keeps test DB setup reusable and isolated in a dedicated script.
