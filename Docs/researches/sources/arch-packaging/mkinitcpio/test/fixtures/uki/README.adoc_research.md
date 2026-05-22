# Research: sources/arch-packaging/mkinitcpio/test/fixtures/uki/README.adoc

## Purpose
This fixture note documents how the `splash.bmp` test asset in the same `uki` directory was generated for mkinitcpio UKI-related tests.

## Important Symbols / Config
- Artifact name: `splash.bmp`.
- Generation pipeline:
  - `magick montage -size 256x256 xc:magenta xc:black xc:black xc:magenta -mode Concatenate ppm:-`
  - `pnmdepth 4`
  - `ppmtobmp > splash.bmp`
- Tool prerequisites explicitly listed:
  - ImageMagick (`magick`)
  - netpbm (`pnmdepth`, `ppmtobmp`)

## Dependencies
- External CLI dependencies for regeneration are outside mkinitcpio source:
  - ImageMagick package
  - netpbm package

## Integration Role
- Serves as provenance and regeneration instructions for the BMP fixture used by tests under `sources/arch-packaging/mkinitcpio/test/fixtures/uki/`.
- Helps maintain deterministic recreation of the splash image pattern for UKI/splash behavior validation.

## Risks
- Reproducibility risk if tool versions differ (ImageMagick/netpbm output characteristics can vary by version/platform).
- The commands are concise and assume those binaries are already available in PATH; onboarding friction is possible for contributors without them.

## Study Notes
- The intended image pattern is a 2x2 magenta/black quadrant montage.
- The documented netpbm conversion stage implies controlled color-depth conversion before BMP emission.
