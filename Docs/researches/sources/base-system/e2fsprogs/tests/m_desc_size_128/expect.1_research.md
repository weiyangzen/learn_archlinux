# Research: sources/base-system/e2fsprogs/tests/m_desc_size_128/expect.1

Source group: `group-001870-a2ee56bba254`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/m_desc_size_128/expect.1`

- **Purpose**
  - Golden/expected transcript for the `m_desc_size_128` test: filesystem creation, `e2fsck` pass output, `dumpe2fs` summary, and full per-group layout.
  - Verifies that `mke2fs -E desc_size=128` actually produces an ext filesystem with **128-byte group descriptors** and stable metadata placement.

- **Important symbols/configuration captured**
  - Core geometry: `131072` blocks, `1024` block size, `8192` inodes, `128` groups (`-g 1024`).
  - Feature set includes `64bit` + `extent` (printed as `extents` in script options, shown as `extent` in filesystem features output).
  - Critical assertion: `Group descriptor size: 128`.
  - Includes sparse backup superblock groups and reserved GDT block regions, confirming descriptor table / resize-related layout behavior.
  - Checks clean fsck status (`Exit status is 0`) and expected free block/inode accounting.

- **Dependencies**
  - Output depends on behavior/format of `mke2fs`, `e2fsck`, and `dumpe2fs`.
  - Depends on test harness normalization (notably width handling via env var in the companion script).

- **Integration role**
  - Acts as a regression oracle for ext metadata layout when forcing 128-byte descriptors under a 64-bit/extents filesystem.
  - Protects against silent changes in mkfs defaults, descriptor sizing behavior, and group-structure calculations.

- **Risks**
  - Very brittle to textual output drift (tool version, formatting, locale, column wrapping).
  - Large static expected file is hard to review and update safely; small legit upstream formatting changes can cause noisy failures.
  - Combines semantic checks with formatting checks, which can mask true vs cosmetic regressions.

- **Study notes**
  - Pattern to notice: groups with backup superblocks have larger fixed metadata overhead (fewer free blocks, e.g. ~733 vs ~1006).
  - Good reference sample for understanding ext group internals (superblock backups, descriptor blocks, GDT reservations, bitmaps, inode tables).
  - Useful baseline when comparing descriptor-size behavior against other test variants (e.g., non-128 descriptor runs).

---

### `sources/base-system/e2fsprogs/tests/m_desc_size_128/script`

- **Purpose**
  - Defines and runs the test scenario that enables **128-byte group descriptors** during filesystem creation.

- **Important symbols/configuration**
  - `DESCRIPTION="enable 128-byte group descriptor on mkfs"`: test label.
  - `FS_SIZE=131072`: filesystem image size in blocks.
  - `DUMPE2FS_IGNORE_80COL=1` + export/unset: stabilize `dumpe2fs` output against 80-column wrapping differences.
  - `MKE2FS_OPTS="-b 1024 -O 64bit,extents -g 1024 -N 8192 -E desc_size=128"`:
    - `-b 1024`: 1 KiB blocks.
    - `-O 64bit,extents`: enable features under test context.
    - `-g 1024`: blocks per group.
    - `-N 8192`: inode count.
    - `-E desc_size=128`: the key extended option being validated.
  - `. $cmd_dir/run_mke2fs`: executes shared harness logic.

- **Dependencies**
  - Requires test harness variable `$cmd_dir` and helper `run_mke2fs`.
  - Relies on installed e2fsprogs tools and their option semantics.

- **Integration role**
  - Parameter-only test driver feeding the generic mkfs test harness; paired with `expect.1` for result validation.
  - Encodes reproducible mkfs knobs so regression diffs can be attributed to tool behavior, not random defaults.

- **Risks**
  - Assumes `64bit` + `desc_size=128` combination remains valid across tool versions.
  - Any harness/env change (especially output normalization) can break comparison with `expect.1`.
  - Implicit dependence on deterministic output ordering from underlying tools.

- **Study notes**
  - This is a minimal pattern for e2fsprogs tests: set env/options, source common runner, compare to expected transcript.
  - `DUMPE2FS_IGNORE_80COL` is a key portability hint for text-based filesystem metadata tests.

