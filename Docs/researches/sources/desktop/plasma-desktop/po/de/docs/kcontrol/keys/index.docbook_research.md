# Research: sources/desktop/plasma-desktop/po/de/docs/kcontrol/keys/index.docbook

Source group: `group-012003-db3a47ba751c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/de/docs/kcontrol/keys/index.docbook`

**Purpose**
- German DocBook documentation page for Plasma System Settings keyboard shortcuts module (`keys`).
- Explains concepts and UI behavior for configuring standard and global shortcuts, including search, component selection, and assigning/removing keybindings.

**Important Symbols / Configuration**
- Document metadata:
  - `<article id="keys" lang="&language;">`
  - `<date>2018-03-25</date>`, `<releaseinfo>Plasma 5.12</releaseinfo>`
- Localization controls via DTD entities:
  - `<!ENTITY % German "INCLUDE">` indicates this is a German-language variant.
- Structured sections:
  - `key-bindings` (main)
  - `key-bindings-intro` (intro)
  - `key-bindings-use-globapp` (standard vs global)
  - `key-bindings-standard`, `key-bindings-global`, `key-bindings-use-confkeys` (UI-specific guidance)
- UI labels embedded as translatable doc text: `Aktionen`, `Kurzbefehl`, `Alternativ`, `Komponente`, `Datei`, `Standard`, `Benutzerdefiniert`.
- Icon/image refs used in docs:
  - `list-add.png`, `remove.png`.

**Dependencies**
- KDE DocBook DTD: `dtd/kdedbx45.dtd`.
- KDE entity set/macros used throughout (`&plasma;`, `&Ctrl;`, `&Meta;`, `&kde;`, `&etc;`, etc.), implying shared entity definitions from KDE docs toolchain.
- Referenced image assets must exist in the documentation resource path for proper rendering.

**Integration Role**
- Lives under `po/de/docs/...`, so this is part of localized documentation packaging (German translation) rather than application runtime logic.
- Supports KDE Help/Docs output for the keyboard shortcuts KCM; keeps German users aligned with shortcut configuration UX.

**Risks**
- **Staleness risk:** Content tied to Plasma 5.12 UI; labels/flows may drift in newer Plasma versions.
- **Localization consistency risk:** UI term changes in source docs can desync this translation.
- **Build/render risk:** Missing entities or image assets (`list-add.png`, `remove.png`) can break doc generation/display.
- **Terminology quality risk:** Mixed terms (`Tastenzuordnung`, `Tastenkürzel`, `Kurzbefehl`) may reduce consistency for readers/translators.

**Study Notes**
- Good reference for shortcut taxonomy in KDE docs: “standard” vs “global” is the key conceptual split.
- Useful map of expected KCM affordances: searchable action list, per-component global shortcuts, import/export/remove schema, primary + alternative bindings.
- If researching behavior vs docs, cross-check this text against current KCM UI and upstream English source to identify translation/UI drift.

