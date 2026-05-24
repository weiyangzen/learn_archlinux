# Research: sources/base-system/e2fsprogs/tests/f_salvage_dir/image.gz

Source group: `group-001784-5a538d5460e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/e2fsprogs/tests/f_salvage_dir/expect.1](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_salvage_dir/expect.1)
- **Purpose**: Golden output for the first `e2fsck` pass on a deliberately corrupted ext filesystem image; validates that directory-corruption salvage is detected and performed.
- **Important symbols/configuration**:
  - `Pass 1..5` sequence confirms full fsck pipeline executed.
  - Corruption points are explicit: `inode 13` and `inode 12` with block/offset details.
  - Interactive repair prompts are represented as accepted (`Salvage? yes`), consistent with harness default `-y`.
  - `Setting filetype for entry 'c' in /test (12) to 1.` checks a specific repair side effect.
  - `***** FILE SYSTEM WAS MODIFIED *****` and `Exit status is 1` assert “errors found and fixed” behavior for run #1.
- **Dependencies**: Depends on stable `e2fsck` message format after test filtering (`filter.sed`) and on the exact corruption layout in `image.gz`.
- **Integration role**: Compared against first-run log by shared `run_e2fsck` default script (`defaults/f_script`), making this the primary regression oracle for salvage behavior.
- **Risks**: Highly string-sensitive; upstream wording/order changes in `e2fsck` can fail the test without semantic regression.
- **Study notes**: Good specimen for understanding how ext directory-entry corruption is surfaced and how fsck reports partial metadata repair (file type fix-up).

## FILE: [sources/base-system/e2fsprogs/tests/f_salvage_dir/expect.2](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_salvage_dir/expect.2)
- **Purpose**: Golden output for second `e2fsck` run, verifying post-repair cleanliness/idempotence.
- **Important symbols/configuration**:
  - Same 5 fsck passes, but no salvage/corruption messages.
  - No “filesystem modified” banner.
  - `Exit status is 0` confirms clean result after first repair.
- **Dependencies**: Assumes first run mutates the image exactly enough that rerun is clean; tied to default two-pass harness logic.
- **Integration role**: Secondary oracle ensuring repair completeness, not just detection.
- **Risks**: If first-pass behavior changes (extra benign fixes, reordered cleanups), this file can drift and fail even when core salvage still works.
- **Study notes**: Pairing `expect.1`/`expect.2` encodes an important fsck invariant: “fix once, then zero-exit clean.”

## FILE: [sources/base-system/e2fsprogs/tests/f_salvage_dir/image.gz](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_salvage_dir/image.gz)
- **Purpose**: Compressed filesystem fixture that reproduces corrupted-directory conditions under test.
- **Important symbols/configuration**:
  - Gzip payload (`image.gz`) expands to a 102,400-byte filesystem image.
  - Detected as **Linux ext2 rev 1.0 filesystem** (from local `file` inspection).
- **Dependencies**: Consumed by `run_e2fsck` via `gunzip` into temp image before running fsck.
- **Integration role**: Ground-truth input that drives deterministic corruption offsets/inodes referenced in `expect.1`.
- **Risks**: Binary fixture is opaque in review; accidental regeneration/tool-version differences can silently change test semantics.
- **Study notes**: For deep analysis, inspect with ext tools (`dumpe2fs`/`debugfs`) in an environment where they exist; current workspace lacked `dumpe2fs`.

## FILE: [sources/base-system/e2fsprogs/tests/f_salvage_dir/name](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_salvage_dir/name)
- **Purpose**: Human-readable test description shown by harness output.
- **Important symbols/configuration**: Text is `salvage corrupted directories`; consumed by `test_one.in` as `test_description`.
- **Dependencies**: None beyond shell harness reading this file.
- **Integration role**: Improves test-run diagnostics (`<test_name>: <description>: ok/failed`) and failure triage.
- **Risks**: Minimal functional risk; stale wording can mislead scope expectations.
- **Study notes**: Name aligns tightly with observed assertions in `expect.1`, so it is a good quick index label for this regression.

