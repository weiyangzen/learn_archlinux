# Research: sources/base-system/e2fsprogs/tests/f_rebuild_csum_rootdir/image.gz

Source group: `group-001778-eb7cc4d610e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_rebuild_csum_rootdir/expect.1`
- **Purpose**: Golden expected output for the *first* `e2fsck` run on a deliberately corrupted ext filesystem image where root directory metadata/checksums are broken.
- **Important symbols/config**:
  - Ext fsck pass flow is explicit: Pass 1..5.
  - Interactive repair decisions are all `yes` (salvage directory, fix `.`/`..`, reconnect inodes, create `/lost+found`, fix refcounts, clear unattached zero-length inode 65).
  - Exit contract: `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`.
- **Dependencies**:
  - Depends on `e2fsck` message text and inode accounting behavior.
  - Depends on the fixture image having this exact corruption/profile (inode numbers 2, 11..67, block/inode totals).
- **Integration role**:
  - Validates recovery path for “rebuild corrupted rootdir with `metadata_csum`” scenario.
  - Acts as regression guard for root dir salvage + connectivity/refcount repair behavior.
- **Risks**:
  - Very brittle to upstream output wording/format changes, locale differences, and fsck heuristic changes.
  - Hardcoded inode counts/percentages can break if fixture generation or allocator behavior changes.
- **Study notes**:
  - Root inode 2 starts structurally broken (`.`/`..` missing, `..` points to NULL).
  - A large set of unattached inodes is intentionally present to exercise `/lost+found` reconnect logic thoroughly.

## FILE: `sources/base-system/e2fsprogs/tests/f_rebuild_csum_rootdir/expect.2`
- **Purpose**: Golden expected output for the *second* `e2fsck` run after repairs from `expect.1`.
- **Important symbols/config**:
  - Clean pass 1..5 with no prompts/fixes.
  - Exit contract: no modification banner; `Exit status is 0`.
  - Same final file/block usage line as post-repair state.
- **Dependencies**:
  - Depends on first run having fully normalized filesystem state.
- **Integration role**:
  - Confirms idempotence: once repaired, rerun is clean.
  - Complements `expect.1` as a two-phase repair-then-verify test pattern.
- **Risks**:
  - Same output-format brittleness as `expect.1`.
- **Study notes**:
  - The pair (`expect.1`, `expect.2`) together verifies both mutation correctness and stable end state.

## FILE: `sources/base-system/e2fsprogs/tests/f_rebuild_csum_rootdir/image.gz`
- **Purpose**: Compressed filesystem fixture used as test input.
- **Important symbols/config**:
  - Binary gzip payload; content is not human-readable in this view.
  - Likely encodes crafted corruption matching `expect.1` (rootdir checksum/directory damage + many unattached inodes).
- **Dependencies**:
  - Consumed by test harness tooling that inflates/mounts/checks image with `e2fsck`.
- **Integration role**:
  - Source-of-truth artifact that drives deterministic fsck behavior checked by both expect files.
- **Risks**:
  - Opaque binary fixture is difficult to review; corruption intent can drift from test name without easy visibility.
  - If regenerated with different mkfs/e2fsprogs versions, expected outputs may need synchronized updates.
- **Study notes**:
  - For deeper analysis, inspect with `file`, `gzip -dc`, and ext tools (`dumpe2fs`, `debugfs`, `e2fsck -fn`) in a controlled environment.

## FILE: `sources/base-system/e2fsprogs/tests/f_rebuild_csum_rootdir/name`
- **Purpose**: Short human-readable test descriptor: “force rebuild corrupted rootdir w/ metadata_csum”.
- **Important symbols/config**:
  - Encodes scenario intent in one line; ties directly to expected fsck behavior in companion files.
- **Dependencies**:
  - Used by test listing/reporting harness conventions in e2fsprogs tests.
- **Integration role**:
  - Naming metadata for test discovery and readable failure reports.
- **Risks**:
  - Abbreviation (`w/`) and brevity can hide precise corruption mechanics unless read with expect/image files.
- **Study notes**:
  - This file is the semantic anchor; `expect.*` defines behavior, `image.gz` defines data.

Relevant files:  
[expect.1](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_rebuild_csum_rootdir/expect.1)  
[expect.2](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_rebuild_csum_rootdir/expect.2)  
[image.gz](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_rebuild_csum_rootdir/image.gz)  
[name](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_rebuild_csum_rootdir/name)

