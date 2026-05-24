# Research: sources/base-system/e2fsprogs/tests/f_bad_encryption/mkimage.sh

Source group: `group-001603-15f51fb8b7b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_bad_encryption/expect.1`
- **Purpose:** Golden output for the first `e2fsck` run on a deliberately corrupted encrypted-ext4 test image.
- **Important symbols/configuration:**  
  - `Pass 1..5` progression shows which checker phase catches each corruption class.  
  - Inodes `17–29` are the main bad cases (missing/corrupt xattr, unencrypted children, policy mismatch).  
  - `Exit status is 1` and `FILE SYSTEM WAS MODIFIED` encode that fixes were required/applied.
- **Dependencies:** Depends on exact on-disk fixture layout (`image.gz`) and deterministic `e2fsck` prompt/repair behavior.
- **Integration role:** Regression oracle for encryption-policy integrity checks and follow-up metadata repairs (dir entries, refcounts, bitmaps, free counts).
- **Risks:** Brittle to message-text changes, inode allocation drift, locale/output formatting changes.
- **Study notes:** The file documents a full cascade: encryption metadata errors trigger directory cleanup, then connectivity/refcount/group-summary repairs.

### `sources/base-system/e2fsprogs/tests/f_bad_encryption/expect.2`
- **Purpose:** Golden output for a second `e2fsck` run after repairs.
- **Important symbols/configuration:** All 5 passes complete cleanly; no repair prompts; `Exit status is 0`.
- **Dependencies:** Same fixture post-first-fix state.
- **Integration role:** Verifies idempotence/clean-state convergence after automatic fixes.
- **Risks:** Any residual nondeterminism in first run can break second-run expectations.
- **Study notes:** Paired with `expect.1` to prove “fix once, then clean.”

### `sources/base-system/e2fsprogs/tests/f_bad_encryption/image.gz`
- **Purpose:** Compressed ext4 disk image fixture containing crafted encryption inconsistencies.
- **Important symbols/configuration:** Binary artifact; internal structure is defined by `mkimage.sh` comments and inode choreography.
- **Dependencies:** Built from ext4 tooling semantics at creation time (`mke2fs`, `debugfs`, `e4crypt` behavior).
- **Integration role:** Input corpus consumed by the test harness to reproduce corruption scenarios deterministically.
- **Risks:** Opaque binary is hard to review; regeneration may differ across tool versions/kernel behavior.
- **Study notes:** Treat as generated fixture; source of truth for intent is `mkimage.sh`.

### `sources/base-system/e2fsprogs/tests/f_bad_encryption/mkimage.sh`
- **Purpose:** Fixture-construction script used to produce `image.gz` with targeted bad-encryption cases.
- **Important symbols/configuration:**  
  - Helpers: `do_debugfs`, `create_encrypted_file`, `set_encryption_xattr`, `rm_encryption_xattr`, `clear_encryption`.  
  - Requires patched `debugfs` supporting `fscrypt.*` xattr manipulation.  
  - Explicit inode scenario map in comments: controls (`13–16`), missing xattr (`17–18`), corrupt xattr (`19–22`), unencrypted entries (`23–25`), inconsistent policy (`26–29`), valid v2 (`30–31`), unrecognized version (`32–33`).
  - Uses `mke2fs -O encrypt -b 4096 -N 128`.
- **Dependencies:** `bash`, `dd`, `mke2fs`, `mount/umount`, `debugfs`, `e4crypt`, `stat`, `gzip`; root/system support for loop mounting.
- **Integration role:** Documents and reproducibly generates the test corpus that `expect.1/2` validate against.
- **Risks:** Environment-sensitive (tool patches, privilege requirements, inode assignment assumptions). Script is deterministic only if filesystem allocation behavior stays aligned.
- **Study notes:** Most valuable file for understanding test intent; comments encode expected `e2fsck` decisions per corruption class.

### `sources/base-system/e2fsprogs/tests/f_bad_encryption/name`
- **Purpose:** Short human-readable test label.
- **Important symbols/configuration:** `"missing, corrupt, and inconsistent encryption policies"`.
- **Dependencies:** None beyond test harness metadata conventions.
- **Integration role:** Names the scenario covered by this test directory.
- **Risks:** Low; only descriptive.
- **Study notes:** Matches the three major corruption categories modeled in `mkimage.sh` and asserted in `expect.1`.

