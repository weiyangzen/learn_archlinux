# Research: sources/desktop/plasma-desktop/po/de/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012008-6b8151958cb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/de/docs/kcontrol/spellchecking/index.docbook`

- **Purpose**
  - German DocBook user documentation for KDE Plasma’s spell-checking control module (Sonnet-backed defaults).
  - Explains global spell-check defaults, language/dictionary selection, behavior toggles, and ignored-words list management.

- **Important symbols / configuration**
  - DocBook/ENTITY setup:
    - `<!DOCTYPE ... kdedbx45.dtd>`
    - `%German "INCLUDE"` language switch pattern
    - `kappname` mapped to `&sonnet;`
  - Document metadata:
    - `article id="spellchecking"`, title *Rechtschreibprüfung*
    - `date` `2021-04-08`, `releaseinfo` `Plasma 5.20`
  - User-facing options documented via `<guilabel>`:
    - Auto language detection
    - Automatic spell checking by default
    - Skip all-uppercase words
    - Skip/run behavior for compound words
  - Ignored-word workflow:
    - Add/remove words, apply/reset actions.

- **Dependencies**
  - KDE DocBook toolchain and KDE entity catalogs (`&kde;`, `&sonnet;`, `&LMBn;`, etc.).
  - References external spell engines/dictionaries: Aspell, Hspell, Hunspell (runtime dependency context, documented for users).
  - External links include legacy `http` URLs (Aspell/Hspell).

- **Integration role**
  - Lives under `po/de/docs/...`: localized documentation consumed by KDE documentation/help packaging for German users.
  - Serves as translation/localization layer of upstream spellchecking module docs, not executable logic.

- **Risks / quality concerns**
  - **Staleness risk**: metadata targets Plasma 5.20; UI/options may have changed.
  - **Link hygiene**: some external links use `http` and may be outdated.
  - **Semantic/translation ambiguity**: compound-word option text appears internally inconsistent (label says “überspringen”, paragraph describes words being treated as errors).
  - **Minor language quality issues**: some grammar/wording inconsistencies may reduce clarity.

- **Study notes**
  - No concrete config keys or storage paths are documented here; this is descriptive UI help text.
  - For validation, compare with current upstream English source and current Sonnet/KCM behavior to detect drift in option semantics and labels.

