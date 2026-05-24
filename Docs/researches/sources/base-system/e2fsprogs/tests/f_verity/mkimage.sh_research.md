# Research: sources/base-system/e2fsprogs/tests/f_verity/mkimage.sh

Source group: `group-001812-0cc1bc8c5537`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_verity/expect.1`
- **Purpose**: Golden output for the `f_verity` fsck test; confirms `e2fsck` completes cleanly on the prepared image.
- **Important symbols/config**: Captures the 5 fsck passes, final filesystem summary, and `Exit status is 0`.
- **Dependencies**: Paired with the test harness (`run_e2fsck`) and the fixture image.
- **Integration role**: Used as expected stdout/stderr reference during test comparison.
- **Risks**: Fragile against output-format drift (wording/percent formatting changes across `e2fsck` versions).
- **Study notes**: The “12/128 files, 58/128 blocks” metrics help confirm fixture shape stayed stable.

### `sources/base-system/e2fsprogs/tests/f_verity/image.gz`
- **Purpose**: Compressed ext4 test image fixture containing a verity-enabled file layout.
- **Important symbols/config**: Binary artifact; not human-editable. Provenance is documented in `mkimage.sh`.
- **Dependencies**: Consumed by fsck test harness; depends indirectly on gzip decompression and ext4 tooling in test flow.
- **Integration role**: Provides deterministic input state for regression testing verity + extent-tree handling.
- **Risks**: Opaque binary can go stale versus generator script; hard to review diffs; regeneration may vary with tool/kernel behavior.
- **Study notes**: Treat as generated fixture; validate by regenerating with `mkimage.sh` when updating expected behavior.

### `sources/base-system/e2fsprogs/tests/f_verity/mkimage.sh`
- **Purpose**: Repro script to build `image.gz` fixture used by the test.
- **Important symbols/config**:
  - `set -e -u` for strict failure behavior.
  - `mke2fs -O 'verity,extents' -b 4096 -N 128 image` defines key FS features/size.
  - Fragmentation pattern (`tmp_*` create/delete) intentionally forces extent-tree index-node traversal.
  - `fsverity enable mnt/file` creates verity metadata path under test.
- **Dependencies**: `bash`, `dd`, `mke2fs`, `mount/umount`, `fsverity`, `gzip`; requires privileges/capabilities to mount loopback images.
- **Integration role**: Documents and reproducibly encodes how the binary fixture was produced.
- **Risks**: Environment-sensitive (kernel support, mount permissions, fsverity availability); fragmentation assumptions may vary across implementations.
- **Study notes**: The inline comment explicitly targets coverage of `scan_extent_node()`-type logic in fsck.

### `sources/base-system/e2fsprogs/tests/f_verity/name`
- **Purpose**: Short human-readable label for the test case.
- **Important symbols/config**: Content is `verity file`.
- **Dependencies**: Test framework metadata conventions.
- **Integration role**: Improves test listing/report readability.
- **Risks**: Minimal; only naming clarity.
- **Study notes**: Keep aligned with test intent if scope expands beyond a single verity-file scenario.

### `sources/base-system/e2fsprogs/tests/f_verity/script`
- **Purpose**: Test entry script invoking the shared e2fsck runner for this fixture.
- **Important symbols/config**:
  - `ONE_PASS_ONLY="true"` toggles harness behavior (single-pass fsck execution mode).
  - `. $cmd_dir/run_e2fsck` sources common test logic.
- **Dependencies**: Shell environment providing `cmd_dir` and `run_e2fsck`.
- **Integration role**: Connects local fixture/expectation with centralized test execution framework.
- **Risks**: Implicit dependency on harness contract (`ONE_PASS_ONLY` semantics, `cmd_dir` availability).
- **Study notes**: Thin wrapper by design; most behavior lives in shared harness, so cross-reference that file for full execution semantics.

