# Research: `sources/base-system/bash/po/et.gmo`

## Purpose
Compiled GNU gettext message catalog (`.gmo`) for Estonian (`et`) Bash localization, used at runtime for fast translation lookup.

## Metadata/provenance (binary artifact)
- Path: `sources/base-system/bash/po/et.gmo`
- Size: `27,510` bytes
- Type (`file`): `GNU message catalog (little endian), revision 0.0, 345 messages`
- Filesystem timestamp observed: `2026-05-22 12:13:09 +0800`
- Magic/header bytes (`xxd`, first word `de120495`) align with little-endian GNU MO catalog format.
- Directory context: sibling of `et.po` in Bash `po/` tree with many locale pairs (`*.po` + `*.gmo`) and gettext build files (`LINGUAS`, `POTFILES.in`, `Makevars`).

## Important symbols/config (decoded provenance)
- Decoding via `msgunfmt` yields PO-form text with header:
  - `Project-Id-Version: bash 5.3-rc2`
  - `PO-Revision-Date: 2025-06-24 12:49+0300`
  - `Last-Translator: Toomas Soome <tsoome@me.com>`
  - `Language: et`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Entry counts from decoded content:
  - 345 `msgid` including header, 344 active translated messages.
  - 1 pluralized entry (`msgid_plural`), 2 plural `msgstr[n]` lines.
- `msgunfmt` emits warning about `\a` bell escape in messages (informational i18n hygiene warning, not fatal).

## Dependencies
- Runtime dependency on GNU gettext/libintl lookup machinery.
- Built from corresponding PO source (`et.po`) during localization build steps.
- Coupled to Bash message keys and locale environment selection.

## Integration role
- Production runtime artifact consumed by Bash when Estonian locale is active.
- Optimized binary form reduces parse overhead compared with text PO files.
- Represents deployable i18n output rather than translation authoring source.

## Risks
- Binary is not human-reviewable without conversion tools; provenance tracking is essential.
- Drift risk if `et.po` updates but `.gmo` is not regenerated.
- Potential placeholder/format mismatches remain possible if source PO validation is skipped upstream.

## Study notes
- Round-trip validation from decoded PO with `msgfmt --check --statistics` succeeded (`344 translated messages`).
- Catalog appears intentionally smaller than major locales in this tree, indicating partial coverage relative to larger PO catalogs.
