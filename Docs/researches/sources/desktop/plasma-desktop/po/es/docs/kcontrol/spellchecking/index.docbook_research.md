# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012037-52506b3d1c41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/spellchecking/index.docbook`

**Purpose**
- Spanish DocBook documentation for KDE/Plasma spell-checking settings (`kcontrol` context), describing global defaults used by apps via `Sonnet`.
- End-user guide for configuring default language, auto-detection, live spell checking, skip rules, and ignored-word list management.

**Important symbols / configuration**
- Document metadata:
  - `article id="spellchecking"`, `lang="&language;"`
  - `date` = `2021-04-08`, `releaseinfo` = `Plasma 5.20`
- Entity setup:
  - `<!ENTITY kappname "&sonnet;">`
  - Spanish include switch (`<!ENTITY % Spanish "INCLUDE">`)
- Core option labels documented:
  - `Idioma predeterminado`
  - `Activar la detección automática del idioma`
  - `Corrección ortográfica activada por omisión`
  - `Saltar todas las palabras en mayúsculas`
  - `Saltar palabras juntas`
  - Ignored words actions: `Añadir`, `Eliminar`, `Aplicar`, `Valores predeterminados`
- Heuristic details explicitly documented for language detection: script, trigram match, language hierarchy.

**Dependencies**
- DocBook KDE DTD: `dtd/kdedbx45.dtd`.
- KDE doc entity system (`&kde;`, `&sonnet;`, `&LMB;`, etc.).
- External spell engines referenced for runtime context: Aspell, Hspell, Hunspell, plus language dictionaries.

**Integration role**
- Localized (`po/es`) user-facing documentation aligned with KDE Control Module behavior.
- Communicates that these are global defaults but can be overridden per application.
- Bridges UI labels and expected behavior for translators, docs maintainers, and users.

**Risks / maintenance concerns**
- Potential drift between documented UI strings/options and actual Plasma/Sonnet UI over time.
- External links (Aspell/Hspell/Hunspell) may become stale.
- Heuristic behavior description may lag implementation changes.
- Translation consistency risk across contributors (multiple translators listed).

**Study notes**
- Useful anchor file for mapping Sonnet-related settings semantics in Spanish.
- Good reference for default-vs-per-app override model.
- “Ignored words” workflow indicates persistent custom lexicon management in UI.

