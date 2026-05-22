# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-lzma.zimage.bin

## Purpose
This file is a binary ARM32 Linux `zImage` test fixture used by `mkinitcpio` tests to validate ARM zImage payload extraction in `decompress_cat`/`_arm_zimage_cat`, specifically for a Linux 4.17, ARMv4 little-endian, `zbootrom`, LZMA-compressed variant.

## Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-lzma.zimage.bin`
- Size: `152224` bytes
- File type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `15cac032f1168c5e5bc333c0c4f17c739559fc885e805dec0ee3f8c8cc350696`
- Permissions: `-rw-r--r--`
- Mtime observed: `May 22 12:12:29 2026`

## Binary Structure Signals Observed
- Header bytes include ARM zImage markers expected by `_arm_zimage_cat`:
- `0x24` region contains `18286f01` (little-endian header indicator).
- `0x30` region contains `01020304` (CPU-endian indicator used in parser logic).
- `0x34` region contains `45454545` (table-present indicator checked by parser).
- Early code area is intentionally filled with repeating `0xDEADBEEF` patterns, matching fixture-generation notes in `test/fixtures/arm-zimage/README.adoc`.

## Important Symbols / Config Coupling
There are no source-level symbols inside this binary, but filename + byte layout couple it to parser heuristics and config dimensions:
- Kernel family dimension: `linux4.17`
- Architecture/endianness dimension: `armv4-le`
- Boot layout dimension: `sa1100-zbootrom` (non-zero `CONFIG_ZBOOT_ROM_TEXT` scenarios)
- Compression dimension: `lzma`
- Parser-side coupling in `sources/arch-packaging/mkinitcpio/functions`:
- `_arm_zimage_cat` reads fixed offsets (`0x24`, `0x30`, `0x34`, `0x38`) and derives `input_data_addr` from GOT scanning heuristic (`< 0x20000`).
- `detect_compression` and decompressor selection are used after locating `input_data`.

## Dependencies
- Consumed by test harness in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test iterates all `*.zimage.bin`).
- Compared against canonical payload `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin` via `cmp`.
- Fixture design rationale documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.

## Integration Role
This fixture represents one point in the ARM zImage compatibility matrix (version/config/compression). Its role is regression detection for zImage offset heuristics and decompression correctness under an older-kernel, ARMv4 zbootrom, LZMA scenario.

## Risks
- Heuristic sensitivity: `_arm_zimage_cat` assumes representative GOT/address patterns; parser behavior could pass on fixtures yet fail on unusual real-world kernels outside this subset.
- Fixture aging: parser logic changes (or newer kernel format edge cases) may reduce representativeness if fixture matrix is not refreshed.
- Binary opacity: content is not human-auditable beyond structural markers; integrity should be tracked by checksum in CI workflows.

## Study Notes
- The fixture corpus is intentionally synthetic and license-safe: generated zImages with executable code replaced by repeating `0xDEADBEEF` while preserving file shape relevant to parser tests.
- README indicates this subset was selected from a much larger generation run to cover compression methods and architecture/boot-layout edge cases.
