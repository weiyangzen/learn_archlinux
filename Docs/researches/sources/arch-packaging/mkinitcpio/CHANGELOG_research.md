# Research: sources/arch-packaging/mkinitcpio/CHANGELOG

## Purpose
Chronological release notes describing features, breaking changes, bugfixes, and contributor credits.

## Important symbols/config
- Recent major entries: `v41` (2026-04-26), `v40` (2025-11-04), `v39.x`, `v38.x`, etc.
- Documents key transitions:
  - Meson migration (`v40`).
  - UKI and `ukify` workflows.
  - Early CPIO support and microcode hook model.
  - Hook merges (`systemd`, `udev`, `sd-encrypt`, `lvm2`, `mdadm_udev`) into core package.
  - Deprecations (`--microcode`, old preset variables, command-line variable globals).

## Dependencies
- Reflects behavior implemented across `mkinitcpio`, hooks/install scripts, meson packaging, and tests.

## Integration role
- Primary historical guide for compatibility expectations and migration impacts for users/packagers.

## Risks
- High change velocity in hooks/options can surprise downstream automation if changelog is not tracked.
- Mixed date punctuation and legacy text style may reduce machine parsing reliability.

## Study notes
- Useful to correlate with code paths: compression fallback logic, preset deprecations, and ukify defaults are all represented in active code.
