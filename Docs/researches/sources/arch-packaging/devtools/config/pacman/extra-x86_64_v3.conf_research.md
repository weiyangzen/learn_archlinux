# Research: sources/arch-packaging/devtools/config/pacman/extra-x86_64_v3.conf

## Purpose
Stable-channel pacman profile for x86_64_v3-capable systems, with testing repos present but disabled.

## Important symbols/config
- `Architecture = x86_64_v3 x86_64`.
- Active repos: `core`, `extra`.
- Commented repos: `core-testing`, `extra-testing` (easy toggles).
- Standard signature, download, and chroot-friendly output options.

## Dependencies
- Mirrorlist access for stable repos.
- Trusted pacman keyring.

## Integration role
Baseline profile for stable builds targeting optimized x86_64_v3 package availability.

## Risks
- Potential accidental enablement of commented testing repos during manual edits.
- v3 preference may reduce portability expectations.

## Study notes
This profile is the stable counterpart to testing/staging variants in the same directory.
