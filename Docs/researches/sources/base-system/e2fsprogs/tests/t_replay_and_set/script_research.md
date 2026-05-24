# Research: sources/base-system/e2fsprogs/tests/t_replay_and_set/script

Source group: `group-001959-b71627f3e31c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/t_replay_and_set/expect`

**Purpose**
- Golden output for the `t_replay_and_set` regression test.
- Verifies a full lifecycle: create ext4, pre-fsck clean pass, dirty journal manipulation, `tune2fs` on dirty journal, then fsck-triggered recovery and bitmap/inode repairs.

**Important Signals**
- Initial fsck exits `0` (clean enough after creation).
- After journal tampering + label set, second fsck reports:
  - block bitmap differences
  - inode bitmap differences
  - inode bitmap padding fix
- Final fsck exit is `1` and filesystem marked modified, which is expected for “errors found and fixed”.

**Dependencies / Coupling**
- Strongly coupled to exact/filtered output format of `mke2fs`, `e2fsck`, and related tools.
- Includes 64-bit feature warning text; this can be version/config dependent and is usually stabilized by output filtering.

**Integration Role**
- Acts as pass/fail oracle via `cmp` against runtime log after `filter.sed` normalization.

**Risks**
- Fragile against upstream message wording/order changes.
- Feature/config-specific lines (e.g., 64-bit checksum warning) may cause false failures if environment differs.

**Study Notes**
- Exit code semantics are central: `0` first fsck, `1` second fsck (fixed issues).
- The expected bitmap ranges suggest deliberate corruption/replay path validation.

---

## FILE: `sources/base-system/e2fsprogs/tests/t_replay_and_set/name`

**Purpose**
- Human-readable test descriptor: `recover journal and clear features`.

**Integration Role**
- Consumed by harness for test listing/reporting (`$test_description` in script output).

**Risk**
- Description says “clear features,” but script behavior is mostly journal replay/recovery plus label update; wording may be broader than implementation.

**Study Notes**
- Keep this aligned with actual script intent to reduce confusion in large test runs.

---

## FILE: `sources/base-system/e2fsprogs/tests/t_replay_and_set/script`

**Purpose**
- End-to-end shell test that validates recovery behavior when journal contents are manipulated and metadata is changed on a dirty-journal filesystem.

**Important Symbols / Configuration**
- Tool env vars: `MKE2FS`, `FSCK`, `DUMPE2FS`, `DEBUGFS`, `TUNE2FS`, `DEBUGFS_EXE`.
- Test controls: `FSCK_OPT=-fy`, `OUT=$test_name.log`, expected file handling (`expect` or `expect.gz`).
- Filesystem creation flags: `-b 4096 -O has_journal,metadata_csum -T ext4`.
- Fsck uses `-N test_filesys` (sets displayed fs name in output).
- Debugfs command file (`$TMPFILE.cmd`):
  - `jo` (open journal)
  - `jw -b $bitmaps /dev/zero` (write zeros to journal blocks inferred from dumpe2fs bitmap locations)
  - `jc` (close journal)

**Dependencies**
- Requires executable `debugfs`; test is skipped otherwise.
- Relies on `grep/sed/tr/gunzip/cmp/diff` and shared harness vars (`test_name`, `test_dir`, `cmd_dir`, `DIFF_OPTS`, etc.).
- Depends on `filter.sed` normalization before comparison.

**Integration Role**
- Standard e2fsprogs test-harness pattern:
  1. generate `.new` output,
  2. normalize,
  3. compare against expected,
  4. emit `.ok` or `.failed`.

**Risks / Issues**
- `gunzip < $test_dir/expect.gz > $EXP1` appears inconsistent: script sets `EXP=$test_name.tmp` but writes to `$EXP1`. If `EXP1` is unset, this can break gzipped-expect handling.
- Output-based assertions remain brittle across tool output changes.
- Journal tampering logic depends on parsing `dumpe2fs` text (`grep 'bitmap at'`), which is format-sensitive.

**Study Notes**
- This test validates a subtle workflow: modifying fs metadata (`tune2fs -L`) while journal is dirty should trigger replay and detectable bitmap corrections.
- Final cleanup unsets `IMAGE FSCK_OPT OUT EXP`; if harness uses `IMAGE`, this avoids leakage across tests.

