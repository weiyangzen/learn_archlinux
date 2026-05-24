# Research: sources/desktop/plasma-workspace/po/ca/docs/kcontrol/region_language/index.docbook

Source group: `group-012737-83c153873106`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/ca/docs/kcontrol/region_language/index.docbook`

**Purpose**
- Catalan DocBook user documentation for KDE Plasma System Settings KCM **“Regió i idioma”** (`article id="region_language"`).
- Explains how users choose preferred UI language(s) and locale formats (numbers, date/time, currency, measurement units).

**Important symbols / configuration details**
- DocBook setup:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entity switch includes Catalan via `<!ENTITY % Catalan "INCLUDE">`.
  - `<article ... lang="&language;">` uses shared language entity machinery.
- Metadata:
  - `<date>23 de juny de 2022</date>`
  - `<releaseinfo>Plasma 5.26</releaseinfo>`
  - KDE/System Settings regionalization keywords.
- UI/documented behaviors:
  - “Afegeix-ne més...” for adding languages.
  - Remove/reorder language entries via icon actions (`list-remove.png`, `go-top.png`).
  - Since Plasma 5.26, language + formats are merged in one KCM.
  - Config file location explicitly documented: `~/.config/plasma-localerc`.

**Dependencies**
- KDE DocBook toolchain/DTD (`kdedbx45.dtd`) and shared KDE entity definitions (author/branding entities like `&plasma;`, `&kde;`, `&Qt;`).
- Image assets referenced by filename (`list-remove.png`, `go-top.png`).
- Runtime assumptions in text: installed Plasma language packs and Qt translations for full localization.

**Integration role**
- Part of localized KDE help docs under `po/ca/docs/...`; provides Catalan end-user guidance aligned to Region & Language KCM behavior.
- Bridges UI actions and underlying locale persistence (`plasma-localerc`) for support/troubleshooting context.

**Risks / maintenance concerns**
- Version-coupling risk: UI labels/flows may drift after Plasma 5.26, making instructions stale.
- Asset coupling risk: icon file references can break if docs/images reorganize.
- Translation drift risk: Catalan text may lag source-language updates, especially around merged KCM semantics.

**Study notes**
- Verify against the upstream/source-language `region_language` doc for parity on:
  - merged-KCM behavior,
  - fallback language behavior (“No hi ha cap idioma configurat” / system default C),
  - `plasma-localerc` wording.
- Cross-check that referenced icon assets exist in the same doc bundle path used by the help build.

