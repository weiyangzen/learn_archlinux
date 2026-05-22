# Research: sources/base-system/btrfs-progs/tests/misc-tests/001-btrfstune-features/test.sh

## Purpose
This shell test validates that `btrfstune` can enable selected on-disk Btrfs filesystem features on an existing test device, and that the resulting filesystem remains checkable by `btrfs check`.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and environment.
- `check_prereq mkfs.btrfs|btrfstune|btrfs`: hard prerequisite gate for required binaries.
- `setup_root_helper`, `prepare_test_dev`: prepares elevated execution and disposable block device/image.
- `test_feature(mkfsfeatures, tuneopt, sbflag)`: core helper that performs the feature transition test.
- `run_check_mkfs_test_dev ${mkfsfeatures:+-O ^"$mkfsfeatures"}`: creates base filesystem with the target feature explicitly disabled when requested.
- `run_check_stdout "$TOP/btrfs" inspect-internal dump-super "$TEST_DEV" | grep -q "$sbflag"`: probes superblock feature flags before/after tuning.
- `run_check "$TOP/btrfstune" "$tuneopt" "$TEST_DEV"`: applies tuning option.
- `run_check $SUDO_HELPER "$TOP/btrfs" check "$TEST_DEV"`: integrity regression check.

## Dependencies
- Internal: btrfs-progs test framework (`$TEST_TOP/common`), helper functions (`run_check*`, `_fail`, device prep helpers), and `$TOP` built binaries.
- External/system: `bash`, `mkfs.btrfs`, `btrfstune`, `btrfs`, `grep`, privilege helper configured by the harness.

## Integration Role
- Located in misc tests, this script is a focused behavioral test for feature-flag mutation paths in `btrfstune`.
- It complements creation-time feature tests by verifying post-creation enabling and validating superblock-visible outcomes.
- Final calls cover four toggles:
  - `-r` => `EXTENDED_IREF` (with `extref` initially disabled)
  - `-x` => `SKINNY_METADATA` (with `skinny-metadata` initially disabled)
  - `-n` => `NO_HOLES` (with `no-holes` initially disabled)
  - `-S 1` => `SEEDING` (default mkfs path)

## Risks / Edge Cases
- String matching risk: relies on `grep` against `dump-super` text output; formatting changes could cause false failures.
- Quoting/word-splitting sensitivity: feature/options are passed as shell strings; unusual whitespace in args could break semantics.
- Privilege/runtime dependency: failures may reflect environment setup (`SUDO_HELPER`, loop device availability) rather than logic regressions.
- Coverage boundary: confirms flag presence and checkability, but does not validate full runtime behavior of each enabled feature.

## Study Notes
- The precondition assertion (flag must be absent) is as important as postcondition assertion (flag must be present), preventing false positives from default-enabled features.
- `mkfsfeatures` handling (`-O ^feature`) demonstrates how tests force a known baseline for upgrade/enable scenarios.
- This is a good template for adding future `btrfstune` feature tests: baseline disable, tune enable, superblock verify, filesystem check.
