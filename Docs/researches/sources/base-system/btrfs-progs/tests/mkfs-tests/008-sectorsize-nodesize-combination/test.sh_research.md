# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/008-sectorsize-nodesize-combination/test.sh

Source group: `group-001101-357e3f020a8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/008-sectorsize-nodesize-combination/test.sh`

### Purpose
Regression/validation test for `mkfs.btrfs` handling of `--sectorsize` (`-s`) and `--nodesize` (`-n`) combinations.  
It checks both expected failures and expected successes, then runs `btrfs check` only when filesystem creation succeeds.

### Important symbols and configuration
- `source "$TEST_TOP/common"`: pulls shared test harness helpers/env.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: skips/fails early if required binaries are unavailable.
- `prepare_test_dev`: provisions test block device (`$TEST_DEV`) from harness.
- `features="^mixed-bg"`: disables mixed block groups to avoid `sectorsize == nodesize` constraint interference.
- `do_test(sectorsize, nodesize)`:
  - runs `mkfs.btrfs -f -O "$features" -n "$nodesize" -s "$sectorsize" "$TEST_DEV"` via `run_mayfail`
  - captures exit code
  - if success (`ret == 0`), validates image with `run_check "$TOP/btrfs" check "$TEST_DEV"`
  - returns mkfs exit code to caller.

### Test matrix encoded
- Expected invalid:
  - unaligned sector+node: `8191, 8191`
  - aligned sector + unaligned node: `4k, 16385`
  - unaligned sector + aligned node: `8191, 16k`
  - sector larger than node: `8k, 4k`
  - oversized node: `16k, 128k`
- Expected valid:
  - aligned normal: `4k, 16k`
  - large page case: `64k, 64k`

### Dependencies
- Test harness functions/vars from `common`: `run_mayfail`, `run_check`, `_fail`, `prepare_test_dev`, `$TOP`, `$TEST_DEV`.
- Runtime tools: `mkfs.btrfs`, `btrfs check`.
- Shell: `bash`.

### Integration role
Part of `mkfs-tests` suite; focuses on argument validation and basic post-mkfs consistency check without mount-time validation. Complements runtime/mount tests by isolating mkfs parameter acceptance logic.

### Risks / limitations
- No mount test path (explicitly noted: sub/multi-pagesize unsupported yet), so runtime behavior for accepted combos is not covered.
- Depends on harness semantics (`_fail`, `run_mayfail`) for pass/fail interpretation.
- Device/environment-specific limits may affect “too large nodesize” expectations across platforms/build options.

### Study notes
- Good example of negative-first CLI validation tests in shell.
- `^mixed-bg` is a key control to avoid confounding validation rules.
- Pattern: “expect fail” via `do_test ... && _fail`; “expect pass” via `do_test ... || _fail`.

