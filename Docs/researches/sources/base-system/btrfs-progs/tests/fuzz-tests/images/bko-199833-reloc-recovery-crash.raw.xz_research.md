# Research: bko-199833-reloc-recovery-crash.raw.xz

## Purpose
Binary crafted image backing bug 199833 relocation-recovery crash reproduction.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-199833-reloc-recovery-crash.raw.xz`
- Size: `23428` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ structure: `1` stream, `1` block
- Decompressed size: `134217728` bytes
- Integrity check: `xz -t` passed (`ok`)

## Surrounding Context
- Paired directly with `bko-199833-reloc-recovery-crash.txt` describing NULL dereference in relocation cleanup.
- Lives in the curated fuzz regression corpus for btrfs-progs and kernel bug backreferences.

## Dependencies
- Requires Btrfs test execution path that can mount/process raw images.

## Integration Role
- Reproduction payload for relocation-state corruption handling tests.

## Risks
- Crafted metadata can trigger kernel mount-time crash paths on vulnerable versions.

## Study Notes
- Treat as canonical payload for validating relocation recovery guards (`reloc_ctl` initialization/NULL checks).
