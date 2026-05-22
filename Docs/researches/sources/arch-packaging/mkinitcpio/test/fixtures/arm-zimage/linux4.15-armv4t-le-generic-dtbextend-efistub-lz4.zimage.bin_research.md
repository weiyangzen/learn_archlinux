# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-lz4.zimage.bin

## File classification
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-lz4.zimage.bin`
- Type: Linux kernel ARM boot executable zImage (little-endian) (`file`)
- Size: 258560 bytes
- Mode: `-rw-r--r--`
- SHA-256: `ea4938ff2352d7ec42a07fea8f47988c3079430e873a470eeeb7cdc767685da4`
- Last modified: 2026-05-22 12:12:29 +0800

## Purpose
- Binary test fixture used by mkinitcpio tests to validate `decompress_cat` handling of ARM32 self-decompressing zImage files.
- This specific sample represents: Linux 4.15, ARMv4t, little-endian, generic config, device-tree arg merge (`dtbextend`), EFI stub, LZ4-compressed payload.

## Important symbols/config signals (observable)
- Header bytes include ARM zImage markers expected by `_arm_zimage_cat()` logic:
- `0x18286f01` little-endian header indicator (`18 28 6f 01` at offset 0x24).
- `0x01020304` CPU endianness indicator (`01 02 03 04` at offset 0x30).
- `0x45454545` magic table presence marker (`45 45 45 45` at offset 0x34), required for v4.15+ handling.
- Early file content contains repeated `0xDEADBEEF` blocks, consistent with fixture-generation hardening described in `test/fixtures/arm-zimage/README.adoc`.

## Dependencies and surrounding context
- Directly consumed by test loop in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`@test "decompress_cat ARM zImage"`), which iterates all `*.zimage.bin` fixtures and compares decompressed output to `test/fixtures/arm-zimage/image.bin`.
- Parsed by `sources/arch-packaging/mkinitcpio/functions` via:
- `decompress_cat()` compression dispatch (`ARM zImage` branch).
- `_arm_zimage_cat()` ARM zImage parser/heuristics (header parsing, GOT scan, payload slice extraction, recursive decompression).
- Fixture family provenance documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc` (generated with kernel build matrix, sanitized code regions, representative subset selection).

## Integration role
- Serves as one matrix point in ARM zImage compatibility coverage, specifically stressing ARMv4t + efistub + dtb arg-merge cases noted in fixture README as high `input_data_addr` scenarios.
- Helps guard against regressions in mkinitcpio’s architecture-agnostic kernel decompression path when input is an ARM self-extracting wrapper instead of plain compressed stream.

## Risks
- Binary fixture is opaque source control payload; accidental replacement or corruption is difficult to detect without hash checks.
- Test assumptions rely on `_arm_zimage_cat()` heuristics (notably `<0x20000` GOT-derived `input_data_addr` threshold); future kernel layout drift could make this sample insufficient alone.
- Filename embeds semantic expectations (kernel version/config/compression); mismatched content under same name would silently reduce matrix fidelity.

## Study notes
- `strings` output exposes Project Gutenberg Frankenstein text fragments, aligning with repository note that `image.bin` payload is reused public-domain text to avoid licensing issues.
- The fixture is intentionally not executable code test data; it is structural data for parser behavior validation.
