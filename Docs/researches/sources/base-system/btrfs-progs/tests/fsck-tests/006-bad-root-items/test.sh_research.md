# Research: sources/base-system/btrfs-progs/tests/fsck-tests/006-bad-root-items/test.sh

## Purpose
Minimal fsck regression driver that validates `btrfs check` corruption detection/repair across two prepared images: default and skinny bad-root-item cases.

## Important symbols/config
- `source "$TEST_TOP/common" || exit`: imports shared test harness functions and environment.
- `check_prereq btrfs`: hard prerequisite that built `btrfs` tool exists under test tree.
- `_log ...`: records progress messages into harness results log.
- `tar --no-same-owner -xJf <archive>`: extracts fixture image safely without owner restoration.
- `check_image test.img`: central validation routine from `tests/common`.
- `rm test.img`: explicit cleanup after both cases.

## Dependencies
- Local artifacts: `default_case.tar.xz`, `skinny_case.tar.xz`.
- Shared harness: `sources/base-system/btrfs-progs/tests/common`.
- External commands/tools: `tar` with XZ support, shell utilities, and the built `btrfs` binary.

## Integration role
- Lives in `tests/fsck-tests` suite and follows standard per-test script pattern.
- Delegates deep behavior checks to `check_image`, which enforces three-phase flow:
1. `btrfs check` must fail on corruption.
2. `btrfs check --repair --force` must succeed.
3. final `btrfs check` must pass without warning signatures.
- Ensures both fixture variants run in one script, increasing scenario parity within one test ID.

## Risks
- Relies on fixed extracted filename `test.img`; archive layout changes would break execution.
- Leaves a narrow cleanup path (`rm test.img` only at end); interrupted runs may leave large sparse files behind.
- Test outcome sensitivity to `btrfs check` message/behavior changes can cause regressions not tied to actual corruption handling.

## Study notes
- Script is intentionally small because correctness policy is centralized in harness helpers.
- Sequence and logging are straightforward, making this a good entry point when tracing fsck fixture-based regression tests.
