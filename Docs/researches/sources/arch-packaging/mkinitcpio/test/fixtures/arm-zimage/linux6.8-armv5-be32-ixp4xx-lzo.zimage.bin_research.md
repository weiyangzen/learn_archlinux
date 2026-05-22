# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv5-be32-ixp4xx-lzo.zimage.bin

## Purpose
Binary ARM zImage fixture used by mkinitcpio tests to validate `decompress_cat`/`_arm_zimage_cat` behavior for Linux 6.8, ARMv5 BE-32, IXP4xx profile, with LZO-compressed payload extraction.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv5-be32-ixp4xx-lzo.zimage.bin`
- Size: `214352` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- SHA-256: `9e81812280328f488fc4f13bb8e7af918095f644a01c9db873b6b833305a0361`
- Header bytes (offset `0x00..0x3f`) show repeated `DE AD BE EF` fill and ARM zImage markers.

## Important Symbols / Config Signals Encoded in Fixture
- Naming schema encodes test dimensions:
- `linux6.8`: kernel version cohort
- `armv5-be32-ixp4xx`: architecture/endianness/platform variant
- `lzo`: compressed payload format expected by parser pipeline
- Observed ARM zImage fields relevant to parser logic:
- `hdr_endian_indicator=016f2818` (big-endian header)
- `cpu_endian_indicator=04030201` (big-endian CPU endian marker)
- `have_table_indicator=45454545` (magic table present; compatible with parser’s v4.15+ assumption)
- `zboot_rom_text=0`
- `magic_table_addr=18632`
- `piggy_size_addr=214299`

## Dependencies
- Runtime test dependencies:
- `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test loops over `*.zimage.bin` fixtures)
- `sources/arch-packaging/mkinitcpio/functions` (`_arm_zimage_cat`, compression dispatch, offset heuristics)
- Companion fixture payload:
- `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin` (expected decompressed output for comparison)
- Fixture generation/provenance context:
- `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc` (documents generation strategy and subset selection)

## Integration Role
This fixture participates in a matrix-style regression suite that exercises ARM zImage extraction across kernel versions, endianness modes, and compression schemes. During tests, `decompress_cat` extracts payload data from this file and the result is compared byte-for-byte against `image.bin`; stderr is expected to remain empty. Its role is to prove parser correctness for a BE-32 + LZO branch that could otherwise regress silently.

## Risks
- Parser heuristic coupling: `_arm_zimage_cat` relies on GOT scanning and a `<0x20000` threshold; future kernel layout shifts could invalidate assumptions.
- Fixture drift risk: if parser evolves but fixture set is not refreshed, coverage may miss new edge cases.
- Binary opacity: content is non-text and not reviewable line-by-line; integrity should be guarded with checksums.
- Platform tooling differences: endian-sensitive extraction logic depends on coreutils behavior (`od`, `tail`, `head`, decompressor utilities).

## Study Notes
- Fixture directory includes a broad representative matrix (kernel 4.15/4.17/6.8; gzip/lz4/lzma/lzo/xz; LE/BE/BE-8; thumb2; zbootrom; dtb/efistub variations).
- README states binaries were generated from Linux builds then machine code replaced with repeated `0xDEADBEEF`, preserving file shape while reducing licensing risk.
- This specific file is one of the Linux 6.8 IXP4xx big-endian LZO cases, directly targeting a non-default endianness path in `_arm_zimage_cat`.
