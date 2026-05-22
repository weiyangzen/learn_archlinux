# Research: sources/base-system/btrfs-progs/tests/misc-tests/049-btrfstune-transid-mismatch/test.sh

## Purpose
Defines misc test `049-btrfstune-transid-mismatch`, asserting that `btrfstune` rejects an image with transaction-ID mismatch errors.

## Important Symbols / Config
- `source "$TEST_TOP/common" || exit`
  - Imports shared test harness helpers and exits if unavailable.
- `check_prereq btrfs-image`, `check_prereq btrfs`, `check_prereq btrfstune`
  - Enforces required binaries before test execution.
- `check_image()`
  - Local callback invoked per image by harness.
  - Runs `run_mustfail "btrfstune should fail when the image has transid error" "$TOP/btrfstune" -u "$1"`.
- `check_all_images`
  - Harness function that discovers and passes case images (here, `default_case.img`) into `check_image`.

## Dependencies
- Shared shell harness in `tests/common` (provides `check_prereq`, `run_mustfail`, `check_all_images`, and path vars like `TOP`, `TEST_TOP`).
- External tools: `btrfs-image`, `btrfs`, `btrfstune`.
- Local binary fixture(s) in same directory.

## Integration Role
This script is a thin adapter from generic btrfs test framework hooks to one targeted regression/behavior check: ensuring an unsafe filesystem state is detected and rejected by `btrfstune -u`.

## Risks
- Test intent depends on harness semantics (`check_all_images`, `run_mustfail`) not visible in this file.
- Failure message is descriptive but does not validate exact stderr text or exit code granularity.
- If fixture corruption pattern changes, this script still passes only if command fails, potentially masking reason-specific regressions.

## Study Notes
The comment "Although we're not checking the image, here we just reuse the infrastructure" indicates this case prioritizes command failure outcome over image integrity validation; investigate harness-level image checks if extending coverage.
