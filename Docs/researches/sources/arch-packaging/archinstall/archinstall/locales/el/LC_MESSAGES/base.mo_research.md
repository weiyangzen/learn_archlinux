# Research: `sources/arch-packaging/archinstall/archinstall/locales/el/LC_MESSAGES/base.mo`

## Purpose
Compiled GNU gettext catalog for Greek (`el`) UI strings used by `archinstall` at runtime. This is the artifact actually loaded by Python `gettext.translation('base', ...)`.

## Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/el/LC_MESSAGES/base.mo`
- Size: `40162` bytes
- File type: `GNU message catalog (little endian), revision 0.0`
- Catalog count: `272` messages (from `.mo` header table)
- Binary internals (parsed):
  - Endianness: little
  - Revision: `0`
  - String tables: originals at offset `28`, translations at `2204`
  - Hash table: size `367`, offset `4380`
- Header payload includes: `Language: el`, `Content-Type: text/plain; charset=UTF-8`, `X-Generator: Poedit 3.1`

## Important Symbols / Config
- Domain expectation: file name must stay `base.mo` to match `gettext.translation('base', ...)` in `lib/translationhandler.py`.
- Locale placement is strict: `<lang>/LC_MESSAGES/base.mo`.
- Runtime language availability is detected by folder naming (`el` is a recognized two-letter locale directory).

## Dependencies
- Build-time toolchain: `xgettext`, `msgmerge`, `msgfmt` (via `locales/locales_generator.sh`).
- Source of truth for messages: `locales/base.pot` + `el/LC_MESSAGES/base.po`.
- Runtime loader: `sources/arch-packaging/archinstall/archinstall/lib/translationhandler.py`.

## Integration Role
- Loaded through `TranslationHandler._get_translations()` with `gettext.translation('base', localedir=..., languages=(abbr, lang))`.
- Drives displayed Greek text across installer TUI/menu components that call `tr(...)`.
- Contributes to per-language completion percentage (`_get_catalog_size`) shown in language selection.

## Risks
- Binary-only reviewability: changes are not human-diff-friendly; auditing should happen against `.po`.
- Placeholder safety depends on upstream `.po` quality; `.mo` can be syntactically valid while semantically risky.
- Drift risk if contributors edit `.po` but forget regeneration; in this snapshot, compiled output appears synchronized (validated by recompilation size match).

## Study Notes
- Recompiled `base.po` with `msgfmt --check`; produced `/tmp/el-base.mo` of the same size (`40162`), indicating this checked-in `.mo` is consistent with current `.po`.
- `.mo` contains a subset of active template strings because gettext catalogs only keep translated entries (plus metadata), not all POT entries.
