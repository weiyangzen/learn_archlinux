# Research: sources/desktop/plasma-workspace/po/sv/docs/kcontrol/icons/index.docbook

Source group: `group-013040-d66bcb93ec31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/sv/docs/kcontrol/icons/index.docbook`

**Purpose**
- Swedish DocBook help article for KDE Plasma’s Icons settings module (`kcontrol`/System Settings).
- Explains user workflows: choose/install icon themes, set per-context icon sizes, remove themes.

**Important symbols and configuration**
- Doc type and language wiring:
  - `<!DOCTYPE ... "dtd/kdedbx45.dtd">`
  - `<!ENTITY % Swedish "INCLUDE">` (language switch)
  - `<article id="icons" lang="&language;">`
- Metadata anchors version/time scope:
  - `<date>2021-04-09</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- KDE entity usage indicates shared doc infrastructure: `&plasma;`, `&dolphin;`, author/mail entities.
- UI labels documented in Swedish:
  - `Anpassa ikonstorlekar`
  - `Hämta nya ikoner...`
  - `Installera från fil...`
  - `Verkställ`, `Installera`, `Stäng`, `Öppna`
- Referenced media assets: `main.png`, `use-of-icons.png`, `get-new-theme.png`, overlay icons (`edit-delete.png`, `edit-undo.png`).
- External source for downloadable themes: `https://store.kde.org/`.

**Dependencies**
- KDE DocBook DTD/entity stack (`kdedbx45.dtd` and global entity definitions).
- Local image files referenced by `fileref`.
- KDE Store network access for the “Get New Icons” flow (as documented behavior).

**Integration role**
- Lives under `po/sv/docs`, so it is part of Swedish localized end-user documentation for `plasma-workspace`.
- Bridges UI behavior and user expectations for icon-theme management (including delete/undo/apply semantics).

**Risks**
- Version drift: text targets Plasma 5.20; UI/theme availability may differ in newer Plasma.
- Localization drift: button/label wording can desync from actual Swedish UI strings.
- Theme examples may age (e.g., listed default themes can change).
- External link dependency (`store.kde.org`) may change behavior or availability.

**Study notes**
- The document clearly captures the state model for deletion: mark theme for removal, undo possible until `Verkställ`, then irreversible.
- Good candidate for cross-check against current KCM UI and screenshots during modernization updates.


