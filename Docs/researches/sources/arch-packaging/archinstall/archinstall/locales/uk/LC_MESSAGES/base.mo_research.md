# Research: sources/arch-packaging/archinstall/archinstall/locales/uk/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog for Ukrainian (`uk`) translations used at runtime by `archinstall` when language `uk` is activated.

## File Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/uk/LC_MESSAGES/base.mo`
- Size: `87112` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Catalog cardinality: `687 messages` (from `file` output; includes metadata/header entry)
- Context neighbors: sibling source file `base.po` and many peer locale catalogs under `archinstall/locales/*/LC_MESSAGES/base.mo`.

## Important Symbols / Configuration
- Domain binding: loaded as gettext domain `base` via `gettext.translation('base', localedir=..., languages=(abbr, lang))` in `archinstall/lib/translationhandler.py`.
- Locale resolution path: `archinstall/locales/<abbr>/LC_MESSAGES/base.mo`.
- Header data (recoverable via `msgunfmt`) aligns with the `.po` source, including `Language: uk` and `X-Generator: Poedit 3.8`.

## Dependencies
- Python stdlib gettext runtime in `translationhandler.py`.
- `languages.json` mapping for `uk` language exposure and optional console font mapping.
- Generated from `base.po` through locale generation workflow documented in `archinstall/locales/README.md`.

## Integration Role
Runtime artifact consumed by almost all installer UI paths through `tr(...)` / `builtins._` translation calls. This file directly controls Ukrainian text shown for installer prompts, warnings, menu labels, and post-install actions.

## Risks
- Binary drift risk: stale `.mo` can diverge from `.po` if regeneration step is skipped.
- Placeholder integrity risk if upstream strings change and binary isn’t rebuilt.
- Console glyph readability depends on font handling outside this file (translation handler + ISO font availability).

## Study Notes
- `msgunfmt` can decompile for audits; spot checks confirm expected Ukrainian strings and metadata.
- Treat `.mo` as generated output; review quality and editability in corresponding `.po`.
