# Research: sources/desktop/plasma-desktop/po/sr@latin/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012300-bf81dcd3bd19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/sr@latin/docs/kcontrol/spellchecking/index.docbook`

**Purpose**
- Serbian Latin (`sr@latin`) DocBook help article for KDE/Plasma spell-checking settings in System Settings (`kcontrol` docs).
- Explains global Sonnet spell-check defaults, behavior of key options, and ignore-list management in UI terms for end users.

**Important symbols / configuration**
- DocBook root: `<article id="spellchecking" lang="&language;">`.
- DTD/entity setup includes `Serbian-Latin` and several `kappname-*` entities for grammatical cases of “Sonnet” (`n/g/d/a/i/l`), indicating localization-aware inflection support.
- Metadata anchors version context: `<date>9. 4. 2015.</date>`, `<releaseinfo>Plasma 5.3</releaseinfo>`.
- Key documented options:
- `Podrazumevani jezik` (default language selection).
- `Automatsko otkrivanje jezika` (heuristic language auto-detection).
- `Automatska provera pravopisa podrazumevano uključena` (as-you-type spell checking).
- `Preskoči sve pisano velikim slovima` (skip all-caps words).
- `Preskoči spojeno napisane reči` (skip run-together/compound-like tokens).
- Ignore-list actions via `Dodaj`, `Ukloni`, `Primeni`, `Podrazumevano`.

**Dependencies**
- Doc system dependency on KDE DocBook DTD: `dtd/kdedbx45.dtd`.
- Runtime spellchecking stack described as Sonnet frontend plus backend engines/dictionaries:
- Aspell
- Hspell
- Hunspell
- External links to those projects are embedded as `ulink`.

**Integration role**
- Lives under localized Plasma desktop docs tree and serves as user-facing guidance for a shared KDE spell-check subsystem.
- Clarifies that these are global defaults but application-specific settings may override them, which is important for cross-app consistency expectations.

**Risks / maintenance concerns**
- Content is tied to Plasma 5.3 (2015); UI labels/workflow may drift in newer Plasma versions.
- External URLs may be outdated or moved.
- Potential translation drift if upstream option names/behavior changed and localized strings were not refreshed.
- Heuristic language-detection description may no longer fully match current Sonnet internals.

**Study notes**
- This file is documentation/localization, not executable logic; strongest research value is mapping UI terminology to Sonnet behavior and backend requirements.
- Useful cross-check targets for deeper study:
- Upstream English DocBook counterpart for semantic diffs.
- Current Sonnet/KCM implementation to validate option parity and label fidelity.


