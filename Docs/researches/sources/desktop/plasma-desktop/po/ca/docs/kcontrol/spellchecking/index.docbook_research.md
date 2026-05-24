# Research: sources/desktop/plasma-desktop/po/ca/docs/kcontrol/spellchecking/index.docbook

Source group: `group-011976-eaed2c52ca5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ca/docs/kcontrol/spellchecking/index.docbook`

**Purpose**  
Catalan DocBook documentation page for KDE Plasma’s spell-checking control module (`kcontrol/spellchecking`). It explains global default behavior for apps using Sonnet, available spell backend requirements, and user-facing options.

**Important symbols / configuration surface**  
- `<!ENTITY kappname "&sonnet;">` ties the document/app naming to Sonnet.  
- `lang="&language;"` + `<!ENTITY % Catalan "INCLUDE">` mark this as localized Catalan content in the KDE DocBook translation pipeline.  
- Metadata anchors versioning/context: date `8 d'abril de 2021`, release `Plasma 5.20`.  
- Documented settings: default language selection, automatic language detection, auto spell-check while typing, skip all-caps words, skip run-together words, and ignored-words list management (`Afegeix`, `Elimina`, `Aplica`, `Inicialitza`).

**Dependencies**  
- KDE DocBook toolchain (`kdedbx45.dtd`, KDE entity set like `&kde;`, `&sonnet;`, `&BER;`).  
- Sonnet framework and external spell engines mentioned in text: Aspell, Hspell, Hunspell, plus language dictionaries.

**Integration role in repository**  
- Acts as end-user help content (not runtime logic) for Plasma settings docs in Catalan.  
- Aligns UI behavior expectations across KDE applications that consume Sonnet defaults, while noting per-application override capability.

**Risks / maintenance concerns**  
- Potential drift risk: documented options/backends may become outdated if Sonnet UI, heuristics, or backend recommendations change after Plasma 5.20.  
- Localization quality risk: terminology consistency and grammar must stay aligned with current UI labels to avoid mismatch in help navigation.  
- External links (`aspell.net`, `hspell`, `hunspell.sourceforge.net`) may age or redirect over time.

**Study notes**  
- This file is descriptive documentation only; no executable code paths.  
- Useful cross-check targets for deeper research: Sonnet settings implementation, KCM spellchecking UI labels, and other locale variants to detect translation/version divergence.

