# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv5-be32-ixp4xx-xz.zimage.bin`

## Purpose
Binary fixture used by `mkinitcpio` test coverage for ARM `zImage` decompression/parsing behavior, specifically a Linux `v6.8`, ARMv5, big-endian-32, IXP4xx profile with `xz` compression.

## File Classification
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv5-be32-ixp4xx-xz.zimage.bin`
- Size: `171344` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- SHA-256: `2197602fef159fc128fc6de93d87e42311c0803c133f15711426ba289e92b992`
- Mode/ownership: `-rw-r--r--` `uid=501` `gid=20`
- Timestamps: `mtime=2026-05-22 12:12:29 +0800`, `ctime=2026-05-22 12:12:29 +0800`

## Binary Provenance And Structure Notes
- Fixture family documentation in `test/fixtures/arm-zimage/README.adoc` states these `linux-*.zimage.bin` samples were generated via a dedicated script against Linux build outputs, then machine code was replaced with repeated `0xDEADBEEF` to avoid licensing issues and to keep focus on file shape.
- Header sample includes repeated `DE AD BE EF` and ARM zImage-like layout fields; this matches the documented “shape, not code” strategy.
- Tail sample shows what appears to be compressed-stream trailer/metadata and pointer-like offsets near file end, consistent with a packed kernel payload fixture.

## Important Symbols / Config Encoded In Filename
- `linux6.8`: kernel version axis in test matrix.
- `armv5`: architecture axis.
- `be32`: endianness axis (big-endian-32).
- `ixp4xx`: board/SoC config axis.
- `xz`: compression algorithm axis.
- `zimage.bin`: ARM zImage container fixture.

## Dependencies And Consumers
- Consumed by BATS tests in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats`.
- The test loop iterates all `test/fixtures/arm-zimage/*.zimage.bin`, runs `decompress_cat`, and validates output against canonical `test/fixtures/arm-zimage/image.bin`.
- Depends on fixture contract documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.

## Integration Role
Acts as one matrix point ensuring `mkinitcpio` test helpers correctly recognize and decompress ARM zImage payloads for BE-32 ARMv5 IXP4xx under `xz`, reducing architecture- and compression-specific regressions.

## Risks
- Binary fixture corruption or accidental regeneration drift will cause broad fixture-loop failures.
- Because content is synthetic (code replaced), it validates parser/decompression shape constraints, not runtime boot correctness.
- If upstream zImage format assumptions change, this single fixture may not expose all corner cases without matrix refresh.

## Study Notes
- This file is one representative in a curated subset; README notes a much larger generated corpus existed and was reduced for repository practicality.
- Best debugging path for failures involving this fixture:
  1. Confirm hash/integrity.
  2. Re-run affected BATS `decompress_cat` test.
  3. Compare extracted output to `image.bin`.
  4. Cross-check matrix intent in `README.adoc`.
