# Research: sources/base-system/e2fsprogs/tests/r_move_itable/expect

Source group: `group-001921-d811434c7e26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/r_move_itable/expect`

**Purpose**
- Golden output for a regression test that validates `resize2fs` behavior when online metadata growth forces inode-table relocation.

**Important symbols/configuration captured**
- Initial filesystem is built with `mke2fs ... -b 1024 -g 256 -O ^resize_inode`.
- Repeated growth targets: `10000`, `20000`, `30000`, `40000` blocks.
- `dumpe2fs` snapshots after each growth show group descriptor/bitmap/inode-table placement changes.
- `e2fsck` (`test_filesys`) must exit `0` each round.

**Dependencies reflected**
- Output format and semantics of `mke2fs`, `resize2fs -p`, `dumpe2fs`, `e2fsck`.
- Stable formatting assumptions later normalized by `filter.sed` in the script.

**Integration role**
- Acts as canonical comparator for the script’s generated log; test passes only if transformed runtime output matches this file.

**Risks / brittleness**
- Very format-sensitive: small upstream wording/layout changes in tool output can fail the test.
- Metadata values (UUID generation notices, descriptor placement details) can vary unless normalization is complete.
- Extremely large fixture is hard to review and update safely.

**Study notes**
- Key signal is progression of resize passes: pass 5 (“Moving inode table”) appears at larger sizes (notably 30000/40000), proving relocation path execution.
- Group descriptor expansion in sparse-super groups drives metadata pressure that triggers inode table movement scenarios.


### `sources/base-system/e2fsprogs/tests/r_move_itable/name`

**Purpose**
- Human-readable test description: “filesystem resize which requires moving the inode table”.

**Important symbols/configuration**
- Single-line descriptor used by test harness reporting (`$test_description`).

**Dependencies**
- Test framework conventions for `name` files.

**Integration role**
- Labels pass/fail output and helps identify this specific resize/relocation regression.

**Risks**
- Low technical risk; only reporting clarity risk if text drifts from actual behavior.

**Study notes**
- Description aligns with pass-5 relocation behavior observed in `expect`.


### `sources/base-system/e2fsprogs/tests/r_move_itable/script`

**Purpose**
- End-to-end shell test that creates a tiny ext2/3-style image, repeatedly enlarges it, verifies consistency with `e2fsck`, normalizes nondeterministic fields, and diffs against expected output.

**Important symbols/configuration**
- Tool gates: requires executable `$RESIZE2FS_EXE` and `$DEBUGFS_EXE`.
- Filesystem layout knobs: `-b 1024 -g 256 -O ^resize_inode` intentionally remove reserved resize inode path.
- Resize sequence: `10000 -> 20000 -> 30000 -> 40000`.
- Determinism resets after each fsck:
  - `debugfs set_super_value lastcheck 0`
  - `debugfs set_super_value hash_seed null`
  - `debugfs set_super_value mkfs_time 0`
  - `tune2fs -c 20 -U clear`
- Final normalization: `sed -f $cmd_dir/filter.sed` plus line-join rewrite for block/inode bitmap lines.

**Dependencies**
- External binaries via env vars: `$MKE2FS`, `$DUMPE2FS`, `$RESIZE2FS`, `$FSCK`, `$DEBUGFS`, `$TUNE2FS`, `gunzip`, `sed`, `cmp`, `diff`.
- Harness vars/files: `$test_name`, `$test_description`, `$TMPFILE`, `$test_dir`, `$cmd_dir/filter.sed`, `$DIFF_OPTS`.

**Integration role**
- Core regression executor in e2fsprogs tests: emits `$test_name.log`, compares against expected fixture, and writes `.ok` or `.failed`.

**Risks / issues**
- `expect.gz` branch appears to gunzip into `$EXP1` while setting `EXP=$test_name.tmp`; likely typo/fragility if `$EXP1` is unset.
- Heavy dependence on exact command output formatting makes test sensitive to upstream textual changes.
- Repetition is manual; sequence edits are error-prone.

**Study notes**
- This test intentionally stresses metadata relocation path, not just generic growth.
- Clearing UUID/time/hash seed is essential because resize can emit “Filesystem did not have a UUID; generating one.” and otherwise produce nondeterministic dumps.

