# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-lz4.zimage.bin

## Purpose
This file is a fixture input for mkinitcpio test coverage of ARM `zImage` decompression handling, specifically the LZ4-compressed variant for Linux 4.15 on ARMv5 BE-32 (`ixp4xx`). It is exercised by the `decompress_cat ARM zImage` test loop to validate payload extraction behavior.

## Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-lz4.zimage.bin`
- Size: `219824` bytes
- File type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- SHA-256: `6f7811ec6029d05832dc2327cdc6e950ef5f22406f46cbd32bec98b3024fffcd`
- Header sample (first 64 bytes): contains repeated `0xDEADBEEF` patterns and ARM zImage-like structural fields.

## Important Symbols / Config Signals
- Encoded dimensions are represented in filename:
- `linux4.15`: kernel version fixture family
- `armv5`: ARM architecture generation
- `be32`: big-endian BE-32 mode
- `ixp4xx`: machine/config family
- `lz4`: compression method under test
- `.zimage.bin`: ARM boot image container fixture

## Dependencies
- Consumed by test logic in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` case), which iterates over `test/fixtures/arm-zimage/*.zimage.bin`.
- Expected decompressed output is compared against sibling fixture `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin`.
- Fixture generation and rationale are documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.

## Integration Role
Within the fixture matrix, this file contributes coverage for the BE-32 + LZ4 branch of ARM zImage parsing/decompression. The test asserts that `decompress_cat` can extract the canonical payload and emit no stderr output, helping prevent regressions in compression detection and ARM image path handling.

## Risks
- Binary fixture corruption or accidental regeneration changes can silently reduce coverage fidelity if not checksum-verified.
- Filename semantics are part of human/debug context; renaming without synchronized test/documentation updates can make failure triage harder.
- Because this is synthetic/garbled code content (intentional), it validates file-shape logic rather than executable correctness; edge cases outside represented matrix members may still exist.

## Study Notes
- `README.adoc` states these fixtures were generated with Linux build tooling plus custom `objcopy` replacement of machine code with `0xDEADBEEF`, primarily for licensing safety and to keep only structurally relevant bytes.
- The same README indicates the checked-in set is a representative subset across kernel versions, compression methods, endianness modes, and selected ARM boot configurations.
