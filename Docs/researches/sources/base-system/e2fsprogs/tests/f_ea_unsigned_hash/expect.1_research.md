# Research: sources/base-system/e2fsprogs/tests/f_ea_unsigned_hash/expect.1

Source group: `group-001676-1396671904ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_ea_unsigned_hash/expect.1`
- **Purpose:** Golden output for the first `e2fsck` run in this test case; defines pass/fail by exact log comparison.
- **Important symbols/config:** Contains the expected 5 fsck pass lines, final filesystem summary (`16/24 files`, `29/200 blocks`), and `Exit status is 0`.
- **Dependencies:** Compared by `tests/run_e2fsck` via `cmp`/`diff` after output filtering (`filter.sed`).
- **Integration role:** Acts as the assertion artifact for `OUT1` when `ONE_PASS_ONLY=true`; if output diverges, test is marked failed.
- **Risks:** Highly brittle to benign output-format changes (wording/order/count formatting) in `e2fsck`; can fail without behavioral regression.
- **Study notes:** This fixture validates a **clean check path** (no repairs logged, zero exit status), not repair behavior.

### `sources/base-system/e2fsprogs/tests/f_ea_unsigned_hash/image.gz`
- **Purpose:** Compressed filesystem image used as test input for fsck.
- **Important symbols/config:**  
  - Gzip member name: `image`  
  - Compressed size: `1321` bytes  
  - Uncompressed size: `204800` bytes  
  - `file` on decompressed stream: ext2 filesystem data, with extents/64bit/large+huge files flags.
- **Dependencies:** Decompressed by `run_e2fsck` (`gunzip < $IMAGE > $TMPFILE`) unless `SKIP_GUNZIP=true`.
- **Integration role:** Supplies deterministic on-disk state that should produce the `expect.1` transcript.
- **Risks:** Opaque binary fixture; hard to review semantically in diffs. Any regeneration may change fs metadata and invalidate expected logs.
- **Study notes:** Directory name suggests this image targets an EA-hash edge case (`f_ea_unsigned_hash`), but that semantic is not directly visible from binary content alone.

### `sources/base-system/e2fsprogs/tests/f_ea_unsigned_hash/script`
- **Purpose:** Minimal test driver for this case.
- **Important symbols/config:**  
  - `ONE_PASS_ONLY="true"` disables second fsck pass/`expect.2` checks.  
  - `. $cmd_dir/run_e2fsck` sources shared harness logic.
- **Dependencies:** Relies on environment provided by the test framework (`cmd_dir`, `test_dir`, `test_name`, `FSCK`, `TMPFILE`, etc.) and `tests/run_e2fsck`.
- **Integration role:** Binds this folder’s fixtures (`image.gz`, `expect.1`) to common execution/verification flow.
- **Risks:** Implicit dependency on harness defaults (`FSCK_OPT=-yf`, output filtering) can hide behavior if defaults change globally.
- **Study notes:** Because it is one-pass-only, this test does not validate post-repair idempotence/second-pass cleanliness.

