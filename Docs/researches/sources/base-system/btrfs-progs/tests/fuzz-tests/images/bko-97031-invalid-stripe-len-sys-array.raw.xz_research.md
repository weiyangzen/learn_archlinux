# Research: bko-97031-invalid-stripe-len-sys-array.raw.xz

## Purpose
Binary image for bug 97031 invalid `stripe_len` divide-by-zero reproduction.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97031-invalid-stripe-len-sys-array.raw.xz`
- Size: `7128` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ structure: `1` stream, `1` block
- Decompressed size: `16896000` bytes
- Integrity check: `xz -t` passed (`ok`)

## Surrounding Context
- Companion text captures `map->stripe_len == 0` in `__btrfs_map_block`.
- System-array corruption themed sample.

## Dependencies
- Depends on chunk-tree/system-array parsing and mapping arithmetic in test consumers.

## Integration Role
- Corpus payload for validating non-zero stripe length checks.

## Risks
- Known to trigger SIGFPE in vulnerable checker builds.

## Study Notes
- Useful in differential testing between kernel fail-fast and userspace behavior.
