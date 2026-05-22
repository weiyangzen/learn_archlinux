# Research: sources/base-system/btrfs-progs/tests/fsck-tests/043-bad-inode-generation/bad_inode_transid.img.xz

## Purpose
Prebuilt compressed fsck fixture image for test case `043-bad-inode-generation`, likely targeting inode transaction-id inconsistency handling in repair/check paths.

## Important Symbols / Config
- Path/name: `bad_inode_transid.img.xz`.
- Type: `XZ compressed data, checksum CRC64`.
- Compressed size: `1888` bytes.
- Uncompressed size: `3072` bytes (single stream, single block).
- SHA-256: `5d9e01fcd1f19470b8d2d53259418c20dc2f7ddc6cc9476a1a9a65a13d430b82`.

## Dependencies
- `xz` decompression and `.img` restore pipeline from `tests/common::extract_image()`.
- Generic fsck test executor in `tests/fsck-tests.sh` (`check_all_images` -> `check_image`).
- Btrfs tooling prerequisites (`btrfs`, `btrfs-image`, `btrfs-corrupt-block`, `btrfstune`) loaded by harness.

## Integration Role
- Companion image in same test directory; both images are iterated and validated by shared generic routine.
- Participates in lowmem-repair run gating through sibling `.lowmem_repairable` marker.

## Risks
- Opaque binary artifact; no inline generation script, so intent is inferred from filename and directory taxonomy.
- Small crafted image footprint means minor binary mutation can invalidate edge-case coverage.
- If decompression or restore tooling behavior changes, this fixture may fail before reaching logical fsck assertions.

## Study Notes
- Decompressed payload identified only as generic binary data.
- Metadata indicates deterministic single-stream XZ packing with CRC64; suitable for reproducible integrity checks via hash.
- Should be version-tracked alongside harness behavior when updating fsck lowmem policies.
