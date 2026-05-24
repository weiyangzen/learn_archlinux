# Research: sources/desktop/plasma-desktop/po/fr/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012062-d126d6dda8ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/fr/docs/kcontrol/spellchecking/index.docbook`

- **Purpose:** French DocBook documentation page for KDE/Plasma spell-checking settings (`Correcteur orthographique`), explaining global Sonnet defaults, per-option behavior, and ignored-word list management.
- **Important symbols/configuration:** Uses KDE DocBook 4.5 variant DTD (`dtd/kdedbx45.dtd`), language/entity wiring (`%French`, `lang="&language;"`), and app entity binding (`kappname -> &sonnet;`). Metadata pins `date` to `08-04-2021` and `releaseinfo` to `Plasma 5.20`.
- **User-facing config captured:** Default dictionary selection, auto language detection, automatic spell checking while typing, uppercase-word ignore, concatenated-word handling, and persistent ignored-word list add/remove/reset/apply flows.
- **Dependencies:** Relies on KDE DocBook entity ecosystem (`&kde;`, `&sonnet;`, UI macro entities), and references external spell engines/dictionaries (Aspell, Hspell, Hunspell) as runtime prerequisites for Sonnet.
- **Integration role:** Localized documentation for the KDE control/settings module; serves as guidance text for behavior that affects many KDE applications using Sonnet defaults, with note that apps may override these settings.
- **Risks/quality notes:** Option semantics around `Ignorer les mots accolés` are potentially confusing in wording (description vs tip implication). Several French phrasing/grammar issues are present (e.g., agreement and infinitive usage), which can reduce clarity. External links include legacy `http` URLs and may age.
- **Study notes:** Verify this translation against upstream English source for semantic parity, especially the concatenated-word option. Confirm UI label parity with current Plasma versions (metadata still references 5.20). Track where shared entities are defined to understand available macros and localization constraints.

