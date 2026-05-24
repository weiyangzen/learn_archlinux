# Research: sources/base-system/e2fsprogs/tests/f_dup4/expect.2

Source group: `group-001657-40452eb8f3e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_dup4/expect.1`
- **Purpose**: Golden output for the **first** `e2fsck` run on a deliberately corrupted image; verifies detection and repair flow for multiply-claimed blocks plus directory damage side effects.
- **Important symbols/configuration**:  
  - Duplicate data block clusters: block `30` (inodes `15–18`) and block `34` (inodes `19–22`).  
  - Interactive repair decisions are all `yes` (clone/salvage/fix).  
  - Fixed timestamps shown (`Tue Apr 10 21:00:00 2007`) imply deterministic test setup.
  - Final status: `FILE SYSTEM WAS MODIFIED`, `Exit status is 1`.
- **Dependencies**: Depends on exact `e2fsck` messaging and pass structure (`Pass 1B/1C/1D`, then 2–5), and on harness behavior that feeds answers.
- **Integration role**: First-phase regression oracle: proves corruption is found and repaired, including link count and `.`/`..` repairs.
- **Risks**: Highly brittle to output text/version/locale changes and inode/block allocation differences.
- **Study notes**: This file captures not just detection but expected repair ordering; useful for understanding how block cloning can cascade into directory/connectivity fixes.

## `sources/base-system/e2fsprogs/tests/f_dup4/expect.2`
- **Purpose**: Golden output for the **second** `e2fsck` run after repairs.
- **Important symbols/configuration**: Clean pass sequence only; final `Exit status is 0`.
- **Dependencies**: Assumes first run fixed all issues and no nondeterministic residue remains.
- **Integration role**: Idempotence check: running `fsck` again should be clean.
- **Risks**: Any partial repair regression will surface here as non-clean output or nonzero status.
- **Study notes**: Paired with `expect.1`, this validates both repair correctness and stability.

## `sources/base-system/e2fsprogs/tests/f_dup4/name`
- **Purpose**: Short test descriptor (`find all directory pathnames`).
- **Important symbols/configuration**: Plain metadata string only.
- **Dependencies**: Used by test harness/reporting (name display/filtering).
- **Integration role**: Human-readable label in suite output.
- **Risks**: Description appears broader/older than the actual scenario (duplicate-block repair + directory recovery), so minor documentation drift risk.
- **Study notes**: Treat as label, not authoritative behavioral spec.

## `sources/base-system/e2fsprogs/tests/f_dup4/script`
- **Purpose**: Builds a deterministic ext2/3/4 test image, injects duplicate-block corruption via `debugfs`, then runs `e2fsck` through the suite harness.
- **Important symbols/configuration**:
  - Guard: skips if `$DEBUGFS_EXE` is not executable.
  - Filesystem creation: `$MKE2FS -N 32 -F -o Linux -b 1024 $TMPFILE 100`.
  - Determinism knobs in `debugfs`: `set_current_time 20070410210000`, `lastcheck 0`, `hash_seed null`, `mkfs_time 0`.
  - Crafted structure: `/dir`, `/dir2`, `/dir3`, `/dir4`, files and hardlinks.
  - Corruption injection: `set_inode_field ... block[0] 30` and `34` across multiple inodes, including directories (`/dir/fee`, `/dir2/fie`, `/dir3/foe`).
  - Time pinning for fsck: `E2FSCK_TIME=1176238800`.
  - Executes `. $cmd_dir/run_e2fsck`.
- **Dependencies**: `mke2fs`, `debugfs`, `e2fsck` harness script, shell env vars (`$TMPFILE`, `$cmd_dir`, tool path vars).
- **Integration role**: Primary test generator/driver for the two expected outputs.
- **Risks**:
  - Tight coupling to inode numbering/block layout and `debugfs` command semantics.
  - Output-sensitive tests may fail on tool message changes.
- **Study notes**: Key insight is intentional low-level inode block rewrites to force multiply-claimed blocks, then validating full repair lifecycle across two fsck passes.

