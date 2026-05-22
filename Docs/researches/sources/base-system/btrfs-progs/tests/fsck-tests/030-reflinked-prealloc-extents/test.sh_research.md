# Research: sources/base-system/btrfs-progs/tests/fsck-tests/030-reflinked-prealloc-extents/test.sh

## Purpose
- Defines an fsck regression test ensuring `btrfs check` does not falsely flag checksum inconsistencies for a valid reflink/prealloc shared-extent scenario.
- Documents the real-world crash/power-fail sequence that can create this state.

## Important Symbols / Config
- `source "$TEST_TOP/common" || exit`: imports the shared Btrfs test framework and exits on failure.
- `check_prereq btrfs`: gates execution on required Btrfs tool availability.
- `check_image() { run_check "$TOP/btrfs" check "$1"; }`: per-image checker wrapper calling the target binary under test with `check` subcommand.
- `check_all_images`: framework hook that discovers and validates image fixtures in this test directory.

## Dependencies
- Environment variables and helpers from the common framework: `TEST_TOP`, `TOP`, `run_check`, `check_all_images`, `check_prereq`.
- External tooling: `btrfs` userspace binary compatible with `check` command.
- Relies on colocated image fixture `reflinked-prealloc-extents.img.xz`.

## Integration Role
- Sits in `btrfs-progs/tests/fsck-tests`, so it participates in automated fsck regression suites.
- Bridges static fixture(s) and checker invocation policy via shared test harness conventions.

## Risks
- If helper semantics in `$TEST_TOP/common` change, this script may silently alter behavior.
- Test validates absence of false positives for one crafted case; it does not prove broader correctness across other reflink/prealloc variants.
- Limited in-script assertions (delegated to harness output interpretation) can obscure failure cause without harness logs.

## Study Notes
- Header comments provide a precise scenario model: one inode sees shared extent as prealloc while another has written regular extent; csum items are expected and should not be treated as odd.
- The listed reproduction recipe (`mkfs`, `falloc`, `pwrite`, `reflink`, `fsync`, power-fail, remount) is useful for fixture regeneration and manual debugging.
- Script is intentionally minimal; most behavior is centralized in shared test infrastructure for consistency across fsck tests.
