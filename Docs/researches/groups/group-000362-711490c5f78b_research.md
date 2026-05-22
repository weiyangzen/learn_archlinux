# Group Research Trace: `group-000362-711490c5f78b`

## Scope
- Worker slot: `49`
- Group id: `group-000362-711490c5f78b`
- Manifest entries: `1`
- Source domain: `mkinitcpio` test fixture binaries (`arm-zimage`)

## Group Summary
This group contains one binary ARM zImage fixture for Linux `6.8` on `armv5` `be32` `ixp4xx` with `xz` compression. The file is part of the `mkinitcpio` fixture matrix used by BATS tests that verify `decompress_cat` behavior across architecture/endian/compression permutations by comparing decompressed output against the canonical `image.bin` payload.

## Per-File Research Docs Written
1. `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv5-be32-ixp4xx-xz.zimage.bin`  
   -> `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv5-be32-ixp4xx-xz.zimage.bin_research.md`

## Notes
- File is binary and was documented via metadata/provenance analysis (`file`, `stat`, hash, byte sampling, and fixture README/test context).
- No non-research paths were modified.
