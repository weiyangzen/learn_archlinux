# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012176-c6e15c1576c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/nl/docs/kcontrol/spellchecking/index.docbook`

### Purpose
Dutch DocBook user documentation for KDE/Plasma spell-checking settings (`Spellingcontrole`) used by Sonnet-backed applications. It explains global defaults and user-facing behavior of spelling options plus ignored-word management.

### Important symbols / configuration
- `<!ENTITY kappname "&sonnet;">` ties document context to Sonnet.
- Article metadata:
  - `<date>2021-04-08</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Core configurable options documented:
  - `Standaard taal` (default dictionary/language)
  - `Automatische detectie van taal inschakelen`
  - `Automatische spellingcontrole standaard ingeschakeld`
  - `Woorden in hoofdletters negeren`
  - `Aaneengeschreven woorden overslaan`
- Ignored words workflow:
  - Add via `Toevoegen`
  - Remove via `Verwijderen`
  - Persist/reset via `Toepassen` / `Standaard`

### Dependencies
- DocBook KDE DTD: `dtd/kdedbx45.dtd`
- KDE entity set/macros (`&sonnet;`, `&kde;`, `&LMB;`, `&etc;`, author entities)
- External spell backends referenced for runtime capability:
  - GNU Aspell
  - Hspell
  - Hunspell
- Language-specific dictionaries required by those backends.

### Integration role
This is localized end-user documentation (Dutch) for Plasma/KControl spell-check settings. It documents how Sonnet global settings affect all KDE apps using Sonnet, while noting per-application override capability.

### Risks / quality observations
- Translation quality issues/typos in Dutch text (e.g., “heuristics”/wording consistency, some grammar awkwardness) may reduce clarity.
- Backend URLs include `http` for some links; potential doc hygiene/security modernization issue (prefer `https` where available).
- Describes behavior as global defaults with app overrides; if UI/runtime behavior changed post-Plasma 5.20, doc drift risk exists.

### Study notes
- Treat this file as UX contract text for spell-check settings semantics, not implementation.
- For behavior verification, map each documented option to Sonnet/KConfig keys in code and current Plasma UI labels.
- Cross-check with other locale docs to detect translation divergence versus source-language intent.

