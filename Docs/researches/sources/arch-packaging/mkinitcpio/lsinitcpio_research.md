# Research: sources/arch-packaging/mkinitcpio/lsinitcpio

## Purpose
Inspection/extraction tool for initramfs and UKI images.

## Important symbols/config
- Actions: list (`-l` default), analyze (`-a`), show config (`-c`), extract (`-x`).
- Image intelligence:
  - Detects UKI via `MZ` header and unpacks sections with `objcopy`.
  - Detects early CPIO and computes main archive offset.
  - Detects compression via shared `functions` helper.
- Analyze mode reports image metadata, compression ratio/time, included modules/binaries, and hook run order from embedded `/config`.
- Uses `bsdcpio`/`bsdtar` pipelines and shared logging helpers.

## Dependencies
- Sources `_d_library/functions`; requires `objcopy`, `bsdtar`, `bsdcpio`, standard Unix tools.

## Integration role
- Main post-build observability and debugging utility for generated images/UKIs.

## Risks
- Heuristic early-image offset parsing can break on unusual archive layouts.
- Toolchain dependency mismatch (objcopy/cpio variants) can affect extraction.

## Study notes
- Strongly coupled to mkinitcpio image format conventions (`buildconfig`, `/config`, early_cpio marker).
