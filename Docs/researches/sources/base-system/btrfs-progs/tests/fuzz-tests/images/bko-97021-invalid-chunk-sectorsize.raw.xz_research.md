# Research: bko-97021-invalid-chunk-sectorsize.raw.xz

## Purpose
Binary crafted image for bug 97021 (abort path in userspace checker).

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97021-invalid-chunk-sectorsize.raw.xz`
- Size: `6472` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ structure: `1` stream, `1` block
- Decompressed size: `16896000` bytes
- Integrity check: `xz -t` passed (`ok`)

## Surrounding Context
- Companion text: `bko-97021-invalid-chunk-sectorsize.raw.txt` with `SIGABRT` trace.
- Naming indicates chunk/sectorsize corruption class.

## Dependencies
- Exercised by `btrfs check` chunk/extent traversal.

## Integration Role
- Regression artifact for replacing abort-style failure on malformed metadata.

## Risks
- Unpatched tools may terminate abruptly without controlled diagnostics.

## Study Notes
- Keep in sequence with 97031/97041 to study related map-metadata validation gaps.
