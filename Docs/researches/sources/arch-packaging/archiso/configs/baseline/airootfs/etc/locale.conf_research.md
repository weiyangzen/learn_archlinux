# Research: sources/arch-packaging/archiso/configs/baseline/airootfs/etc/locale.conf

## Purpose
Defines the default locale environment for the ArchISO baseline `airootfs` image.

## Important Symbols / Config
- `LANG=C.UTF-8`
  - Sets process default locale to the `C` locale with UTF-8 encoding.
  - Keeps output predictable while preserving Unicode compatibility.

## Dependencies
- Consumed by init/system login environment loading `/etc/locale.conf`.
- Assumes `C.UTF-8` locale is available in the runtime userspace (common in modern glibc-based images).

## Integration Role
Acts as a foundational image-level internationalization setting in the baseline ArchISO rootfs; downstream shells/tools inherit this locale unless overridden.

## Risks
- Minimal localization: non-English collation/messages remain unavailable by default.
- If tooling expects a region-specific locale, behavior (sorting/formatting) may differ from user expectations.

## Study Notes
- File is tiny and single-purpose (13 bytes text payload).
- Baseline profile appears to intentionally prefer deterministic defaults over localized UX.
