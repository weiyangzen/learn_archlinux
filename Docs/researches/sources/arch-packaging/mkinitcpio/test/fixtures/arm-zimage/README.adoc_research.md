# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`

## Purpose
This fixture README documents how ARM `zImage` test artifacts in mkinitcpio were generated and why they are safe to ship in-repo. It explains test constraints in `functions:_arm_zimage_cat()` and justifies synthetic payload construction instead of bundling real kernel code.

## Important Symbols / Config / Data Points
- `functions:_arm_zimage_cat()`: referenced as the consumer imposing a minimum compressed image size (`>= 128 KiB`).
- `image.bin`: described as a public-domain payload source (Mary Shelley's *Frankenstein* from Project Gutenberg) chosen to satisfy size/compression requirements.
- `linux-*.zimage.bin`: generated ARM zImage fixtures.
- `gen-zimage` script: external generator used with multiple kernel versions/configurations.
- Repeated `0xDEADBEEF`: custom `objcopy` output pattern replacing machine code.
- Kernel versions called out for coverage:
  - `v4.15` (first supported)
  - `v6.8` (most recent at authoring time)
  - `v4.17` (edge behavior: multiple early GOT values `< 0x20000`, except lz4)
- Compression matrix: `gzip`, `lz4`, `lzma`, `lzo`, `xz`.
- Config coverage dimensions:
  - `zbootrom` / `CONFIG_ZBOOT_ROM_TEXT != 0`
  - Endianness variants: LE, BE-32, BE-8
  - thumb2 present/absent in relevant LE/BE-8 builds
  - ARMv4t efistub/device-tree arg merge case with large `input_data_addr`

## Dependencies
- Upstream Linux kernel build system (multiple versions/configs).
- External helper: `https://gitlab.archlinux.org/lukeshu/gen-zimage`.
- GNU binutils tooling behavior (`objcopy`) customized during artifact generation.
- Test logic in mkinitcpio that parses ARM zImage structure.

## Integration Role
- Provides provenance and trust model for committed binary fixtures under `test/fixtures/arm-zimage`.
- Defines why these files are representative enough for parser/format tests while avoiding code licensing concerns.
- Documents sample-reduction strategy (subset committed from ~44.6k generated/tested files).

## Risks
- Fixture-generation workflow references external tooling and historical kernel versions; reproducibility depends on tool/script availability and unchanged behavior.
- “Representative subset” selection is manual and may miss future parser regressions tied to unrepresented variants.
- README references are normative for fixture intent; drift between docs and actual fixtures could weaken confidence if not periodically revalidated.

## Study Notes
- This is not only usage documentation; it is a security/legal rationale for including binary-like kernel artifacts.
- The `0xDEADBEEF` replacement strategy indicates tests focus on zImage container/layout semantics rather than executable content.
- The matrix dimensions imply parser edge cases around compression type, endianness, GOT layout, and address bounds.
