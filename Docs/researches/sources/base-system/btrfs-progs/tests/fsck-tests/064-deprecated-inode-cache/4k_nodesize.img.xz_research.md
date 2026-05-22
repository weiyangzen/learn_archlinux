# Research: sources/base-system/btrfs-progs/tests/fsck-tests/064-deprecated-inode-cache/4k_nodesize.img.xz

## Purpose
Compressed fixture image for `btrfs-progs` fsck test case `064-deprecated-inode-cache`. It is intended to trigger a validation failure in `btrfs check` when deprecated inode-cache metadata is present.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/064-deprecated-inode-cache/4k_nodesize.img.xz`
- Size: `17320` bytes (compressed)
- Mode: `-rw-r--r--`
- File type: `XZ compressed data, checksum CRC64`
- XZ structure: 1 stream, 1 block
- Uncompressed size: `32768` bytes (`32.0 KiB`)
- Compression ratio: `0.529`
- Direct payload inspection via `file` on decompressed stream reports generic `data` (no higher-level signature surfaced by `file`)

## Important Contents (inferred)
- Likely a small crafted Btrfs filesystem image with `4k` node size, matching filename `4k_nodesize.img.xz`.
- Used as immutable golden test input; corruption pattern is intentional for negative testing.

## Dependencies
- Consumed by sibling `test.sh` through the shared fsck-tests harness (`check_all_images`).
- Requires runtime tools from the harness and btrfs-progs binary under test.

## Integration Role
- Serves as deterministic artifact for regression coverage: verifies that deprecated inode-cache state is treated as an error by `btrfs check`.
- Helps prevent silent acceptance of legacy/invalid metadata formats.

## Risks
- Binary fixture is opaque without deeper offline forensic tooling; accidental replacement could invalidate test intent while still looking structurally valid.
- Tight coupling to checker behavior: diagnostics or strictness changes in `btrfs check` may require fixture or expectation updates.

## Study Notes
- For deeper analysis, unpack to a temporary path and inspect with Btrfs-specific tools (for example `btrfs inspect-internal`) instead of relying on generic `file` output.
- Keep this artifact versioned exactly; byte-level changes should be reviewed as behavioral test changes.
