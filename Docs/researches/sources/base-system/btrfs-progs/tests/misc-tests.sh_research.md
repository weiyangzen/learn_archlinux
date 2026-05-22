# Research: sources/base-system/btrfs-progs/tests/misc-tests.sh

## Purpose
Runner for heterogeneous functional cases under `misc-tests/*`.

## Important symbols/config
- Preconditions include several internal tools: `btrfs-corrupt-block`, `btrfs-image`, `btrfstune`, `btrfs-find-root`, `btrfs-select-super`, `btrfs`.
- Executes each case directory `test.sh`, with `TEST`/`TEST_FROM` support.
- Uses `check_test_results` post-run to catch warning signatures.

## Dependencies
- Shared `common` framework and internal binaries.

## Integration role
Catch-all category for cases not fitting fsck/convert/mkfs/cli/fuzz buckets.

## Risks
- Broad scope can mix unrelated failure modes, reducing triage locality.
- Stops on first failing case.

## Study notes
- Uses same output marker and failure semantics as other category runners.
