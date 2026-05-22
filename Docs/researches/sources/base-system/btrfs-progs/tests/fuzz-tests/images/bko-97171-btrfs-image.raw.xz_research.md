# Research: bko-97171-btrfs-image.raw.xz

## Purpose
Binary artifact for bug 97171 uninitialized-memory and invalid-access checker failures.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97171-btrfs-image.raw.xz`
- Size: `6748` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ structure: `1` stream, `1` block
- Decompressed size: `16896000` bytes
- Integrity check: `xz -t` passed (`ok`)

## Surrounding Context
- Companion text provides extensive valgrind traces and eventual SIGSEGV evidence.
- Part of 2015-era memory-safety bug cluster.

## Dependencies
- Targets tree-traversal/check logic in btrfs-progs when opening corrupted images.

## Integration Role
- Input fixture for memory-initialization and bounds-hardening regressions.

## Risks
- Vulnerable versions may perform undefined reads/writes leading to process crashes.

## Study Notes
- Pair with dynamic analysis tools to reproduce historical diagnostics consistently.
