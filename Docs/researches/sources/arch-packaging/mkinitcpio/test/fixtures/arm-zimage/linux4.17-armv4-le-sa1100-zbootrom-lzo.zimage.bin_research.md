# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-lzo.zimage.bin`

## Purpose
This file is a binary ARM32 Linux `zImage` fixture used by `mkinitcpio` tests to validate extraction/decompression logic for ARM self-decompressing kernels, specifically a Linux 4.17 ARMv4 little-endian `zbootrom` build with `lzo` payload compression.

## Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-lzo.zimage.bin`
- Size: `201808` bytes
- Mode: `-rw-r--r--`
- Type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `a17eef434b0bfef8aae388626719707d70b66a4a1ec0178ae59014ebdf966c9b`
- Header sample (`xxd` first 64 bytes): includes repeated `0xDEADBEEF`, ARM zImage endian marker bytes, and `0x45454545` table indicator pattern expected by parser logic.

## Important Symbols / Config Encoded in Filename
- `linux4.17`: targets parser behavior against Linux kernel v4.17 format era.
- `armv4-le`: ARMv4 little-endian profile.
- `sa1100-zbootrom`: old-style zbootrom variant (non-zero `CONFIG_ZBOOT_ROM_TEXT` scenario).
- `lzo`: compression mode under test.

## Dependencies and Surrounding Context
- Primary consumer test: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test loops over all `*.zimage.bin` fixtures).
- Parser/extractor under test: `sources/arch-packaging/mkinitcpio/functions`, function `_arm_zimage_cat()`.
- Fixture set rationale: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.
- Expected decompressed payload comparator: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin`.

## Integration Role
In test execution, `decompress_cat "$zimage"` must correctly locate and decompress the embedded kernel payload from this ARM zImage layout. Output is compared byte-for-byte with canonical `image.bin`, and stderr must remain empty. This fixture contributes coverage for:
- LZO handling path for ARM zImage payload extraction.
- Linux 4.17-era GOT/pointer layout cases called out by fixture README as important edge behavior.
- `zbootrom` layout variant affecting address adjustments (`zboot_rom_text`).

## Risks / Maintenance Notes
- Binary fixtures are opaque and large; semantic drift is hard to detect without hashes and regeneration tooling.
- If `_arm_zimage_cat` heuristics change (notably `input_data_addr < 0x20000` assumptions), this file may fail even when other variants pass.
- Filename carries critical test semantics; renaming breaks implicit matrix meaning and troubleshooting clarity.
- Fixture provenance references external generation tooling (`gen-zimage`), so reproducibility depends on preserving README guidance.

## Study Notes
- `strings` output includes “Project Gutenberg ... Frankenstein”, consistent with fixture README stating payload is derived from public-domain Frankenstein text to keep legal/sizing characteristics practical.
- The `0xDEADBEEF` pattern aligns with README claims that machine code bytes were replaced to avoid bundling executable kernel code while preserving container structure.
