# Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-16.0-x86_64/run-tests

## Purpose
Executes a targeted sequence of `btrfs-progs` make-based test suites from a specified source/build directory.

## Important Symbols / Config
- Shebang `#!/bin/sh -x`: command tracing enabled for CI diagnostics.
- `where="$1"` and guarded `cd "$where"`: explicit location argument with fail-fast error.
- Repeated `make TEST_LOG=dump <target>` for:
  - `test-cli`
  - `test-mkfs`
  - `test-check`
  - `test-check-lowmem`
  - `test-misc`
  - `test-convert`
  - `test-fuzz`

## Dependencies
- POSIX shell.
- Built `btrfs-progs` tree with matching Makefile targets.
- `make` and test runtime dependencies provided by the CI image.

## Integration Role
Post-build test executor intended to run inside the prepared container after `test-build` has configured/built the source tree.

## Risks
- No explicit short-circuit between test targets; failure behavior relies on shell default and `make` exit propagation.
- Fixed target list may omit newer test targets introduced upstream.
- Assumes path argument correctness and prior build/setup completion.

## Study Notes
- `TEST_LOG=dump` suggests logs are expected in verbose dump mode for easier CI artifact triage.
