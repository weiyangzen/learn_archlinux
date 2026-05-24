# Research: sources/base-system/gawk/po/ms.po

Source group: `group-002155-b237cb7d8899`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/gawk/po/ko.po`

- **Purpose**: Korean gettext catalog for `gawk` runtime/compiler/debugger messages. It localizes diagnostics, warnings, CLI help text, debugger UI text, and extension/runtime errors.
- **Important symbols/configuration**:
  - PO header shows `Project-Id-Version: gawk 5.3.66`, `Language: ko`, `Plural-Forms: nplurals=1; plural=0;`.
  - Uses many `#, c-format` entries, so placeholder integrity (`%s`, `%d`, `%.*s`, positional formats) is critical.
  - Contains active entries plus obsolete history (`#~ msgid`) at the end.
- **Dependencies**:
  - GNU gettext toolchain (`msgfmt`, `xgettext`, PO merge flow).
  - Tight coupling to source message keys from many modules (`awkgram.y`, `builtin.c`, `io.c`, `debug.c`, `main.c`, `mpfr.c`, extensions, regex engine support files).
- **Integration role**:
  - Loaded when locale is Korean; directly affects user-facing output across parser, evaluator, I/O, debugger, and extension subsystems.
  - Broad coverage suggests this locale is near-complete and tracks recent upstream strings.
- **Risks**:
  - Format-string mismatch risk in `c-format` lines can cause runtime formatting issues.
  - Semantic drift risk when upstream `msgid` changes but old translations persist.
  - Some translations are stylistically heavy; correctness is likely fine but terminology consistency should be reviewed for technical clarity.
- **Study notes**:
  - Good reference file for full message surface area of `gawk` features (sandbox, MPFR/GMP, debugger commands, networking, extensions).
  - Useful baseline to compare translation freshness/completeness in other locales.

## `sources/base-system/gawk/po/ms.po`

- **Purpose**: Malay gettext catalog for `gawk`, same functional scope as `ko.po` (errors, warnings, CLI/help, debugger text, extension/runtime messages).
- **Important symbols/configuration**:
  - Header is much older: `Project-Id-Version: gawk 4.0.75`, `PO-Revision-Date: 2013-04-19`, while template creation date is 2026.
  - `Plural-Forms: nplurals=1; plural=0;`.
  - Many entries are empty `msgstr ""`; several are marked `#, fuzzy`.
- **Dependencies**:
  - Same gettext pipeline and same upstream `msgid` set from core/parser/runtime/debugger/extension files.
  - Depends on ongoing PO merge/update workflow to keep parity with current `gawk`.
- **Integration role**:
  - Acts as Malay locale resource, but current state implies substantial fallback to English at runtime due to untranslated strings.
  - Partial/fuzzy translations mean inconsistent UX (mixed Malay + English diagnostics).
- **Risks**:
  - High incompleteness risk: missing translations for critical error/help paths.
  - `fuzzy` entries may be semantically wrong if accepted without review.
  - Old catalog version increases chance of outdated wording and placeholder mistakes after upstream message evolution.
- **Study notes**:
  - Prioritize `msgfmt --check-format` and translation coverage metrics (`msgattrib --untranslated`, fuzzy count).
  - Compare against `ko.po` (or current POT) to drive systematic refresh and remove stale fuzzy carryovers.

