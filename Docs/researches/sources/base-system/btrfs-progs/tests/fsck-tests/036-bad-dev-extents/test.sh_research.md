# Research: sources/base-system/btrfs-progs/tests/fsck-tests/036-bad-dev-extents/test.sh

## Purpose
Defines fsck regression test `036-bad-dev-extents`, verifying that `btrfs check` rejects a crafted image containing invalid device extents that cross a device boundary.

## Important Symbols / Config
- `source "$TEST_TOP/common" || exit`: imports shared test harness helpers and exits if unavailable.
- `check_prereq btrfs`: enforces prerequisite tool availability.
- `check_image() { ... }`: per-image validator callback used by harness.
- `run_mustfail "btrfs check failed to detect invalid dev extents" "$TOP/btrfs" check "$1"`: core assertion; test passes only when `btrfs check` fails.
- `check_all_images`: harness iterator that runs `check_image` over image fixtures in this directory.

## Dependencies
- Shell: `bash`.
- Harness: functions from `$TEST_TOP/common` (`check_prereq`, `run_mustfail`, `check_all_images`).
- Binary under test: `$TOP/btrfs`.
- Fixture input: `over_dev_boundary.img.xz` (and any other discoverable images in folder).

## Integration Role
- Lives under `btrfs-progs/tests/fsck-tests`, contributing a targeted negative test for checker correctness.
- Encodes a historical bug scenario (DUP chunk allocator issue) where usual accounting structures may still look valid; this widens coverage for subtle boundary-validation logic.

## Risks
- Reliance on helper behavior means harness API changes could alter semantics (e.g., image discovery or fail/pass interpretation).
- Message text in `run_mustfail` is diagnostic-only but often used in triage; poor wording can slow failure analysis.
- If future `btrfs check` behavior changes (exit codes/output conventions), this test could require adaptation.

## Study Notes
- The script is intentionally minimal: all heavy lifting is delegated to shared harness utilities.
- Test intent is explicit in comments, making it a good anchor for understanding expected checker behavior around dev-extent boundary validation.
