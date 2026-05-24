# Research: sources/base-system/e2fsprogs/tests/f_extent_bad_node/image.gz

Source group: `group-001687-46684cb446a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/e2fsprogs/tests/f_extent_bad_node/expect.1](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_extent_bad_node/expect.1)
- **Purpose**: Golden output for the first `e2fsck` run on a deliberately damaged extent-tree image; expects repairs to be applied.
- **Important symbols/configuration**: `Inode 12`, invalid extent node at `blk 22, lblk 0`, extent tree `level 1` optimization, `i_blocks` fix `16 -> 8`, block bitmap diffs `-(21--23) -25`, free block recount fixes, `Pass 1E` extent optimization, final `Exit status is 1`.
- **Dependencies**: Depends on stable `e2fsck` diagnostic text and pass ordering; tied to the paired test image and harness expectation matching.
- **Integration role**: Validates that fsck detects and repairs bad interior extent metadata and related accounting inconsistencies in one corrective pass.
- **Risks**: Highly brittle to message wording/format changes across e2fsprogs versions; numeric expectations tightly couple to exact image contents.
- **Study notes**: This file encodes the “dirty then fixed” phase: non-zero exit is expected because filesystem was modified.

### FILE: [sources/base-system/e2fsprogs/tests/f_extent_bad_node/expect.2](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_extent_bad_node/expect.2)
- **Purpose**: Golden output for the second `e2fsck` run after repairs; expects a clean check.
- **Important symbols/configuration**: Standard pass sequence only (`Pass 1`..`Pass 5`), no fix prompts, same usage summary (`12/16 files`, `23/100 blocks`), `Exit status is 0`.
- **Dependencies**: Depends on successful prior repair run and deterministic follow-up scan output.
- **Integration role**: Confirms idempotency/correctness of prior repairs: no residual corruption or accounting drift.
- **Risks**: Can fail if first-pass repair behavior changes, even when underlying correctness is acceptable.
- **Study notes**: Paired with `expect.1` to assert two-phase behavior: repair first, clean second.

### FILE: [sources/base-system/e2fsprogs/tests/f_extent_bad_node/image.gz](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_extent_bad_node/image.gz)
- **Purpose**: Compressed filesystem image fixture used as test input.
- **Important symbols/configuration**: Binary gzip payload; internal on-disk structures are not readable from provided snippet, but test context indicates an extent-tree interior-node corruption case.
- **Dependencies**: Consumed by test harness + `e2fsck`; output in `expect.*` is derived from running checks against this image.
- **Integration role**: Ground-truth artifact that reproduces the corruption scenario reliably for regression testing.
- **Risks**: Opaque binary makes review difficult; accidental regeneration or gzip/header differences can silently alter expected outcomes.
- **Study notes**: To inspect internals, decompress and run ext filesystem tools (`dumpe2fs`, `debugfs`, `e2fsck -fn`) in a controlled environment.

### FILE: [sources/base-system/e2fsprogs/tests/f_extent_bad_node/name](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_extent_bad_node/name)
- **Purpose**: Human-readable test descriptor.
- **Important symbols/configuration**: `bad interior node in extent tree (metadata_csum)` indicates scenario and feature context (`metadata_csum` enabled).
- **Dependencies**: Used by test listing/reporting layer to label this case.
- **Integration role**: Documents intent so failures can be quickly mapped to extent-tree interior-node handling under metadata checksums.
- **Risks**: Minimal functional risk; mismatch between label and fixture behavior could mislead triage.
- **Study notes**: The `(metadata_csum)` tag is key for scoping: this is not a generic extent corruption test, but one in checksum-aware metadata mode.

