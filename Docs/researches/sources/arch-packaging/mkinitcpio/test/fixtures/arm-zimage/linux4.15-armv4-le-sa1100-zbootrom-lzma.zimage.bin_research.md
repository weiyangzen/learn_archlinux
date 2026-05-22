# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-lzma.zimage.bin

## File identity
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-lzma.zimage.bin`
- Size: `152216` bytes
- Type: `Linux kernel ARM boot executable zImage (little-endian)` (`file` output)
- Readability: binary fixture; not source-readable as text.

## Purpose
- Test fixture used by mkinitcpio test suite to validate ARM zImage decompression handling (`decompress_cat ARM zImage` test).
- Specifically represents a Linux `v4.15`, `armv4`, little-endian, `sa1100 zbootrom`, `lzma`-compressed variant (encoded in filename).

## Important symbols/config signals
- Filename-encoded matrix values:
  - Kernel line: `linux4.15`
  - Architecture/profile: `armv4-le-sa1100-zbootrom`
  - Compression: `lzma`
- Binary header sample (`xxd`) shows repeated `0xDEADBEEF` pattern, matching fixture-generation provenance that machine code was replaced with garbage sentinel values.

## Dependencies
- Consumed by test logic in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test loop over `test/fixtures/arm-zimage/*.zimage.bin`).
- Paired with expected payload file: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin` (output compared via `cmp`).
- Fixture family/context documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.

## Integration role
- Acts as one item in a representative fixture matrix across kernel versions, endianness/ISA variants, and compression algorithms.
- Ensures `decompress_cat` can extract identical payload bytes from realistic ARM zImage containers without stderr noise.
- Helps prevent regressions in compression detection + extraction logic for older ARM boot formats (not just modern desktop kernels).

## Risks
- Binary fixture is opaque; accidental corruption is hard to spot without explicit checksum/size checks.
- Test may still pass for many variants even if one fixture drifts unless per-file validation is tracked carefully.
- Provenance depends on external one-time generation process; reproducibility details are in README but not encoded as machine-verifiable metadata in-repo.

## Study notes
- `README.adoc` states these zImages were generated via Linux build system + custom `objcopy` replacing machine code with `0xDEADBEEF` to avoid shipping real code and licensing issues.
- Selected subset is from a much larger generation corpus and intended to cover corner-case zImage shapes (including zbootrom and different endianness modes).
- For future auditing, useful quick checks are: `file`, `wc -c`, and small `xxd` window for sentinel pattern consistency.
