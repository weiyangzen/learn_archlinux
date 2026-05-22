# Research: sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk1.raw.xz

## Purpose
This artifact is a compressed raw disk image fixture used by btrfs-progs misc test 034-metadata-uuid. It likely provides a deterministic filesystem state to validate metadata UUID-related behavior without generating the image at runtime.

## Important Symbols / Config
- Artifact kind: *.raw.xz (XZ-compressed raw block image)
- Test scope context: tests/misc-tests/034-metadata-uuid
- Source path: sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk1.raw.xz
- Size: 78336 bytes
- Modified time: May 22 12:21:01 2026
- SHA-256: 265a3b6483d35e566dba3f3e77ad2cdb7e81cdec92d9a43bdfa9615f6728be99

## Dependencies
- Consumed by the btrfs-progs test harness and test scripts under the same misc-test directory.
- Requires local tooling to unpack or inspect during debugging: xz/unxz, loopback image inspection tools, and btrfs userspace tooling.
- Depends on stable binary fixture semantics; content drift changes expected test behavior.

## Integration Role
- Serves as a fixed-input provenance artifact for metadata UUID test cases.
- Enables reproducible regression checks for on-disk metadata handling across btrfs-progs changes.
- Works as a peer fixture with other disk*.raw.xz files in the same test case, likely modeling different preconditions or transformation stages.

## Binary Metadata / Provenance
- File type (file): XZ compressed data, checksum CRC64
- XZ listing:

sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk1.raw.xz (1/1)
  Streams:           1
  Blocks:            1
  Compressed size:   76.5 KiB (78336 B)
  Uncompressed size: 500.0 MiB (524288000 B)
  Ratio:             0.000
  Check:             CRC64
  Stream Padding:    0 B
  Streams:
    Stream    Blocks      CompOffset    UncompOffset        CompSize      UncompSize  Ratio  Check      Padding
         1         1               0               0           78336       524288000  0.000  CRC64            0
  Blocks:
    Stream     Block      CompOffset    UncompOffset       TotalSize      UncompSize  Ratio  Check
         1         1              12               0           78296       524288000  0.000  CRC64

- Surrounding context:
  - Directory contains three sibling fixtures (disk1.raw.xz, disk2.raw.xz, disk3.raw.xz) with close byte sizes, suggesting variant snapshots for the same scenario.
  - Placement inside 034-metadata-uuid indicates direct linkage to metadata UUID test coverage.

## Risks
- Binary fixtures are opaque in review; accidental corruption or replacement may not be obvious without hash checks.
- Compression format or toolchain differences can affect reproducibility if fixtures are regenerated inconsistently.
- If tests assume exact on-disk offsets or UUID layout, even minor content drift can invalidate assertions.

## Study Notes
- Treat this file as authoritative test data, not generated cache.
- For deep analysis, decompress and mount or read only in isolated loopback environments.
- When modifying related tests, update fixture provenance (hashes and regeneration method) to keep future audits traceable.
