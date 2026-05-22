# Group Research: group-000901-fea27324c935

## Scope
This group covers one btrfs-progs CLI test script focused on warning behavior when filesystems contain multiple block-group profiles.

## Summary
- The analyzed script constructs multi-profile filesystems in two modes (separate data/metadata and mixed) and asserts that several `btrfs` subcommands print `Multiple block group profiles detected`.
- It depends heavily on the btrfs test harness (`$TEST_TOP/common`) plus loop-device and sudo-helper orchestration.
- Main regression value: cross-command consistency of warning/reporting output during partially converted profile states.

## Per-File Research Docs
- `Docs/researches/sources/base-system/btrfs-progs/tests/cli-tests/014-multiple-profiles-warning/test.sh_research.md`
