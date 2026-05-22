# Research: sources/base-system/btrfs-progs/tests/common.local

## Purpose
Local override policy for injecting extra command arguments into tests, primarily low-memory `btrfs check` behavior.

## Important symbols/config
- Defaults `TEST_ENABLE_OVERRIDE=false` unless pre-set.
- Sets default `TEST_ARGS_CHECK=--mode=lowmem` when not externally defined.
- `_skip_spec()` controls whether override arguments should be skipped for specific command contexts.
- Lowmem repair gating via `.lowmem_repairable` marker file in test directory.

## Dependencies
- Sourced by `common` during `init_env()`.
- Consumed by `_cmd_spec` and wrappers in `common`.

## Integration role
Acts as policy extension layer for local/lab-specific test argument customization without modifying shared framework code.

## Risks
- Misconfigured skip logic may silently disable needed overrides or apply unsafe combinations.
- Assumes final command arg points to test image path when checking directory beacons.

## Study notes
- Return-code semantics are inverted by design: `_skip_spec` returns `0` to skip insertion.
