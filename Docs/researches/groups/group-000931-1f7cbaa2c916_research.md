# Group Research Trace: group-000931-1f7cbaa2c916

## Scope Summary
This group covers one convert-test fixture pair under `btrfs-progs/tests/convert-tests/020-refuse-needs-recovery`: a compressed ext4 image and its test driver script. Together they validate that `btrfs-convert` refuses conversion when ext filesystem recovery is required.

## Key Integration Notes
- Test objective: protect against converting unclean ext filesystems.
- Mechanism: validate ext feature bit (`needs_recovery`) with `dumpe2fs`, then assert conversion failure with `run_mustfail`.
- Fixture strategy: compact XZ-compressed 4 MiB raw image checked by shared `check_all_images` harness flow.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests/020-refuse-needs-recovery/ext4.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests/020-refuse-needs-recovery/test.sh_research.md`
