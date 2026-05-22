# Research: `sources/base-system/bash/po/da.gmo`

## File identity
- Path: `sources/base-system/bash/po/da.gmo`
- Size: `60443` bytes
- Type: GNU gettext message catalog (`.gmo`), little-endian, revision `0.0`
- SHA-256: `65ef69ad05f96da1e3c6bb6b253947523f3eb9c392e1fd13533286fbc313901c`
- Extracted header traits (from `file`): `409` messages, `Project-Id-Version: bash 4.2`

## Purpose
This is the compiled Danish localization catalog for Bash messages. It maps original message IDs (typically English runtime strings) to Danish translations used when locale selection resolves to Danish.

## Important symbols/config
- Binary GNU MO/GMO catalog layout (magic begins with `de 12 04 95`), indicating gettext-compatible lookup tables.
- Message domain participation is implied by Bash i18n setup (`po/`, gettext/libintl integration) rather than explicit source code symbols inside this binary.
- Representative extracted message content includes translated runtime diagnostics, e.g. auto-logout timeout text and common shell error formats.

## Dependencies
- Source-side translation assets and tooling:
  - `sources/base-system/bash/po/da.po` (editable Danish translations)
  - `sources/base-system/bash/po/bash.pot` (template)
  - `sources/base-system/bash/po/Makefile.in.in` (`GMOFILES`, `CATALOGS` build flows)
  - `sources/base-system/bash/po/LINGUAS` (includes `da`)
- Build/i18n infrastructure:
  - `sources/base-system/bash/configure.ac` (GNU gettext initialization)
  - `sources/base-system/bash/m4/gettext.m4` (sets `.gmo` catalog behavior)
  - Runtime lookup via gettext/libintl in Bash locale handling (`locale.c`, bundled `lib/intl`)

## Integration role in repository
Within `sources/base-system/bash`, this file is a generated runtime artifact of the localization pipeline. It is consumed by gettext message lookup at runtime/install time to present Danish UI and error text for Bash rather than English defaults.

## Risks
- Staleness risk: `.gmo` can drift from `da.po` or `bash.pot` if regenerated inconsistently.
- Version skew risk: header indicates `bash 4.2` project version; if code strings changed later without translation refresh, untranslated/fallback messages may appear.
- Encoding/format risk: binary corruption or wrong endianness/catalog format would break localization lookups silently or cause widespread fallback to original strings.

## Study notes
- This file is binary and not suitable for line-by-line semantic review; provenance is established through file metadata, gettext signatures, and nearby build config.
- If deeper validation is needed, compare `msgunfmt da.gmo` output against `da.po` and verify `msgfmt` reproducibility in the same toolchain.
