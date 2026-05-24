# Research: sources/desktop/plasma-desktop/po/uk/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012374-be710ba34541`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/uk/docs/kcontrol/spellchecking/index.docbook`

### Purpose
Ukrainian DocBook translation of KDE/Plasma’s spell-checking control module documentation. It explains global Sonnet spell-check defaults, required backend tools, and user-facing options in the KControl/KCM UI.

### Important symbols and configuration
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: KDE DocBook 4.5-based schema dependency.
- Entities:
  - `% Ukrainian "INCLUDE"`: language-selection gate for localization build flow.
  - `kappname "&sonnet;"`: maps app name to Sonnet entity.
- Metadata:
  - `<article id="spellchecking" lang="&language;">`
  - `<date>8 квітня 2021 року</date>`, `<releaseinfo>Плазма 5.20</releaseinfo>`
- Structure:
  - Main section `sect1 id="spellchecker"`.
  - Option section `sect2 id="spell-options"` with key toggles:
    - Auto language detection.
    - Default automatic spell checking.
    - Skip all-uppercase words.
    - Skip compound/concatenated words.
  - Ignored-word list management (add/remove/apply/defaults).

### Dependencies
- Runtime/documented spell backends: Aspell, Hspell, Hunspell and matching dictionaries.
- KDE documentation entity set (`&kde;`, `&sonnet;`, `&language;`, author entities) resolved by KDE doc toolchain.
- External links in content to backend project sites.

### Integration role
- Part of `po/uk` localized docs, likely packaged with Plasma desktop help.
- Provides Ukrainian help text for the spellchecking KCM, aligned with Sonnet-driven behavior used by KDE apps.
- Acts as user guidance layer; does not implement logic but reflects available settings and expected behavior.

### Risks
- Potential semantic drift: documented options may diverge from current Plasma/Sonnet UI after 5.20.
- Localization consistency risk: wording around compound-word behavior can be ambiguous and may mislead if translated opposite to UI semantics.
- External URLs may age or redirect.
- Entity/toolchain fragility: unresolved entities or DTD mismatches can break doc builds.

### Study notes
- Verify current KCM option labels against this translation to catch stale terminology.
- Cross-check “Пропускати складені слова” description vs actual checkbox logic in Sonnet/KCM source.
- For repository-wide research, pair with:
  - Source of the original (likely English) DocBook page.
  - KCM implementation and Sonnet config keys to map each described toggle to real settings.

