# Folder Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 107
- Recursive files: 107
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`

- Status: `OK`
- This fixture README documents how ARM `zImage` test artifacts in mkinitcpio were generated and why they are safe to ship in-repo. It explains test constraints in `functions:_arm_zimage_cat()` and justifies synthetic p...
- - `functions:_arm_zimage_cat()`: referenced as the consumer imposing a minimum compressed image size (`>= 128 KiB`).

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-gzip.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by mkinitcpio tests to validate ARM zImage handling/parsing behavior for a specific matrix point: Linux 4.15, ARMv4, little-endian, SA1100/zbootrom profile, gzip-compressed payload.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-gzip.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-lz4.zimage.bin`

- Status: `OK`
- This file is a binary fixture for `mkinitcpio` tests under `test/fixtures/arm-zimage`. Its filename encodes the scenario (`linux4.15`, `armv4`, little-endian, `sa1100`, `zbootrom`, `lz4`) and suggests it is used as de...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-lz4.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-lzma.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-lzma.zimage.bin`
- - Size: `152216` bytes

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-lzo.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-lzo.zimage.bin`
- - Type: Linux kernel ARM boot executable `zImage` (little-endian)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-xz.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-xz.zimage.bin`
- - Type: binary (`Linux kernel ARM boot executable zImage (little-endian)` from `file`)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-gzip.zimage.bin`

- Status: `OK`
- Binary test fixture used by mkinitcpio tests to validate ARM32 `zImage` payload extraction in `decompress_cat`/`_arm_zimage_cat`, specifically for a gzip-compressed kernel payload with an ARMv4t little-endian generic...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-gzip.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-lz4.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-lz4.zimage.bin`
- - Type: Linux kernel ARM boot executable zImage (little-endian) (`file`)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-lzma.zimage.bin`

- Status: `OK`
- Binary ARM `zImage` fixture used by mkinitcpio test coverage for `decompress_cat` handling of ARM kernels. This specific sample represents a Linux 4.15, ARMv4t little-endian, `dtbextend` + `efistub` build compressed w...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-lzma.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-lzo.zimage.bin`

- Status: `OK`
- This file is a binary ARM Linux `zImage` fixture used by mkinitcpio tests to validate `decompress_cat` behavior on real-world ARM zImage layouts and LZO-compressed payload handling.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-lzo.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-xz.zimage.bin`

- Status: `OK`
- Binary ARM zImage test fixture used by mkinitcpio tests to validate ARM zImage payload extraction for the `xz` compression variant in a `linux4.15` / `armv4t` / `le` / `generic` / `dtbextend` / `efistub` build profile.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-xz.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-gzip.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-gzip.zimage.bin`
- - Size: `186888` bytes

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-lz4.zimage.bin`

- Status: `OK`
- This file is a fixture input for mkinitcpio test coverage of ARM `zImage` decompression handling, specifically the LZ4-compressed variant for Linux 4.15 on ARMv5 BE-32 (`ixp4xx`). It is exercised by the `decompress_ca...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-lz4.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-lzma.zimage.bin`

- Status: `OK`
- Binary fixture used by `mkinitcpio` ARM zImage tests to validate parser/extractor behavior against a real-shaped ARM kernel `zImage` in the `v4.15 + ARMv5 + BE-32 + ixp4xx + lzma` variant.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-lzma.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-lzo.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-lzo.zimage.bin`
- - Type: Linux kernel ARM boot executable zImage (big-endian) (`file` output)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-xz.zimage.bin`

- Status: `OK`
- Binary fixture used by mkinitcpio tests to validate ARM `zImage` decompression logic for an XZ-compressed kernel payload variant (`linux 4.15`, `armv5`, `BE-32`, `ixp4xx`). It is part of the representative matrix cons...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-xz.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-gzip.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by mkinitcpio tests to validate `decompress_cat` handling of real-world ARM `zImage` wrapping and gzip-compressed payload extraction.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-gzip.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-lz4.zimage.bin`

- Status: `OK`
- Binary ARM zImage test fixture used by mkinitcpio test suite to validate ARM32 zImage extraction behavior in `decompress_cat`/`_arm_zimage_cat` for a big-endian ARMv7 (`be8`) kernel variant tagged as `lz4` in its file...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-lz4.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-lzma.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by `mkinitcpio` test coverage for `decompress_cat` on ARM kernel images, specifically the Linux 4.15 / ARMv7 / BE-8 / LZMA variant.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-lzma.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-lzo.zimage.bin`

- Status: `OK`
- This file is a test fixture binary used by `mkinitcpio` ARM zImage parsing tests. It represents a Linux kernel ARM zImage variant (`v4.15`, `armv7`, `BE-8`, `generic`, `lzo`) so test logic can validate header/layout d...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-lzo.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-gzip.zimage.bin`

- Status: `OK`
- This file is a binary ARM32 Linux `zImage` fixture used by mkinitcpio tests to validate ARM zImage detection and decompression logic, specifically the BE-8 + Thumb2 + gzip variant for Linux 4.15.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-gzip.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-lz4.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-lz4.zimage.bin`
- - Type (`file`): Linux kernel ARM boot executable zImage (big-endian)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-lzma.zimage.bin`

- Status: `OK`
- - Type: binary fixture (not human-readable source)
- - `file(1)`: Linux kernel ARM boot executable zImage (big-endian)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-lzo.zimage.bin`

- Status: `OK`
- Binary ARM Linux zImage fixture used by mkinitcpio test coverage for `decompress_cat` on ARM zImage inputs. This specific sample represents Linux 4.15, ARMv7, BE-8 endianness, Thumb-2 build mode, with LZO-compressed p...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-lzo.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-xz.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-xz.zimage.bin`
- - Size: `154320` bytes

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-xz.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by mkinitcpio test coverage for ARM `decompress_cat` and zImage payload extraction paths. This specific sample represents Linux 4.15, ARMv7 BE8, generic config, XZ-compressed payload var...
- - Filename-encoded test dimensions:

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-gzip.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by mkinitcpio tests to validate ARM32 zImage payload extraction (`decompress_cat` -> `_arm_zimage_cat`) for a Linux 4.15, ARMv7, little-endian, generic, gzip-compressed shape.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-gzip.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-lz4.zimage.bin`

- Status: `OK`
- Binary test fixture for mkinitcpio ARM zImage parsing tests. It represents a Linux v4.15 ARMv7 little-endian generic `zImage` using LZ4 compression, used to validate file-shape parsing logic rather than executable beh...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-lz4.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-lzma.zimage.bin`

- Status: `OK`
- This file is a binary test fixture for `mkinitcpio` ARM zImage parsing/decompression logic. It represents a Linux 4.15, ARMv7, little-endian, generic build with an LZMA-compressed payload, used by tests to validate `d...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-lzma.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-lzo.zimage.bin`

- Status: `OK`
- This file is a binary fixture used by `mkinitcpio` tests to validate ARM `zImage` handling, specifically an ARMv7 little-endian generic kernel image with LZO compression characteristics in the filename (`linux4.15-......
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-lzo.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-thumb2-gzip.zimage.bin`

- Status: `OK`
- Binary ARM Linux `zImage` fixture used by mkinitcpio tests to validate `decompress_cat`/`_zboot_cat` behavior against real zImage container shape while avoiding shipping executable kernel code.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-thumb2-gzip.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-thumb2-lz4.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-thumb2-lz4.zimage.bin`
- - Size: `209752` bytes

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-thumb2-lzma.zimage.bin`

- Status: `OK`
- Binary fixture used by mkinitcpio ARM zImage tests to validate parsing/concatenation logic on a realistic Linux ARM zImage container. This specific sample represents a Linux 4.15, ARMv7, little-endian, Thumb2 build wi...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-thumb2-lzma.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-thumb2-lzo.zimage.bin`

- Status: `OK`
- Binary ARM32 Linux `zImage` test fixture used by mkinitcpio tests to validate `decompress_cat` handling for ARM zImage payload extraction, specifically for an ARMv7 little-endian Thumb2 build with LZO compression.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-thumb2-lzo.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-thumb2-xz.zimage.bin`

- Status: `OK`
- Binary fixture for `mkinitcpio` test coverage of ARM `zImage` extraction/parsing in the `linux4.15 + armv7 + little-endian + thumb2 + xz` variant.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-thumb2-xz.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-xz.zimage.bin`

- Status: `OK`
- Binary ARM zImage test fixture used by mkinitcpio tests to validate ARM zImage decompression handling for the `linux4.15-armv7-le-generic` + `xz` combination.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-xz.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-gzip.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by `mkinitcpio` tests to validate ARM32 self-decompressing kernel extraction for the `zbootrom`/ARMv4 little-endian path with `gzip` payload compression characteristics.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-gzip.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-lz4.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by `mkinitcpio` tests to validate ARM self-decompressing kernel handling, specifically the `v4.17 + ARMv4 + little-endian + sa1100 zbootrom + lz4` variant.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-lz4.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-lzma.zimage.bin`

- Status: `OK`
- This file is a binary ARM32 Linux `zImage` test fixture used by `mkinitcpio` tests to validate ARM zImage payload extraction in `decompress_cat`/`_arm_zimage_cat`, specifically for a Linux 4.17, ARMv4 little-endian, `...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-lzma.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-lzo.zimage.bin`

- Status: `OK`
- This file is a binary ARM32 Linux `zImage` fixture used by `mkinitcpio` tests to validate extraction/decompression logic for ARM self-decompressing kernels, specifically a Linux 4.17 ARMv4 little-endian `zbootrom` bui...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-lzo.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-xz.zimage.bin`

- Status: `OK`
- Binary ARM `zImage` fixture used by mkinitcpio tests to validate ARM zImage decompression/extraction behavior for the `xz`-compressed kernel payload variant in a specific configuration matrix point (`linux4.17`, `armv...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-xz.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-gzip.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-gzip.zimage.bin`
- - Type: `Linux kernel ARM boot executable zImage (little-endian)` (from `file`)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-lz4.zimage.bin`

- Status: `OK`
- This file is a binary ARM32 `zImage` fixture used by mkinitcpio tests to validate that `decompress_cat` and `_arm_zimage_cat` can locate and decompress embedded payload data from self-decompressing ARM kernels. In the...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-lz4.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-lzma.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-lzma.zimage.bin`
- - Type: Linux kernel ARM boot executable zImage (little-endian) (`file` output)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-lzo.zimage.bin`

- Status: `OK`
- Binary test fixture for `mkinitcpio` ARM zImage-related tests. The filename indicates it models a Linux 4.17 ARMv4T little-endian generic image variant used to exercise parser/inspection behavior across DTB extension...
- - Fixture name: `linux4.17-armv4t-le-generic-dtbextend-efistub-lzo.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-xz.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-xz.zimage.bin`
- - Size: `197120` bytes

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-gzip.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by mkinitcpio tests that validate `decompress_cat` behavior on ARM-wrapped kernels. This variant represents `linux4.17` + `armv5` + `BE-32` + `ixp4xx` + `gzip` in the fixture matrix.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-gzip.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lz4.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lz4.zimage.bin`
- - Type: Linux kernel ARM boot executable zImage (big-endian) (`file` output)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lzma.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lzma.zimage.bin`
- - Size: `151808` bytes

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lzo.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lzo.zimage.bin`
- - Type: Linux kernel ARM boot executable zImage (big-endian) (`file`)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-xz.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-xz.zimage.bin`
- - Type: binary test fixture (`file` reports: Linux kernel ARM boot executable zImage, big-endian)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-gzip.zimage.bin`

- Status: `OK`
- Binary fixture used by mkinitcpio test coverage for ARM zImage parsing/extraction paths. This file is part of the `linux-*.zimage.bin` matrix intended to validate shape/metadata handling across kernel versions, archit...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-gzip.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lz4.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by mkinitcpio tests to validate `decompress_cat` / `_arm_zimage_cat` handling for ARM32 self-decompressing kernels. This specific sample represents a Linux 4.17, ARMv7, BE-8, generic bui...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lz4.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lzma.zimage.bin`

- Status: `OK`
- Binary test fixture used by mkinitcpio ARM zImage decompression tests. It represents a Linux 4.17 ARMv7 BE-8 zImage variant with LZMA-compressed payload characteristics, validating that `decompress_cat` can correctly...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lzma.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lzo.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by mkinitcpio test coverage for `decompress_cat`/`_arm_zimage_cat` logic. This sample specifically represents a Linux 4.17, ARMv7, BE-8, generic, LZO-compressed zImage shape.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lzo.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-gzip.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-gzip.zimage.bin`
- - Size: `182992` bytes

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-lz4.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by `mkinitcpio` test coverage for `_arm_zimage_cat` and `decompress_cat` behavior on BE-8 + Thumb2 + LZ4 kernel-image layouts. It validates that parser heuristics can locate and decompre...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-lz4.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-lzma.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by mkinitcpio tests to validate ARM-specific payload location heuristics and decompression flow in `decompress_cat`. This sample covers a Linux 4.17, ARMv7, BE-8, Thumb2, LZMA-compressed...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-lzma.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-lzo.zimage.bin`

- Status: `OK`
- This file is a binary ARM Linux `zImage` fixture used by `mkinitcpio` tests (specifically the ARM zImage parsing/catenation logic). It represents a Linux 4.17, ARMv7, big-endian BE-8, Thumb-2, LZO-compressed variant i...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-lzo.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-xz.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by mkinitcpio tests to validate `decompress_cat` handling of real-world ARM zImage container structure with an XZ-compressed payload. This specific sample targets the Linux 4.17, ARMv7,...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-xz.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-xz.zimage.bin`

- Status: `OK`
- This file is a binary ARM zImage test fixture used by mkinitcpio test coverage for `decompress_cat` on ARM `zImage` payloads. It represents a Linux `v4.17`, `armv7`, `BE-8`, `generic`, `xz`-compressed variant in the f...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-xz.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-gzip.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-gzip.zimage.bin`
- - Size: `186800` bytes

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-lz4.zimage.bin`

- Status: `OK`
- Binary ARM `zImage` fixture used by mkinitcpio tests to validate `decompress_cat`/`_zboot_cat` handling of ARM zboot payloads compressed with LZ4 for a Linux 4.17 ARMv7 little-endian layout.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-lz4.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-lzma.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by mkinitcpio tests to validate `decompress_cat` and ARM zImage parsing paths (specifically ARMv7 little-endian + LZMA compressed payload handling).
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-lzma.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-lzo.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-lzo.zimage.bin`
- - Type: Linux kernel ARM boot executable zImage (little-endian) (`file` output)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-thumb2-gzip.zimage.bin`

- Status: `OK`
- Binary ARM32 `zImage` fixture used by mkinitcpio tests to validate ARM `zImage` extraction logic in `decompress_cat`/`_arm_zimage_cat`, specifically for a Linux 4.17 little-endian + thumb2 + gzip variant.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-thumb2-gzip.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-thumb2-lz4.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by `mkinitcpio` tests to validate ARM32 zImage extraction logic in `decompress_cat`/`_arm_zimage_cat`, specifically a Linux 4.17, ARMv7 little-endian, Thumb2, LZ4-compressed variant.
- - File is binary and not suitable for full line-by-line textual review.

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-thumb2-lzma.zimage.bin`

- Status: `OK`
- This is a binary ARM Linux `zImage` fixture used by `mkinitcpio` test coverage for ARM zImage parsing/patching behavior, specifically for a Linux `4.17` build targeting `armv7`, little-endian, `thumb2`, with `lzma` co...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-thumb2-lzma.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-thumb2-lzo.zimage.bin`

- Status: `OK`
- This file is a binary test fixture used by mkinitcpio test coverage for ARM32 `zImage` handling, specifically for a Linux 4.17 ARMv7 little-endian thumb2 build using LZO payload compression. It is consumed by the `dec...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-thumb2-lzo.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-thumb2-xz.zimage.bin`

- Status: `OK`
- This file is a binary test fixture used by the `mkinitcpio` test suite, specifically in the `arm-zimage` fixture set. It provides a stable ARM kernel image artifact (`zImage`) for parser/extraction/validation paths th...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-thumb2-xz.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-xz.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-xz.zimage.bin`
- - Size: `158680` bytes

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4-le-sa1100-zbootrom-gzip.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4-le-sa1100-zbootrom-gzip.zimage.bin`
- - Type: Linux kernel ARM boot executable `zImage` (little-endian)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4-le-sa1100-zbootrom-lz4.zimage.bin`

- Status: `OK`
- Binary ARM Linux zImage fixture used by `mkinitcpio` tests to validate zImage detection/decompression paths, specifically an LZ4-compressed `zbootrom` variant for ARMv4 little-endian SA1100.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4-le-sa1100-zbootrom-lz4.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4-le-sa1100-zbootrom-lzma.zimage.bin`

- Status: `OK`
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4-le-sa1100-zbootrom-lzma.zimage.bin`
- - Type: Linux kernel ARM boot executable zImage (little-endian) (from `file`)

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4-le-sa1100-zbootrom-lzo.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by mkinitcpio test coverage for ARM `zImage` parsing/decompression behavior. This file represents a Linux `v6.8` `armv4` little-endian `sa1100` `zbootrom` build variant with `lzo` compre...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4-le-sa1100-zbootrom-lzo.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4-le-sa1100-zbootrom-xz.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by mkinitcpio test coverage for ARM zImage decompression behavior. This specific sample represents a Linux 6.8-era, ARMv4 little-endian, `sa1100` `zbootrom` build compressed with `xz`.
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4-le-sa1100-zbootrom-xz.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4t-le-generic-dtbextend-efistub-gzip.zimage.bin`

- Status: `OK`
- Binary test fixture used by mkinitcpio test suite to validate ARM `zImage` extraction logic in `decompress_cat` / `_arm_zimage_cat` paths for a Linux 6.8, ARMv4t, little-endian, generic+DTB-extend+EFI-stub shape with...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4t-le-generic-dtbextend-efistub-gzip.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4t-le-generic-dtbextend-efistub-lz4.zimage.bin`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4t-le-generic-dtbextend-efistub-lz4.zimage.bin`

### `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4t-le-generic-dtbextend-efistub-lzma.zimage.bin`

- Status: `OK`
- Binary ARM zImage fixture used by mkinitcpio test coverage for `decompress_cat` behavior on ARM kernel image formats. This specific fixture represents a Linux 6.8, ARMv4t, little-endian, generic, DTB-extended, EFI-stu...
- - Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4t-le-generic-dtbextend-efistub-lzma.zimage.bin`

- ... 27 more direct files omitted from this compact folder note.

## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
