# Research: sources/desktop/plasma-desktop/po/it/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012125-c141d8940245`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/it/docs/kcontrol/spellchecking/index.docbook`

**Purpose**
- Italian DocBook manual page for KDE Plasma spell-checking settings (`kcontrol/spellchecking`), documenting default Sonnet behavior and user-facing options in System Settings.
- Acts as localized end-user documentation, not executable logic.

**Important symbols / configuration surfaced**
- Doc identity and localization:
  - `article id="spellchecking"`, `lang="&language;"`
  - Entity toggles: `% Italian "INCLUDE"`, `kappname "&sonnet;"`
- Version metadata:
  - `<date>08/04/2021</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Key configurable options described:
  - Default language (`Lingua predefinita`)
  - Auto language detection
  - Automatic spell check while typing
  - Skip all-uppercase words
  - Skip run-together/compound consecutive words
  - Ignored-words list management (`Aggiungi`, `Rimuovi`, `Applica`, `Valori predefiniti`)

**Dependencies**
- DocBook KDE DTD: `dtd/kdedbx45.dtd`
- KDE documentation entity set (`&kde;`, `&sonnet;`, `&LMB;`, etc.)
- External spell engines referenced for user setup context: Aspell, Hspell, ISpell, Hunspell (+ language dictionaries)

**Integration role**
- Part of `po/it` localized docs pipeline for Plasma Desktop; integrated into generated KDE Help/System Settings documentation for Italian users.
- Describes defaults used across KDE apps via Sonnet, while noting app-level overrides are possible.

**Risks / maintenance concerns**
- Potential drift against current Plasma/Sonnet UI and behavior (documented for Plasma 5.20, dated 2021).
- Some external links use `http` and may be outdated or redirect.
- Translation maintenance risk if upstream source changed and Italian text is not synchronized.

**Study notes**
- This file is documentation-focused but useful for mapping expected UX semantics of spell-check settings.
- If validating runtime behavior, compare against current Sonnet/KCM implementation and newer localized docs to detect option renames or removed controls.

