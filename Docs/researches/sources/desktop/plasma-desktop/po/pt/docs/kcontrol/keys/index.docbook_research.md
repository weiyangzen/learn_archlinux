# Research: sources/desktop/plasma-desktop/po/pt/docs/kcontrol/keys/index.docbook

Source group: `group-012198-0c60a036f0a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt/docs/kcontrol/keys/index.docbook`

### Purpose
Portuguese (`pt`) DocBook article for KDE/Plasma documentation of keyboard shortcut configuration in System Settings (`kcontrol/keys`). It explains:
- Why keyboard shortcuts matter
- Difference between standard/application shortcuts and global shortcuts
- How to search, assign, reset, import/export, and clear shortcuts

### Important Symbols / Configuration
- Doc type and language wiring:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entity toggle: `<!ENTITY % Portuguese "INCLUDE">` and `lang="&language;"`
- Document identity/versioning:
  - `<article id="keys">`
  - `<date>2016-09-17</date>`
  - `<releaseinfo>Plasma 5.8</releaseinfo>`
- Structured UI docs:
  - Sections: `key-bindings`, `key-bindings-standard`, `key-bindings-global`, `key-bindings-use-confkeys`
  - UI tags: `<guilabel>`, `<guibutton>`, `<guimenuitem>`, `<keycombo>`, `<keysym>`
- Referenced UI assets:
  - `list-add.png`, `remove.png`

### Dependencies
- KDE DocBook toolchain (`kdedbx45.dtd`) and entity system (`&plasma;`, `&systemsettings;`, `&Ctrl;`, etc.)
- Shared KDE doc entities for author macros (`&Mike.McBride;`, etc.)
- Localized docs build/import flow under `po/pt/...`
- Image assets must exist and be packaged with docs

### Integration Role
- Functions as localized end-user help content for Plasma keyboard shortcut settings.
- Mirrors/derives from canonical upstream English structure while providing Portuguese translation.
- Connects UI documentation to actual System Settings modules (standard/global shortcuts and component-level management).

### Risks
- **Staleness risk:** content targets Plasma 5.8; UI/behavior in newer Plasma versions may differ.
- **Localization drift:** translated strings may diverge from current source docs or current UI labels.
- **Asset/link risk:** missing `list-add.png` / `remove.png` or renamed labels can break clarity/build validation.
- **Terminology consistency:** mixed wording (`Atalhos-Padrão`, `globais`, `standard`) may create minor UX inconsistency.

### Study Notes
- Useful file for understanding KDE doc localization conventions (entities, section IDs, UI semantic tags).
- Good reference for shortcut model in Plasma docs: action-to-key mapping, default vs custom vs alternative bindings, and component-scoped global shortcuts.
- If auditing docs quality, compare this file against current English source and current Plasma UI to identify version drift quickly.

