# Research: sources/base-system/btrfs-progs/tests/fsck-tests/045-overlap-csum-item/test.sh

## Purpose
Defines fsck regression test behavior for detecting overlapped csum items in a crafted btrfs image. The script asserts that `btrfs check` must fail on the fixture.

## Important Symbols / Config
- `source "$TEST_TOP/common" || exit`: imports shared test harness utilities and exits early if unavailable.
- `check_prereq btrfs`: gates execution on `btrfs` tool availability.
- `check_image() { ... }`: per-image test function invoked by harness.
- `run_mustfail "overlapping csum item not detected" "$TOP/btrfs" check "$1"`: core assertion that `btrfs check` fails; custom message clarifies regression intent.
- `check_all_images`: shared harness iterator that supplies fixture paths to `check_image`.

## Dependencies
- Harness library: `$TEST_TOP/common`.
- Harness functions: `check_prereq`, `run_mustfail`, `check_all_images`.
- Binary under test: `$TOP/btrfs` executable.
- Local fixture(s): image files colocated with the script (including `overlap_csum_item.img.xz`).

## Integration Role
- Thin adapter layer between generic fsck test framework and this specific corruption scenario.
- Relies on convention-over-configuration: common harness discovers images and invokes `check_image`.

## Risks
- Assertion only checks failure/non-zero status; it does not validate specific diagnostic text, so false positives are possible if failure reason changes.
- Implicit harness behavior (`check_all_images`) means fixture naming/layout changes can break test selection silently.
- Prerequisite checks are binary-presence based, not version-scoped; behavior differences across btrfs-progs versions may alter outcomes.

## Study Notes
- Useful as a minimal template for additional negative fsck tests: define `check_image`, call `check_all_images`.
- To strengthen regression confidence, future enhancement could assert key error substring from `btrfs check` output.
