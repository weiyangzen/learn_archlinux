# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/keys/index.docbook

Source group: `group-012171-81b31c34d922`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/nl/docs/kcontrol/keys/index.docbook`

**Purpose**
- Dutch (`nl`) DocBook user documentation for Plasma System Settings keyboard shortcuts module (`kcontrol/keys`).
- Explains concepts and UI flows: standard app shortcuts vs global shortcuts, searching bindings, adding/removing components, importing/exporting schemes, and assigning custom key combos.

**Important symbols / configuration**
- DocBook root and KDE DTD:
  - `<!DOCTYPE article PUBLIC "-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN" "dtd/kdedbx45.dtd">`
- Language/entity setup:
  - `<!ENTITY % Dutch "INCLUDE">` and `lang="&language;"`
- Document metadata:
  - `<date>2018-03-25</date>`, `<releaseinfo>Plasma 5.12</releaseinfo>`
- Internal section anchors used for navigation/linking:
  - `key-bindings`, `key-bindings-intro`, `key-bindings-standard`, `key-bindings-global`, `key-bindings-use-confkeys`
- UI/media references:
  - `list-add.png`, `remove.png`
- KDE doc entities/macros heavily used (`&plasma;`, `&systemsettings;`, `&Ctrl;`, `&Meta;`, author/mail entities).

**Dependencies**
- KDE DocBook toolchain and entity catalogs (for `&...;` expansions and localized boilerplate).
- DTD file `dtd/kdedbx45.dtd`.
- Referenced image assets must exist in the expected doc resource path.
- Terminology consistency with Plasma UI strings/translations.

**Integration role**
- Part of localized help content for Plasma desktop docs under `po/nl`.
- Feeds generated KDE Help/manual outputs; complements runtime UI by documenting shortcut behavior and configuration paths for Dutch users.

**Risks / maintenance concerns**
- Content staleness risk: explicitly targets Plasma 5.12 (2018); UI/options may differ in later Plasma versions.
- Translation quality risk: minor grammar/style issues and awkward phrasing indicate possible drift from source or aging translation.
- Asset/link risk: missing or moved icon files (`list-add.png`, `remove.png`) would break rendered documentation.
- Entity/DTD coupling: build/render failures if entity definitions or DTD paths change.

**Study notes**
- Treat as user-facing behavioral spec for shortcut UX at that release point, not current truth.
- When updating, validate against current System Settings pages (standard/global shortcuts, component management, Meta key behavior).
- Check this file alongside source-language original to detect translation drift before editing semantics.

