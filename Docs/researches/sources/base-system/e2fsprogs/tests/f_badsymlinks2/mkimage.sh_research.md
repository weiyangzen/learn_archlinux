# Research: sources/base-system/e2fsprogs/tests/f_badsymlinks2/mkimage.sh

Source group: `group-001622-3b9b7eb36c24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_badsymlinks2/expect.1`
- **Purpose**: Golden output for the **first fsck/e2fsck pass** on a deliberately corrupted ext filesystem image. Confirms detection and repair prompts for bad symlink metadata/content.
- **Important symbols/config**:
  - Pass flow: `Pass 1..5`.
  - Repeated diagnostic: `Symlink ... is invalid. Clear? yes`.
  - Terminal state: `***** FILE SYSTEM WAS MODIFIED *****` and `Exit status is 1`.
- **Dependencies**: Depends on deterministic `e2fsck` messaging format and inode/path layout in `image.gz`.
- **Integration role**: Baseline assertion that corruption is found and corrected; used before `expect.2` (post-repair clean run).
- **Risks**:
  - Brittle against wording or ordering changes in `e2fsck` output.
  - Inode-number coupling means fixture regeneration may require updating expectations.
- **Study notes**:
  - Covers 5 feature contexts (`default`, `encrypted`, `extents`, `extents_encrypted`, `inline_data`) and 7 corruption patterns each (35 invalid symlink cases total).
  - Confirms interactive clear action is auto-answered `yes`.

### FILE: `sources/base-system/e2fsprogs/tests/f_badsymlinks2/expect.2`
- **Purpose**: Golden output for the **second fsck/e2fsck pass** after repairs; verifies filesystem is now clean.
- **Important symbols/config**:
  - Same 5-pass structure.
  - No invalid-symlink diagnostics.
  - `Exit status is 0` with no “modified” banner.
- **Dependencies**: Requires successful repair behavior from first run and stable summary formatting.
- **Integration role**: Idempotence/cleanup validation: first run fixes, second run reports no further issues.
- **Risks**:
  - Can fail if first-pass fixes change semantics, or if output format changes.
- **Study notes**:
  - Pairing `expect.1` + `expect.2` encodes a two-phase corruption-repair test contract.

### FILE: `sources/base-system/e2fsprogs/tests/f_badsymlinks2/image.gz`
- **Purpose**: Compressed filesystem fixture containing crafted bad symlink states used by this test.
- **Important symbols/config**: Binary artifact; details are not human-readable here. Provenance is explicitly documented in `mkimage.sh`.
- **Dependencies**: Consumed by test harness/e2fsck; produced by `mke2fs`, `debugfs`, `tune2fs`, `e4crypt`, and `gzip`.
- **Integration role**: Canonical input snapshot for reproducible corruption scenarios across ext4 feature combinations.
- **Risks**:
  - Opaque binary drift (hard to review in diffs).
  - Tool-version sensitivity when regenerating may alter inode allocation or layout.
- **Study notes**:
  - Treat `mkimage.sh` as source of truth; regenerate artifact only with controlled toolchain to keep expectations stable.

### FILE: `sources/base-system/e2fsprogs/tests/f_badsymlinks2/mkimage.sh`
- **Purpose**: Fixture generator script that builds `image.gz` with many targeted symlink corruptions across feature modes.
- **Important symbols/config**:
  - `BLOCKSIZE=4096`.
  - Helper funcs: `do_debugfs`, `do_tune2fs`, `symlink`, `set_encrypted_symlink_len`, `create_symlinks`, `create_encrypted_symlinks`.
  - Filesystem creation: `mke2fs -O 'encrypt,^extents,^64bit' -b $BLOCKSIZE -I 256`.
  - Feature toggles mid-run: `tune2fs -O extents`, `debugfs -R 'feature inline_data'`.
  - Corruption mechanisms:
    - `set_inode_field ... i_size` mismatch (too small/large).
    - `zap_block` byte edits (including encrypted length header bytes).
    - Boundary cases near fast/slow symlink thresholds and block-size limits.
- **Dependencies**:
  - External tools: `mke2fs`, `debugfs`, `tune2fs`, `e4crypt`, `mount/umount`, `perl`, `gzip`, `stat`, `ln`, `dd`.
  - Requires privileges/environment allowing loopback mount + ext filesystem ops.
- **Integration role**: Produces deterministic multi-scenario corruption fixture that `expect.1`/`expect.2` validate against.
- **Risks**:
  - Environment fragility (mount permissions, missing `e4crypt`, kernel feature support).
  - Quoting/style issues (`tune2fs $@`) rely on simple args; generally okay here but non-robust pattern.
  - Determinism can break with toolchain/version differences.
- **Study notes**:
  - “Move encrypted symlinks to unencrypted dir” step is key for stable fsck path output while preserving encrypted target payload behavior.
  - Overhead handling (`overhead=2` for encrypted) models on-disk encoded-length differences.

### FILE: `sources/base-system/e2fsprogs/tests/f_badsymlinks2/name`
- **Purpose**: Human-readable test label: “more types of corrupted symlinks”.
- **Important symbols/config**: Single-line descriptor only.
- **Dependencies**: Used by surrounding test framework metadata/reporting.
- **Integration role**: Identifies scenario intent in test listings/results.
- **Risks**: Minimal; only descriptive drift risk if behavior evolves without renaming.
- **Study notes**: Confirms this case extends prior bad-symlink coverage rather than introducing unrelated fsck domains.

