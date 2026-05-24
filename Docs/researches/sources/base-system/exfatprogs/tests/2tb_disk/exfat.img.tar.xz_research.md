# Research: sources/base-system/exfatprogs/tests/2tb_disk/exfat.img.tar.xz

Source group: `group-002028-5f6a28ae2e97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/exfatprogs/tests/2tb_disk/exfat.img.tar.xz`

**Purpose**
- Prebuilt fsck test fixture archive containing a single disk image `exfat.img` representing a ~2 TiB-scale exFAT case.
- Lets tests validate corruption detection/repair on a very large filesystem layout without storing a huge raw file in Git.

**Important symbols / configuration**
- Archive format: XZ-compressed tar (`CRC64`), one stream/block.
- On-disk archive size: ~13.1 KiB compressed.
- Declared payload in tar: `exfat.img` size `2199023910912` bytes (2 TiB + 64 KiB), mtime `2020-07-07 15:30`, owner `hyunchul/hyunchul`.
- Test harness constant: `IMAGE_FILE=exfat.img` in `tests/test_fsck.sh`.

**Dependencies**
- Runtime tools: `tar` with XZ support (extract path in test script uses `tar -xf` directly).
- Test binary dependency: `fsck.exfat` (or overrides via `FSCK1`/`FSCK2`).
- Optional system dependency: loop devices if test mode enables `NEED_LOOPDEV`.

**Integration role**
- `tests/test_fsck.sh` auto-discovers `*.tar.xz` fixtures, extracts them to produce `exfat.img`, then runs:
  1. detection pass (`fsck.exfat` output must include `ERROR:` or `corrupted`)
  2. repair pass (`-y -s`)
  3. post-repair clean pass (must exit 0)
- This file is therefore part of the generic fixture-driven fsck regression pipeline, not a standalone script.

**Risks**
- Tooling portability risk: environments lacking `tar`+XZ integration will fail fixture extraction.
- Sparse/large-file semantics risk: although compressed tiny, extracted image logically huge; behavior depends on filesystem/sparse support and available quota/inode semantics.
- Signal-fragility risk: detection check greps text (`ERROR:`/`corrupted`), so wording changes in `fsck.exfat` can break tests even if behavior is correct.
- Metadata opacity risk: binary fixture cannot be code-reviewed like generated test scripts; corruption intent/details are not self-describing.

**Study notes**
- Treat this as a data fixture, not source logic.
- For deeper understanding, pair with `tests/test_fsck.sh` flow and any fixture-generation docs/scripts (none found adjacent to this file).
- If reproducing/refreshing fixture, verify resulting tar still preserves expected `exfat.img` name and large-size semantics consumed by the harness.

