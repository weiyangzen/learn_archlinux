# Research: sources/base-system/e2fsprogs/tests/f_resize_inode/expect

Source group: `group-001782-b30220bda9ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_resize_inode/expect`

**Purpose**
- Golden output for an e2fsck regression test covering `resize_inode` metadata corruption and repair paths.

**Important symbols/configuration reflected**
- Filesystem is created with `mke2fs -O resize_inode -b 1024 -g 1024 ... 16384`.
- Corruptions injected into resize-related metadata:
  - Inode 7 block pointer mutation: `set_inode_field <7> block[2] 42`
  - Resize inode cleared: `clri <7>`
  - Inode 7 map entry mutation: `set_inode_field <7> bmap[524] 57`
  - Superblock field mutation: `reserved_gdt_blocks` set to `15679`, then `32`.

**Dependencies/integration signals**
- Assumes interaction between `debugfs` corruption writes and `e2fsck` recovery behavior.
- Captures expected prompts and forced repairs (`Fix? yes`, recreate resize inode).
- Encodes exit-status contract:
  - `0` for clean checks
  - `1` when filesystem is modified during repair.

**Integration role in test suite**
- Used as exact compare target for the companion `script` output after filtering.
- Verifies both detection and deterministic repair outcomes across multiple corruption classes.

**Risks**
- Very brittle to output wording/format changes in `mke2fs`, `e2fsck`, and `debugfs`.
- Sensitive to accounting details (block counts/group counts), so behavior drift can fail test even if safety is intact.
- Depends on `resize_inode` legacy behavior; future ext4 feature shifts may require expectation updates.

**Study notes**
- Pattern repeated per case: corrupt -> first fsck modifies (exit 1) -> second fsck clean (exit 0).
- `reserved_gdt_blocks=32` case demonstrates large bitmap/free-block reconciliation, not just inode fixup.

---

## `sources/base-system/e2fsprogs/tests/f_resize_inode/script`

**Purpose**
- Driver script that builds a `resize_inode` filesystem image, injects targeted corruptions via `debugfs`, runs fsck passes, and diffs result against `expect`.

**Important symbols/configuration**
- `test_description="e2fsck with resize_inode"`.
- Early skip if `debugfs` executable missing.
- Core knobs:
  - `FSCK_OPT=-yf` (force checks + auto-yes repairs)
  - `OUT=$test_name.log`
  - `EXP` points to `expect` or decompressed `expect.gz`.
- Corruption sequence matches `expect` exactly (inode block, inode clear, bmap, `reserved_gdt_blocks` high then normalized).
- Output normalization via `sed -f $cmd_dir/filter.sed`.

**Dependencies**
- External tools/env: `$MKE2FS`, `$FSCK`, `$DEBUGFS`, `dd`, `gunzip`, `sed`, `cmp`, `diff`.
- Test harness vars: `$test_name`, `$test_dir`, `$cmd_dir`, `$TMPFILE`, `$DIFF_OPTS`.

**Integration role**
- Standard e2fsprogs test-harness style: produce `.log`, compare with canonical output, emit `.ok` or `.failed`.
- Validates not only fsck success but specific recovery transcript and exit-code behavior across repeated runs.

**Risks / notable issues**
- Likely variable typo in gzip path: writes decompressed output to `$EXP1` though `EXP` is set to `$test_name.tmp`; can break gzipped expectation flow.
- Cleanup mismatch: `rm -f tmp_expect` may not remove `$EXP` temp file.
- Strongly output-coupled; minor upstream message changes can trigger false failures.

**Study notes**
- `dd ... count=512` pre-creates a small file before `mke2fs` expands/rewrites it; this mirrors older harness patterns for deterministic file setup.
- Script intentionally runs fsck twice after each destructive mutation to assert “repair then clean” behavior.

