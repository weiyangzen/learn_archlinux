# Research: sources/base-system/btrfs-progs/tests/Makefile

## Purpose
Top-level test orchestration Makefile for `btrfs-progs/tests`, mapping `make` targets to category runner scripts.

## Important symbols/config
- `test` target runs: `test-check`, `test-check-lowmem`, `test-mkfs`, `test-misc`, `test-cli`, `test-fuzz`.
- `test-fsck` is aliased by `test-check` and `test-check-lowmem`.
- `test-check-lowmem` injects overrides: `TEST_ENABLE_OVERRIDE=true TEST_ARGS_CHECK=--mode=lowmem`.
- `BUILD_VERBOSE`/`V` controls quiet mode (`Q=@` vs empty).
- `MAKEOPTS` propagates quiet settings to sub-makes.

## Dependencies
- Shell runners: `fsck-tests.sh`, `mkfs-tests.sh`, `misc-tests.sh`, `cli-tests.sh`, `fuzz-tests.sh`, `convert-tests.sh`, `clean-tests.sh`.
- Bash runtime.

## Integration role
Entry point used from repository root (`make test*`). It standardizes how suite categories are launched and how low-memory fsck mode is toggled.

## Risks
- `test` omits `test-convert` unless explicitly requested.
- Lowmem mode behavior relies on helper logic in `common`/`common.local`; wrong overrides may silently skip expected repair scenarios.

## Study notes
- `export` is global, so environment variables from caller propagate into test scripts.
- `test-clean` intentionally delegates cleanup policy to shell layer.
