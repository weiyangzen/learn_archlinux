# Research: bko-96971-btrfs-image.raw.xz

## Purpose
Binary input corresponding to bug 96971 (`csum_size == 0` divide-by-zero in checker).

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-96971-btrfs-image.raw.xz`
- Size: `6448` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ structure: `1` stream, `1` block
- Decompressed size: `16896000` bytes
- Integrity check: `xz -t` passed (`ok`)

## Surrounding Context
- Paired with `bko-96971-btrfs-image.txt` detailing SIGFPE in `count_csum_range()`.
- Early (2015) bug corpus item.

## Dependencies
- Used by `btrfs check`/open paths in btrfs-progs regression testing.

## Integration Role
- Baseline crafted image for checksum-parameter validation regressions.

## Risks
- Can provoke divide-by-zero in vulnerable code versions.

## Study Notes
- Small compressed size but full filesystem image payload after decompression; preserves deterministic repro value.
