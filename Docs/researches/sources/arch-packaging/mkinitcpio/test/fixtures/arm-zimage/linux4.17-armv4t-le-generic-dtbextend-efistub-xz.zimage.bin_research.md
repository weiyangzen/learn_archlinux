# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-xz.zimage.bin

## File identity and provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-xz.zimage.bin`
- Size: `197120` bytes
- Type: `Linux kernel ARM boot executable zImage (little-endian)`
- Mode/owner context: `-rw-r--r--`, uid `501`, gid `20`
- SHA-256: `9ed627186432b3ede36df5d7e56b572806c4fcd5e7c8736d47a59c97fa046c25`
- Header/tail spot-check: starts with repeated `DE AD BE EF` pattern; trailing region is zero-padded.

## Purpose
This is a fixture artifact used by mkinitcpio tests to validate ARM zImage decompression behavior for one specific matrix point:
- kernel family: `4.17`
- arch/config flavor: `armv4t-le-generic-dtbextend-efistub`
- compression payload variant: `xz`

It is not an executable used at runtime in Arch boot flows; it is test input for parser/decompression correctness.

## Important symbols/config encoded by filename
- `linux4.17`: kernel version line targeted by fixture generation set.
- `armv4t`: ARM ISA profile variant.
- `le`: little-endian encoding.
- `generic-dtbextend-efistub`: EFI-stub/device-tree argument merge profile in the fixture matrix.
- `xz`: compressed payload profile expected to be handled by zImage decompression logic.

## Dependencies and surrounding context
- Described by fixture documentation: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.
- Consumed by test loop in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` under test `decompress_cat ARM zImage`.
- The test calls `decompress_cat` on every `*.zimage.bin` fixture and compares output with canonical payload file `test/fixtures/arm-zimage/image.bin`.

## Integration role
- Serves as one representative sample in a curated subset of ARM zImage variants across kernel versions, endianness, compression formats, and special boot configs.
- Specifically helps ensure `decompress_cat` can extract payloads from ARM zImages that match this naming/config combination.
- Test assertion contract for this file:
  - decompression must succeed,
  - output bytes must exactly match `image.bin`,
  - stderr must remain empty.

## Risks and maintenance concerns
- Binary fixture drift risk: if file is regenerated/replaced without updating expected provenance, regressions may become opaque.
- Coverage illusion risk: passing this fixture does not guarantee all ARM zImage edge cases; it represents only one matrix coordinate.
- Repository weight risk: many fixture binaries increase storage and clone cost.
- Tooling dependence risk: fixture generation depends on external process/tooling (documented in README), so reproducing exact bytes may be non-trivial.

## Study notes
- Fixture README states these zImages were generated to preserve file “shape” while avoiding bundling real kernel code/licensing issues.
- Repeated `0xDEADBEEF` bytes in this file align with the documented approach of replacing machine code with synthetic filler.
- For future investigations, this file should be analyzed together with sibling variants (`gzip/lz4/lzma/lzo`) to isolate compression-specific behavior from architecture/config behavior.
