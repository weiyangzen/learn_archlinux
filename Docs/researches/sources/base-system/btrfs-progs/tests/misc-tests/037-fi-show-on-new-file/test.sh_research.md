# Research: sources/base-system/btrfs-progs/tests/misc-tests/037-fi-show-on-new-file/test.sh

## Purpose
This shell test validates that `btrfs filesystem show` works on a newly created local filesystem image file. It is a focused regression/smoke check for discovery and metadata display on a fresh Btrfs filesystem.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and shared environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: hard-gates execution on required binaries.
- `setup_root_helper`: configures privilege escalation (`$SUDO_HELPER`) used by privileged operations.
- `_mktemp_local img 3g`: creates a temporary local sparse file named `img` of size 3 GiB.
- `run_check ... "$TOP/mkfs.btrfs" -f img`: force-formats the image as Btrfs.
- `run_check ... "$TOP/btrfs" filesystem show img`: runs the command under test against the file-backed filesystem.
- `rm -f img`: cleanup of temporary artifact.

## Dependencies
- External tools: `mkfs.btrfs`, `btrfs`, shell utilities (`rm`).
- Test framework: `$TEST_TOP/common` functions (`check_prereq`, `setup_root_helper`, `_mktemp_local`, `run_check`).
- Environment variables from harness: `$TEST_TOP`, `$TOP`, `$SUDO_HELPER`.

## Integration Role
- Lives in `misc-tests` as a narrow behavior check.
- Confirms CLI behavior on file-backed fresh filesystems, complementing broader integration tests that target mounted devices or more complex states.
- Uses harness-standard lifecycle (prereq checks, root helper, run assertions, cleanup), so it fits into automated batch test runs.

## Risks and Edge Cases
- Relies on host permissions and helper setup; failure to configure `$SUDO_HELPER` correctly can produce false negatives.
- Uses a fixed 3 GiB temporary image; low disk quota or filesystem constraints may cause environmental failures.
- Cleanup is final-line only; abrupt interruption before `rm -f img` may leave residue.
- Test validates command success but not detailed output content, so format regressions may go undetected.

## Study Notes
- This test prioritizes command exit success over output matching.
- It specifically checks operation directly on an image file path (not mountpoint semantics).
- Good candidate for expansion if stricter output assertions are needed (e.g., UUID/device listing expectations).
