# Research: sources/base-system/btrfs-progs/tests/fuzz-tests.sh

## Purpose
Runner for fuzz/crafted-image scenario scripts in `fuzz-tests/*`.

## Important symbols/config
- Environment initialization mirrors other category runners.
- Requires `btrfs` prerequisite.
- Executes per-directory `test.sh`, with `TEST`/`TEST_FROM` selection support.
- Failure path optionally dumps full results log when `TEST_LOG` contains `dump`.

## Dependencies
- `common` helper script and executable `btrfs` binary.

## Integration role
Executes crash-resistance and malformed-input behavior checks on curated fuzz artifacts.

## Risks
- Uses `_not_run` for missing scripts, potentially masking missing test case setup in automated environments.
- Crafted images can trigger kernel/progs edge conditions requiring manual cleanup.

## Study notes
- Logging includes case boundary markers (`=== START TEST ...`) consumed by other tooling.
