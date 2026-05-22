# Research: sources/arch-packaging/pacman/src/pacman/po/LINGUAS

## Purpose
Define which locale catalogs are included in pacman translation builds and distribution.

## Important Symbols / Config
- Plain language list with 43 entries plus comment header.
- Includes locales such as `ar`, `ast`, `az_AZ`, `bg`, `en_GB`, `pt_BR`, `sr@latin`, `zh_CN`, `zh_TW`.
- Acts as the authoritative enable/disable switch for language catalogs in gettext build rules.

## Dependencies
- Depends on corresponding `<lang>.po` files existing in the same directory.
- Consumed by gettext/autotools build machinery for catalog generation/install.

## Integration Role
- Translation release surface controller: only locales listed here are built/installed even if extra `.po` files exist.

## Risks
- Drift risk between `LINGUAS` and actual `.po` inventory (missing file or stale listed locale) can cause build warnings/errors.
- Region/script variants (for example `sr` and `sr@latin`) require careful maintenance to avoid user-facing locale ambiguity.

## Study Notes
- The file confirms pacman ships broad multilingual coverage and includes both generic and regionalized locales.
