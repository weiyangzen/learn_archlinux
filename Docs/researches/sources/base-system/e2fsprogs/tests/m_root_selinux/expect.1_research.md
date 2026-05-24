# Research: sources/base-system/e2fsprogs/tests/m_root_selinux/expect.1

Source group: `group-001892-bf572d284569`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/m_root_selinux/expect.1`

**Purpose**
- Golden expected output for a test run that creates and checks a tiny ext filesystem configured with a root SELinux context.
- Verifies toolchain behavior is successful (`Exit status is 0`) and filesystem metadata/layout matches expected baseline.

**Important symbols / configuration surfaced in output**
- Filesystem size/profile: `1024` 1k blocks, `128` inodes.
- Features expected: `ext_attr resize_inode dir_index filetype sparse_super`.
- Health checks: full `e2fsck` pass 1–5 with no reported errors.
- Structural metadata checks include block/inode counts, inode size (`256`), first inode (`11`), reserved blocks, group layout, free space map.

**Dependencies**
- Produced by the test harness invoking `mke2fs` + checking tools (likely `e2fsck`, `dumpe2fs`/similar report emitters).
- Coupled to exact formatting/version behavior of e2fsprogs output.

**Integration role**
- Acts as regression oracle in automated tests: current command output is diffed against this file.
- Ensures `root_selinux` creation path does not break normal filesystem creation/check/report invariants.

**Risks**
- Highly brittle to benign output formatting or default-feature changes across e2fsprogs versions/locales.
- Control-character/progress-line artifacts (`done`) may cause portability/noise issues in comparisons.
- No explicit SELinux label line shown in this expected file; SELinux-specific validation may be indirect or handled elsewhere.

**Study notes**
- Treat as snapshot-based verification, not semantic parsing.
- If test fails after upstream formatting changes, inspect whether semantic fields changed vs. cosmetic churn before updating.
- Cross-check companion scripts to confirm where SELinux-specific assertion is actually enforced.

---

### FILE: `sources/base-system/e2fsprogs/tests/m_root_selinux/script`

**Purpose**
- Defines the test scenario “root directory SELinux security context” and delegates execution to shared harness logic.

**Important symbols / configuration**
- `DESCRIPTION="root directory SELinux security context"`: human-readable test intent.
- `FS_SIZE=1024`: tiny deterministic filesystem size for fast, stable testing.
- `MKE2FS_OPTS="-E root_selinux=system_u:object_r:root_t"`: key option under test; passes extended mke2fs option to set root inode SELinux context.
- `. $cmd_dir/run_mke2fs`: sources common runner script that performs creation/check/expect comparison.

**Dependencies**
- Requires shell test framework variables/functions, especially `cmd_dir` and `run_mke2fs`.
- Depends on `mke2fs` support for `-E root_selinux=...` and environment where SELinux-related option parsing is available.

**Integration role**
- Minimal per-case config layer in a table-driven test pattern: this file sets knobs; shared harness executes and validates against `expect.*`.
- Keeps test suite consistent by reusing common setup/assertion code.

**Risks**
- Implicit dependency on external harness behavior; this file alone does not show explicit assertions.
- Hardcoded context string may become invalid if policy naming conventions differ in some environments.
- Small FS size is good for speed but may not expose edge cases of larger layouts.

**Study notes**
- To understand pass/fail mechanics, inspect `run_mke2fs` and how it maps to `expect.1`.
- Useful pattern exemplar for adding new mke2fs `-E` option tests: keep case-specific vars here, logic in shared runner.

