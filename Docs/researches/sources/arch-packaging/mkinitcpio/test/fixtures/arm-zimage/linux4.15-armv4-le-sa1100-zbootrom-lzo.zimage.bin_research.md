# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-lzo.zimage.bin

## File Identity
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-lzo.zimage.bin`
- Type: Linux kernel ARM boot executable `zImage` (little-endian)
- Size: `201712` bytes
- SHA-256: `23ec674e6209b22f90fe94fc6d4b12ef393a7d738f05560c762f01f54e723ce4`
- Readability: Binary fixture (non-text source); analyzed via metadata and fixture documentation context.

## Purpose
This file is a test fixture used by mkinitcpio ARM zImage parsing tests. It represents a Linux `v4.15` ARM `zbootrom` little-endian image using `lzo` compression, included as part of a representative matrix of kernel/version/endianness/compression combinations.

## Important Symbols / Config Signals
- Encoded by filename:
- `linux4.15`: baseline supported kernel generation in fixture set.
- `armv4`: old ARM generation profile.
- `le`: little-endian variant.
- `sa1100-zbootrom`: StrongARM/boot ROM style build class.
- `lzo`: compression algorithm variant under test.
- From local fixture README context (applies to `linux-*.zimage.bin` set): generated with a dedicated script across kernel configs; machine code replaced with repeated `0xDEADBEEF` patterns to prevent code redistribution concerns while preserving file structure for parser behavior tests.

## Dependencies
- Consumed by mkinitcpio test code in the ARM zImage fixture suite (`test/fixtures/arm-zimage/*`).
- Coupled with fixture-generation assumptions documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.
- Implicit dependency on parser behavior in `functions:_arm_zimage_cat()` (referenced by README) and test harnesses that iterate over this fixture matrix.

## Integration Role
- Acts as one concrete data point in cross-product coverage:
  - kernel version axis (`v4.15`)
  - compression axis (`lzo`)
  - architecture/endianness/boot-mode axis (`armv4`, `le`, `zbootrom`)
- Enables regression detection for binary-shape parsing logic without shipping full real kernel code.

## Risks
- Fixture drift risk: if parser logic evolves with newer kernel layout quirks, this older fixture may not expose new edge cases.
- Naming-contract risk: tests may rely on filename semantics; renaming can silently reduce coverage.
- Binary opacity risk: accidental corruption is hard to eyeball; integrity checks (hash/size) are important.

## Study Notes
- Nearby directory contains many sibling fixtures spanning `v4.15`, `v4.17`, and `v6.8` with gzip/lz4/lzma/lzo/xz and multiple endian/thumb/boot configurations, indicating deliberate matrix-style coverage.
- This specific file size (`201712`) is identical to some other `lzo` variants, so test assertions should not depend on uniqueness of file size alone.
