# Research: sources/base-system/btrfs-progs/tests/fsck-tests/053-bad-metadata-level/test.sh

## Purpose
Regression test ensuring `btrfs check` detects an invalid metadata backref level corruption and does not silently succeed.

## Important Symbols / Config
- `source "$TEST_TOP/common" || exit`:
Loads shared harness utilities, environment, logging, and image-processing functions.
- `check_prereq btrfs`:
Requires built `btrfs` binary in harness path before running.
- `check_image() { run_mustfail ... "$TOP/btrfs" check "$1"; }`:
Overrides default harness `check_image` with a strict expectation: plain `btrfs check` must fail.
- `check_all_images`:
Enumerates `.img/.img.xz/.raw/.raw.xz` in current test directory, extracts/restores each image, and calls local `check_image`.

## Dependencies
- Direct: `tests/common` shell library.
- Indirect through common: `xz`, `btrfs-image`, `btrfs` binary, harness env vars (`TEST_TOP`, `TOP`, `RESULTS`, `TEST_LOG`).
- Data dependency: `default.img.xz` in same directory.

## Integration Role
Part of `btrfs-progs/tests/fsck-tests` suite as case `053`. It relies on harness polymorphism: defining local `check_image` changes validation semantics while reusing shared iteration/extraction logic.

## Risks
- Assertion strength is coarse: only checks non-zero exit status, not error text/category; unrelated failures could satisfy `run_mustfail`.
- Coverage limitation: single fixture means behavior across multiple corruption layouts is untested here.
- Environment coupling: failure if harness paths or required binaries are unavailable/misconfigured.

## Study Notes
- Compared with common’s default `check_image`, this test skips repair/recheck workflow and focuses only on corruption detection.
- Comments indicate historical bug context: original mode missed detection, lowmem mode crashed; this script guards against regression to silent success.
