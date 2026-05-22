# Research: sources/arch-packaging/archinstall/archinstall/locales/ar/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog for Arabic (`ar`) UI strings used by `archinstall` at runtime. This is the binary artifact consumed by `gettext.translation('base', ...)`, not the editable source.

## Important symbols/config
- File type: GNU message catalog, little-endian, revision 0.0.
- Size: 72,870 bytes.
- Message count: 608 catalog entries (from `file` metadata / gettext tooling).
- Domain/catalog name is effectively `base` (paired with `base.po`, loaded as `base.mo`).
- Header values observed via decompile (`msgunfmt`):
  - `Language: ar`
  - `Plural-Forms: nplurals=6; plural=n==0 ? 0 : n==1 ? 1 : n==2 ? 2 : n%100>=3 && n%100<=10 ? 3 : n%100>=11 ? 4 : 5;`
  - `PO-Revision-Date: 2024-11-22 13:44+0100`

## Dependencies
- Build-time: GNU gettext tooling (`msgfmt`) via `archinstall/locales/locales_generator.sh`.
- Runtime: Python `gettext` + `archinstall.lib.translationhandler.TranslationHandler`.
- Source provenance: compiled from sibling `base.po` in same directory.

## Integration role
- Loaded by `archinstall/lib/translationhandler.py` through:
  - `gettext.translation('base', localedir=<archinstall/locales>, languages=(abbr, lang))`
- Activated language installs gettext into `builtins._`, then `tr(...)` deferred strings resolve through this catalog.
- Participates in translation coverage percentage shown in language selection UI.

## Risks
- Binary is opaque in code review; semantic diffs are hard without decompiling.
- Drift risk if `base.mo` is stale relative to `base.po` or `locales/base.pot`.
- Placeholder integrity risk (`{}` / brace-format strings) if source updates are not recompiled/validated.
- If plural metadata mismatches source expectations, Arabic pluralization can render incorrectly.

## Study notes
- `msgunfmt` confirms this catalog mirrors Arabic translations and includes recent strings for seat-access prompts and newer profile/UI flows.
- Regeneration path: run `archinstall/locales/locales_generator.sh <lang|all>` to rebuild `base.mo` from `.po`.
- Validation path: `locales_generator.sh check` plus `msgfmt --check` catches syntax-format regressions before shipping.
