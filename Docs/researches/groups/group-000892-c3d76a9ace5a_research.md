# Group Research Trace: group-000892-c3d76a9ace5a

## Scope
Manifest contains one source file under Btrfs CLI tests:
- `sources/base-system/btrfs-progs/tests/cli-tests/005-qgroup-show/test.sh`

## Group summary
This group covers a focused Btrfs qgroup CLI regression test script. The script validates `qgroup show` command behavior before and after quota enablement, across unprivileged and privileged execution paths, and for both default and JSON output formats. The test emphasizes expected success/failure boundaries via harness macros rather than detailed output-content assertions.

## Per-file research docs written
- `Docs/researches/sources/base-system/btrfs-progs/tests/cli-tests/005-qgroup-show/test.sh_research.md`
