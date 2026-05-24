# Research: sources/base-system/e2fsprogs/tests/m_root_perms/expect.1

Source group: `group-001891-3dc8923857b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/m_root_perms/expect.1`

**Purpose**
- Golden expected output for the `m_root_perms` test case.
- Captures successful filesystem creation/check/inspection output for a tiny ext filesystem image.

**Important symbols / configuration seen in output**
- Filesystem size profile: `1024` 1k blocks, `128` inodes.
- Feature flags shown: `ext_attr resize_inode dir_index filetype sparse_super`.
- Integrity/check flow shown (`Pass 1`..`Pass 5`) with `Exit status is 0`.
- Root-reserved ownership fields visible:  
  - `Reserved blocks uid: 0`  
  - `Reserved blocks gid: 0`
- Static layout details (group tables, inode table ranges, free blocks/inodes) are part of the expected baseline.

**Dependencies**
- Depends on deterministic output from the test harness/tools that generate and inspect the filesystem (likely via `run_mke2fs` flow).
- Sensitive to formatting/content emitted by e2fsprogs utilities.

**Integration role**
- Serves as oracle text for regression detection: if utility behavior, defaults, or output format changes, this file will no longer match.

**Risks**
- Highly brittle to harmless textual/output-order changes.
- May fail across versions/platforms if defaults or reporting fields differ.
- The file does not explicitly show root inode mode bits; it validates behavior indirectly through full output matching.

**Study notes**
- Useful as a snapshot of expected defaults plus post-create consistency checks.
- When debugging failures, compare changed lines around feature flags, reserved uid/gid, and block/inode accounting first.

---

### FILE: `sources/base-system/e2fsprogs/tests/m_root_perms/script`

**Purpose**
- Defines the test setup for validating root directory permissions behavior during filesystem creation.

**Important symbols / configuration**
- `DESCRIPTION="root directory permissions"`: human-readable test label.
- `FS_SIZE=1024`: small test filesystem size.
- `MKE2FS_OPTS="-E root_perms=0464"`: key test input; passes extended option to set root directory permissions.
- `. $cmd_dir/run_mke2fs`: sources shared harness logic that executes the test.

**Dependencies**
- Requires test harness environment variable `cmd_dir`.
- Depends on shared helper script `run_mke2fs`.
- Requires `mke2fs` support for `-E root_perms=...`.

**Integration role**
- Minimal per-test configuration layer; delegates execution and comparison mechanics to common harness code.
- Pairs with `expect.1` to define input (`script`) and expected output (`expect.1`).

**Risks**
- If `run_mke2fs` behavior changes, this test may change meaning without edits here.
- Option support/version drift for `root_perms` can break the test.
- Very small FS size can expose size-specific behavior not representative of larger filesystems.

**Study notes**
- This file is the authoritative place for the test’s intent and parameters.
- To extend coverage, vary `root_perms` values and inspect resulting expected-output deltas.

