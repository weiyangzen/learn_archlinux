# Research: sources/arch-packaging/pacman/test/util/meson.build

## Purpose
Defines a Meson test target named `vercmptest` that executes the shell-based TAP test suite for version comparison behavior.

## Important Symbols / Config
- `test('vercmptest', ...)`: Registers the test with Meson.
- `BASH`: Shell executable used to run the script.
- `env : TEST_ENV`: Injects project test environment variables.
- `protocol : 'tap'`: Declares TAP output parsing by Meson.
- `args : [join_paths(meson.current_source_dir(), 'vercmptest.sh')]`: Resolves and passes the test script path.

## Dependencies
- Meson build system test DSL.
- Variables expected from higher-level Meson config: `BASH`, `TEST_ENV`.
- Script file: `sources/arch-packaging/pacman/test/util/vercmptest.sh`.

## Integration Role
Acts as the build-system entrypoint that wires the `vercmptest.sh` suite into the project’s automated test execution pipeline.

## Risks
- Assumes `BASH` and `TEST_ENV` are defined upstream; misconfiguration can fail test invocation.
- TAP protocol mismatch would break result parsing if script output format changes.

## Study Notes
- Minimal wrapper file; logic is intentionally delegated to `vercmptest.sh`.
- Uses source-dir-relative pathing to avoid ambiguity when run from build directories.
