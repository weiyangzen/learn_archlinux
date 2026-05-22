# Research: sources/base-system/btrfs-progs/tests/misc-tests/026-image-non-printable-chars/test.sh

## Purpose
This test validates that `btrfs-image` name sanitization does not emit unprintable characters (specifically ASCII `0x7f`) when creating/restoring an image and then inspecting metadata. It targets a regression-sensitive path where a filename hash collision/sanitization could otherwise preserve problematic bytes.

## Important symbols and configuration
- `source "$TEST_TOP/common"`: imports the btrfs test harness helpers and environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: hard prerequisites for tools used in setup and verification.
- `setup_root_helper`, `prepare_test_dev`: provision privileged execution and a disposable test block device.
- `run_check_*` wrappers: standardized harness execution with error handling.
- `touch "$TEST_MNT/|5gp!"`: creates a known filename pattern noted to trigger sanitized output containing byte `0x7f` in prior behavior.
- `_mktemp_local img|img.restored|img.dump`: allocates temporary local artifacts.
- `"$TOP/btrfs-image" -ss "$TEST_DEV" img`: save image from test device.
- `"$TOP/btrfs-image" -r img img.restored`: restore filesystem image.
- `"$TOP/btrfs" inspect-internal dump-tree img.restored > img.dump`: dumps tree metadata for byte-level check.
- `ch7f=$(echo -en '\x7f')` + `grep -q "$ch7f" img.dump`: asserts forbidden byte absence.
- `_fail "found char 0x7f in the sanitized names"`: explicit failing condition.

## Dependencies
- Internal harness: `tests/common` (via `$TEST_TOP/common`) and helper functions/macros.
- External binaries: `mkfs.btrfs`, `btrfs`, `btrfs-image`, mount/umount tooling, `grep`, `touch`, `chmod`, `rm`, and shell builtins.
- Privilege pathway: `$SUDO_HELPER` for filesystem operations and image inspection.

## Integration role
- Located under `tests/misc-tests`, this script acts as a focused metadata-sanitization regression test.
- Integrates setup/mount/image/restore/inspect stages end-to-end, ensuring serialization/deserialization paths do not reintroduce non-printable bytes into sanitized names.
- Works as a guardrail for tooling interoperability between `btrfs-image` and `btrfs inspect-internal`.

## Risks and edge cases
- Byte-detection depends on shell/locale behavior for `echo -en '\x7f'`; nonstandard shell behavior could reduce test portability.
- Test assumes `|5gp!` reproduces the problematic sanitization path; algorithm changes might make the trigger less deterministic.
- `dump-tree` output format changes could alter where/how names appear, potentially causing false negatives/positives.
- Requires elevated operations and mount support; environment restrictions can fail test before the target assertion.

## Study notes
- The core assertion is negative-content scanning of a restored metadata dump, not filesystem path listing.
- Cleanup is explicit for temp artifacts (`img`, `img.restored`, `img.dump`), reducing residue between test runs.
- The test is small but high-value for detecting subtle encoding/sanitization regressions in backup/restore workflows.
