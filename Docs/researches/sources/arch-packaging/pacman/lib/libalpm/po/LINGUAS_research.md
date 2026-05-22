# Research: sources/arch-packaging/pacman/lib/libalpm/po/LINGUAS

## Purpose
`LINGUAS` declares which locales are enabled for libalpm translation builds. It drives which `.po` files are compiled into binary catalogs.

## Important symbols/config
- Contains 43 language identifiers (e.g., `ar`, `ast`, `az_AZ`, `ca`, `cs`, `zh_CN`, `zh_TW`).
- Includes both language-only and region/script variants (`pt`/`pt_BR`, `sr`/`sr@latin`, `es`/`es_419`).

## Dependencies
- Read by gettext make rules in the PO build system.
- Coupled to actual `.po` files present in this directory.

## Integration role
- Defines translation coverage footprint for libalpm deliverables.
- Acts as a release-time switchboard for enabling/disabling locale outputs.

## Risks
- Adding a locale here without a maintained `.po` introduces low-quality or incomplete localization artifacts.
- Removing a locale can silently drop runtime translation availability for users.

## Study notes
- The manifest subset (`ar`, `ast`, `az_AZ`, `bg`, `br`, `ca`, `cs`) is consistent with entries in this file.
