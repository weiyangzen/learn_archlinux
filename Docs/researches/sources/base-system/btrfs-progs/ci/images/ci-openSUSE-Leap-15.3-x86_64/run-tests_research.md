# Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/run-tests

## Purpose
Executes a curated sequence of `btrfs-progs` test targets from a specified source/build directory.

## Important Symbols / Config
- Shebang: `#!/bin/sh -x` enables command trace logging.
- `where="$1"`; then `cd "$where" || { echo "ERROR: $1 not found"; exit 1; }` for early path validation.
- Invokes `make` targets with `TEST_LOG=dump`:
  - `test-cli`
  - `test-mkfs`
  - `test-check`
  - `test-check-lowmem`
  - `test-misc`
  - `test-convert`
  - `test-fuzz`

## Dependencies
- Built `btrfs-progs` tree with these make targets.
- `make` and runtime test dependencies preinstalled in container.

## Integration Role
Used after `test-build` to validate core CLI/mkfs/check/convert/fuzz workflows. It standardizes test target ordering and logging mode for CI diagnostics.

## Risks
- Script assumes argument is provided; empty `$1` leads to immediate path error.
- Sequential `make` calls stop on first failure due shell default behavior, reducing full-failure visibility in one pass.
- Coverage excludes any targets not listed here.

## Study Notes
- `TEST_LOG=dump` suggests preference for verbose failure artifacts rather than minimal CI logs.
