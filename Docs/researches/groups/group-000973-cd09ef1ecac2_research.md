# Group Research Trace: group-000973-cd09ef1ecac2

## Scope Summary
This group covers one btrfs fsck regression-test directory: `035-inline-bad-ram-bytes`. The pair of files forms a standard pattern: one minimized corrupted image fixture plus one lightweight harness script that relies on shared btrfs test infrastructure.

## Group-Level Observations
- Test intent: guard against historical inline-extent `ram_bytes` off-by-one corruption regression.
- Execution model: centralized through `check_all_images` from shared test framework, not bespoke per-case commands.
- Artifact balance: behavior is primarily encoded in binary fixture; script mainly provides context and framework glue.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/035-inline-bad-ram-bytes/offset_by_one.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/035-inline-bad-ram-bytes/test.sh_research.md`

## Manifest Compliance
- Processed all manifest files in listed order.
- Generated exactly one per-file research document for each source file.
- Added required grouped trace document at `Docs/researches/groups/group-000973-cd09ef1ecac2_research.md`.
