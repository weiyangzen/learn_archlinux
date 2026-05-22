# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lzo.zimage.bin

## Purpose
Binary ARM zImage fixture used by mkinitcpio test coverage for `decompress_cat`/`_arm_zimage_cat` logic. This sample specifically represents a Linux 4.17, ARMv7, BE-8, generic, LZO-compressed zImage shape.

## Provenance & Metadata
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lzo.zimage.bin`
- Type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- Size: `201808` bytes
- SHA-256: `208e00e6d6bdca07cec38f99df5a5dcd899c313d2910a98065bdecae700e9da3`
- SHA-1: `9a736261bcc7f7001cd37c2937b84bb333047410`
- Header sample (`xxd -l 128`): repeated `0xDEADBEEF` pattern, with zImage-identifying bytes around offset `0x24` and endianness markers consistent with big-endian fixture behavior.

## Important Symbols / Config Signals Embedded in Filename
- `linux4.17`: kernel line selected for parser-heuristic coverage (README notes this series has tricky early GOT values vs some other versions).
- `armv7`: ARM32 target profile.
- `be8`: ARM BE-8 endianness mode.
- `generic`: non-zbootrom/non-efistub generic config variant.
- `lzo`: compressed payload variant expected to require LZO decompression handling.

## Dependencies
- Test harness: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test iterates all `*.zimage.bin` fixtures).
- Runtime parser/decompressor: `sources/arch-packaging/mkinitcpio/functions` via `decompress_cat` -> `_arm_zimage_cat` -> recursive `decompress_cat` on extracted payload region.
- External tool dependency during tests: `lzop` must be available for LZO streams.
- Golden payload comparator: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin`.

## Integration Role
This file is part of a fixture matrix validating that mkinitcpio can locate ARM zImage compressed payloads despite header/endianness/config variation. In CI/tests, successful processing means:
1. payload is extracted and decompressed from this fixture;
2. output byte-for-byte matches `image.bin`;
3. no stderr noise is produced.

## Risks
- Heuristic sensitivity: `_arm_zimage_cat` relies on GOT scanning and `<0x20000` assumptions; fixture regressions can hide or expose parser edge cases.
- Toolchain/environment drift: missing `lzop` causes LZO path failures unrelated to parser correctness.
- Binary fixture mutability: any silent replacement/corruption changes test semantics; hashes should be checked when auditing failures.

## Study Notes
- Fixture directory README explains binaries were generated to preserve structural realism while replacing code bytes with `0xDEADBEEF` to avoid licensing/security concerns.
- This file contributes specifically to BE-8 + LZO coverage in the representative subset used by mkinitcpio tests.
