# Research: sources/desktop/plasma-desktop/po/sv/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012319-b4dbcfea36a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/sv/docs/kcontrol/spellchecking/index.docbook`

**Purpose**
- Swedish localized DocBook help page for KDE Plasma spell-check settings (`Stavningskontroll`).
- Explains Sonnet-based global spellchecking behavior and user-facing options in the settings dialog.

**Important symbols / configuration**
- Doc type and KDE variant: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` with `dtd/kdedbx45.dtd`.
- Entity setup:
  - `% Swedish "INCLUDE"` controls language include.
  - `kappname` bound to `&sonnet;`.
- Metadata:
  - `<article id="spellchecking" lang="&language;">`
  - `<date>2021-04-08</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
- Key documented UI options (`<guilabel>`):
  - Preferred language
  - Automatic language detection
  - Automatic spell checking by default
  - Skip all-uppercase words
  - Skip run-together/composite words
- Ignore-word management section documents add/remove/restore/apply workflow.

**Dependencies**
- Build/render dependency on KDE DocBook toolchain and entity catalogs (`&language;`, `&kde;`, `&sonnet;`, author entities).
- Functional runtime dependencies described in content: external spell engines (`Aspell`, `Hspell`, `Hunspell`) and language dictionaries.

**Integration role**
- Part of `plasma-desktop` Swedish `po` docs tree; likely surfaced in KDE Help / System Settings for spellchecking KCM documentation.
- Aligns localized help text with Sonnet configuration UI and shared behavior across KDE apps.

**Risks**
- Content/version drift: tagged for Plasma 5.20; current UI/behavior may have changed.
- Localization drift: translated labels must exactly match live UI strings, or help navigation/search becomes confusing.
- External links include `http` targets (e.g., aspell/hspell) that may redirect or age out.
- Minor language/typo quality issues could reduce clarity (example: “omarkerar” appears likely unintended wording).

**Study notes**
- Compare against upstream English source to detect untranslated semantic changes.
- Verify section IDs (`spellchecker`, `spell-options`) are stable if cross-referenced elsewhere.
- If updating, prioritize synchronizing option names with current KCM labels and Sonnet capabilities.

