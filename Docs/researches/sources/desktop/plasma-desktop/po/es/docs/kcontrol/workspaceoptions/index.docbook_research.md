# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/workspaceoptions/index.docbook

Source group: `group-012039-e57205685737`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/workspaceoptions/index.docbook`

**Purpose**
- Spanish DocBook user documentation for KDE Plasma “Comportamiento general” (workspace behavior) settings in System Settings.
- Describes end-user effects of toggles/options, not implementation logic.

**Important symbols/configuration surfaced**
- Doc metadata: `<date>2023-01-30</date>`, `<releaseinfo>&plasma; 5.27</releaseinfo>`.
- Localization/entity setup: `<!ENTITY % Spanish "INCLUDE">`, `lang="&language;"`, and reusable entity `&plasma;`.
- UI behavior options documented include:
  - Plasma tooltips and OSD state messages.
  - Animation speed (`Baja` → `Instantánea`).
  - Single-click open vs double-click open (files/folders).
  - Scrollbar click behavior (page jump vs jump-to-click-position).
  - Middle-click paste selected text.
  - Tablet mode policy: auto / always / never.

**Dependencies**
- KDE DocBook DTD: `dtd/kdedbx45.dtd`.
- KDE documentation entity system (e.g., `&plasma;`, author entities like `&Burkhard.Lueck;`).
- Translation pipeline for `po/es/docs/...` content.

**Integration role**
- Feeds localized KDE Help/System Settings docs for Plasma Desktop.
- Acts as UX contract text for Spanish-speaking users: explains expected interaction semantics for core workspace options.

**Risks**
- Translation drift if UI labels/options change in Plasma but this doc is not updated.
- Behavior-description mismatch risk across versions beyond Plasma 5.27.
- Ambiguity risk for clipboard wording (“portapapeles” vs X11 primary selection behavior) if backend behavior differs by session/protocol.

**Study notes**
- This file is documentation-only; no config keys, DBus interfaces, or source symbols are present.
- For implementation mapping, next artifacts to inspect are the corresponding KCM source and defaults schemas that back these labels/options.

