# Research: sources/arch-packaging/mkinitcpio/test/fixtures/uki/splash.bmp

## Purpose
Binary fixture image used by mkinitcpio tests in the `uki` fixture set; likely consumed where splash image behavior for UKI artifacts is exercised.

## Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/uki/splash.bmp`
- Size: `32830` bytes
- File type: `PC bitmap, Windows 3.x format, 512 x 512 x 1, cbSize 32830, bits offset 62`
- Permissions: `-rw-r--r--`
- Timestamp: `May 22 12:12:29 2026`
- Directory context: located beside `README.adoc` that includes explicit generation commands and required tools.

## Important Characteristics
- Resolution and bit depth from `file` output indicate a monochrome (`x1`) 512x512 BMP.
- Byte size in manifest and local metadata is consistent, supporting fixture integrity.

## Dependencies
- Regeneration dependencies inferred from sibling `README.adoc`:
  - `magick` (ImageMagick)
  - `pnmdepth` and `ppmtobmp` (netpbm)

## Integration Role
- Static test fixture under mkinitcpio test fixtures; supports deterministic test inputs for UKI/splash handling.

## Risks
- Binary fixtures are opaque in code review; accidental replacement can go unnoticed without hash/visual checks.
- Cross-platform image tooling differences can produce subtly different BMP output if regenerated.

## Study Notes
- Treat this as a golden fixture; prefer byte-preserving usage in tests.
- If regeneration is needed, use the documented pipeline in the sibling README to preserve intended pattern and format.
