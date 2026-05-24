# Research: sources/base-system/e2fsprogs/tests/f_ea_signed_hash/image.gz

Source group: `group-001675-169aeda987db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_ea_signed_hash/expect.1`
- **Purpose:** Golden output for this test’s first (and only) `e2fsck` run; used for byte-compare validation.
- **Important symbols/configuration:** Captures standard fsck pass sequence (Pass 1–5), final inode/block usage line (`16/24 files`, `29/200 blocks`), and `Exit status is 0`.
- **Dependencies:** Consumed by `run_e2fsck` as `EXP1`; compared against filtered runtime log (`filter.sed` is applied before `cmp`).
- **Integration role:** Defines pass/fail contract for `f_ea_signed_hash` in CI/regression runs.
- **Risks:** Brittle to output-format drift across e2fsck versions, localization differences, or filter behavior changes; exact counts tie this expectation tightly to the bundled image content.
- **Study notes:** This file validates “clean check succeeds” behavior, not repair behavior (no error/correction lines present).

### `sources/base-system/e2fsprogs/tests/f_ea_signed_hash/image.gz`
- **Purpose:** Compressed filesystem fixture that reproduces the EA signed-hash scenario under test.
- **Important symbols/configuration:** Gzip member name `image`; compressed size `1128` bytes; uncompressed size `204800` bytes (200 KiB). Decompresses to `Linux rev 1.0 ext2 filesystem data` with features shown by `file`: `extents`, `64bit`, `large files`, `huge files`; UUID `c342e349-502a-4498-af9b-5fb5bb40cec2`.
- **Dependencies:** Decompressed by `run_e2fsck` (unless `SKIP_GUNZIP=true`) into `$TMPFILE`, then checked by `$FSCK`.
- **Integration role:** Source-of-truth test input that drives the deterministic output captured in `expect.1`.
- **Risks:** Binary fixture is opaque in review; accidental regeneration or toolchain-dependent mutation can silently invalidate expectations. Feature flags in the image can make behavior sensitive to fsck implementation changes.
- **Study notes:** Because it is tiny and highly compressed, this is likely a hand-crafted minimal reproducer rather than a general filesystem sample.

### `sources/base-system/e2fsprogs/tests/f_ea_signed_hash/script`
- **Purpose:** Test driver shim configuring harness behavior for this case.
- **Important symbols/configuration:** `ONE_PASS_ONLY="true"` disables second fsck pass/output (`expect.2` path not used); `. $cmd_dir/run_e2fsck` imports and executes the shared harness.
- **Dependencies:** Relies on harness-provided env (`cmd_dir`, `test_dir`, `test_name`, `FSCK`, `TMPFILE`, etc.) and shared scripts (`run_e2fsck`, indirectly `filter.sed`).
- **Integration role:** Connects this test directory’s fixture/expectation files to the common e2fsprogs test execution framework.
- **Risks:** Implicit env contract: if harness variables are missing or altered, behavior breaks. One-pass mode can miss regressions that only appear on a second “cleanliness” pass.
- **Study notes:** Minimal script indicates this test primarily exercises a fixed image + expected first-pass output, with no custom prep/cleanup logic.

