# Research: sources/base-system/e2fsprogs/tests/d_special_files/expect

Source group: `group-001590-4400e809cad9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/d_special_files/expect`
- **Purpose:** Golden output for the `d_special_files` regression test; defines exact expected `debugfs`/`e2fsck` behavior after creating symlinks, FIFO, block device, and char device in a fresh ext filesystem image.
- **Important symbols/configuration:** Verifies inode metadata (`Type`, `Mode`, `Size`, `Blockcount`, timestamps), fast symlink vs block-backed symlink behavior (`foo` size 3 with `Fast link dest`, `foo2` size 80 with allocated block), device major/minor encoding (`08:00`, `01:03`), and final fsck clean pass.
- **Dependencies:** Output shape depends on `debugfs`, `mke2fs`, `e2fsck`, and test harness output normalization (e.g., filtered/normalized paths and transient text).
- **Integration role:** Acts as the comparison baseline (`cmp`/`diff`) for pass/fail in the test harness; any behavior drift in on-disk inode layout/reporting will surface here.
- **Risks:** Highly brittle to formatting or metadata changes (inode numbering, block numbers, textual formatting, fsck wording). Even harmless upstream output tweaks can fail the test.
- **Study notes:** Good reference for ext special-file representation checks: inline symlink storage threshold behavior, special inode type reporting, and device number display format.

## `sources/base-system/e2fsprogs/tests/d_special_files/name`
- **Purpose:** Human-readable test description string: “create special files in debugfs”.
- **Important symbols/configuration:** Single-line label consumed by test framework for reporting.
- **Dependencies:** Test harness conventions for `name` files.
- **Integration role:** Used in status lines (`ok`/`failed`/`skipped`) to identify this case in suite output.
- **Risks:** Minimal; only reporting clarity is affected.
- **Study notes:** Confirms test intent at a glance; useful anchor when scanning many `d_*` tests.

## `sources/base-system/e2fsprogs/tests/d_special_files/script`
- **Purpose:** Builds a deterministic 512 KiB ext image, uses `debugfs` write mode to create special files, captures inspection output, runs fsck verification, and compares with `expect`.
- **Important symbols/configuration:**  
  - `DEBUGFS_EXE` gate skips test if `debugfs` unavailable.  
  - `VERIFY_FSCK_OPT=-yf` enforces fsck auto-fix/yes flow in this test path.  
  - Determinism controls in `debugfs`: `set_current_time`, `set_super_value lastcheck 0`, `hash_seed null`, `mkfs_time 0`.  
  - Created objects: `symlink foo bar`, long symlink `foo2 ...80 chars...`, `mknod pipe p`, `mknod sda b 8 0`, `mknod null c 1 3`.  
  - Output post-processing via `sed -f $cmd_dir/filter.sed`.
- **Dependencies:** Shell harness variables (`$MKE2FS`, `$DEBUGFS`, `$FSCK`, `$TMPFILE`, `$test_name`, `$test_dir`, `$cmd_dir`), `dd`, `sed`, `cmp`, `diff`, and supporting `filter.sed`.
- **Integration role:** Core executable test logic for this case; produces `.log`, `.ok`, or `.failed` artifacts used by suite orchestration.
- **Risks:**  
  - Hardcoded probe `block_dump 28` can break if block placement changes.  
  - Exact textual matching is sensitive to tool output/version differences.  
  - Assumes specific filesystem creation behavior (`-b 1024`, size, linux creator OS) for stable inode/block layout.
- **Study notes:** This script is a strong example of how e2fsprogs tests force reproducibility before snapshot comparison; deterministic superblock/time setup is the key technique.

