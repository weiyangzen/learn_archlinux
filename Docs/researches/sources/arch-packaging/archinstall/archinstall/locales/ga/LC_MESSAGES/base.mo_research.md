# Research: sources/arch-packaging/archinstall/archinstall/locales/ga/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog for Irish (`ga`) UI strings used by `archinstall`. This is the runtime artifact loaded by Python `gettext.translation('base', ...)`, not the editable translation source.

## File metadata
- Path: `sources/arch-packaging/archinstall/archinstall/locales/ga/LC_MESSAGES/base.mo`
- Size: 44,307 bytes
- Type: GNU message catalog (little-endian), revision 0.0
- Catalog stats (from file header/tooling): ~391 translated entries
- Provenance: generated from sibling `base.po` via locale tooling (`locales/locales_generator.sh` uses `msgfmt`)

## Important symbols/config encoded in binary
- Message domain: `base` (inferred from loader and path conventions)
- Locale path contract: `<lang>/LC_MESSAGES/base.mo`
- Contains translated strings for installer flows: disk setup, bootloader, network, profiles, accessibility/help hints, and post-install prompts.
- Includes brace-format placeholders (`{}` / `{name}` style) that must stay semantically aligned with source msgids.

## Dependencies
- Runtime loader: `archinstall/lib/translationhandler.py`
  - calls `gettext.translation('base', localedir=..., languages=(abbr, lang))`
- Build pipeline dependencies:
  - `msgfmt` compiles `.po` -> `.mo`
  - `locales/locales_generator.sh` orchestrates regeneration for one/all languages.

## Integration role
- Primary runtime translation payload for Irish language selection.
- Used for translation coverage percentage calculation indirectly via loaded catalog size in `TranslationHandler._get_catalog_size()`.
- Affects end-user TUI/CLI text and therefore install-time clarity for Irish speakers.

## Risks
- Binary cannot be reviewed diff-friendly; accidental stale compilation is easy if `.po` changed but `.mo` not regenerated.
- Placeholder mismatch risk (`python-brace-format`) can trigger runtime formatting errors after lookup.
- Coverage drift: `.mo` entry count indicates non-complete translation relative to `base.pot` active strings.

## Study notes
- For semantic review, prefer analyzing sibling `base.po`; treat this `.mo` as generated output that should be reproducible.
- Verification commands used:
  - `file .../base.mo`
  - `msgunfmt .../base.mo`
- Operational check: keep `.po` and `.mo` updated together during localization changes.
