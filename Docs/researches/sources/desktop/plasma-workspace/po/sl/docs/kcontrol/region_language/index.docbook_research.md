# Research: sources/desktop/plasma-workspace/po/sl/docs/kcontrol/region_language/index.docbook

Source group: `group-013014-3d7bdb064f8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/sl/docs/kcontrol/region_language/index.docbook`

### Purpose
This file is Slovenian DocBook user documentation for KDE Plasma’s **Region & Language** KCM (`article id="region_language"`). It explains how users configure interface language and locale-dependent formats (numbers, time, currency, measurement units), including behavior introduced in Plasma 5.26.

### Important symbols / configuration
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: Uses KDE’s DocBook 4.5-based DTD variant.
- Internal entities:
  - `% addindex "IGNORE"`: disables/adds index handling behavior for this doc build context.
  - `% Slovenian "INCLUDE"`: marks Slovenian localization include path/selection.
- `<article ... lang="&language;">`: language comes from entity resolution, not hardcoded literal.
- Metadata:
  - `<date>23.06.2022</date>`
  - `<releaseinfo>Plasma 5.26</releaseinfo>`
- UI terms documented: language list management (`Dodaj več ...`, remove/top icons), per-category format selectors, and config file path `~/.config/plasma-localerc`.

### Dependencies
- KDE DocBook toolchain + `kdedbx45.dtd`.
- Shared entity definitions (author/email/product entities like `&plasma;`, `&kde;`, `&Qt;`, `&language;`).
- Referenced image assets: `list-remove.png`, `go-top.png`.
- Runtime feature assumptions from Plasma 5.26 Region & Language KCM behavior.

### Integration role
- Part of localized help content under `po/sl/docs/...`.
- Serves as Slovenian documentation layer for the System Settings module, aligned with upstream feature semantics (merged Language + Formats in 5.26).
- Helps keep UX docs synchronized with localization/package requirements (Plasma and Qt translation packages).

### Risks
- Version drift risk: text is explicitly tied to Plasma 5.26 behavior; later UI/flow changes could invalidate instructions.
- Entity/asset fragility: missing entity definitions or icons can break doc rendering/build.
- Locale terminology consistency risk in translation (language/region/format distinctions must stay precise).

### Study notes
- Key migration statement: prior separate settings are now unified, but legacy config path remains.
- The doc clearly distinguishes:
  - selecting a primary language list/order,
  - optional per-format overrides,
  - prerequisite translation package installation.
- Good anchor file for tracing how KDE docs communicate locale fallback/default-language behavior (“Ni konfiguriranega jezika”, system default/C).

