# Research: sources/arch-packaging/archinstall/archinstall/locales/it/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog (`base.mo`) for Italian (`it`) UI/runtime strings in `archinstall`. This is the binary artifact consumed by Python `gettext.translation('base', ...)` at runtime.

## Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/it/LC_MESSAGES/base.mo`
- Size: `70130` bytes
- File type: `GNU message catalog (little endian), revision 0.0`
- Catalog message count (from `file`): `736` (includes metadata header block)
- Binary signature: magic `de120495` (`xxd` offset `0x00`), consistent with little-endian `.mo`

## Important Config / Symbols
- Domain: `base` (must match loader call in `translationhandler.py`)
- Locale tree contract: `<lang>/LC_MESSAGES/base.mo`
- Header strings (via `msgunfmt`) include:
  - `PO-Revision-Date: 2026-05-16 12:52+0200`
  - `Language: it`
  - `X-Generator: Poedit 3.9`

## Dependencies
- Generated from corresponding source catalog: `.../base.po`
- Toolchain dependency: `msgfmt` (see `locales/locales_generator.sh`)
- Runtime dependency: Python `gettext` through `archinstall/lib/translationhandler.py`

## Integration Role
- Loaded by `TranslationHandler._get_translations()` using:
  - `gettext.translation('base', localedir=<locales>, languages=(abbr, lang))`
- Participates in translation coverage computation (`_get_catalog_size`) used for language percentage display.
- Contributes to installer/menu text localization for Italian users.

## Risks
- Binary is not practical to review directly in code review; source of truth should be `.po` plus reproducible generation.
- Drift risk if `.po` changes without regenerating `.mo`.
- Runtime fallback risk: if path/domain naming diverges from `base` contract, language silently falls back to default strings.

## Study Notes
- `msgunfmt` output confirms catalog decodes cleanly and matches Italian translation header metadata.
- Binary structure and message count are consistent with the sibling `.po` catalog and archinstall locale loading logic.
