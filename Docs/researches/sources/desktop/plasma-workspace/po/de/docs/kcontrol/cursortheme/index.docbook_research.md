# Research: sources/desktop/plasma-workspace/po/de/docs/kcontrol/cursortheme/index.docbook

Source group: `group-012757-f358062a81cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/de/docs/kcontrol/cursortheme/index.docbook`

### Purpose
German DocBook user documentation for the KDE Plasma `System Settings` cursor theme module (`cursortheme`). It explains how users select, size, install, download, and remove mouse cursor themes.

### Important symbols / configuration
- `<!DOCTYPE ... kdedbx45.dtd>`: KDE DocBook 4.5-based DTD requirement.
- Entity toggles in internal subset:
  - `% German "INCLUDE"` (language-selection switch in template comment).
  - `% addindex "IGNORE"`.
- `<article id="cursortheme" lang="&language;">`: binds doc identity and language via shared entity.
- Metadata:
  - `<date>2021-04-07</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- UI labels captured in German, e.g. `Größe`, `Aus Datei installieren`, `Neue Zeiger holen ...`.
- External link: KDE UserBase page about creating custom cursor themes.

### Dependencies
- KDE documentation entity set (author/mail/systemsettings/language entities such as `&Mike.McBride;`, `&systemsettings;`, `&language;`).
- KDE DocBook DTD file `dtd/kdedbx45.dtd`.
- Runtime conceptual dependency on Plasma cursor-theme management features (preview list, delete button, size options, Get New dialog).

### Integration role
- Part of localized (`po/de`) end-user documentation tree for Plasma Workspace.
- Supplies German help content corresponding to the cursor-theme KCM/module in System Settings.
- Likely consumed by KDE doc build/help systems alongside other language variants.

### Risks / maintenance concerns
- Version drift risk: text references Plasma 5.20 and may lag current UI/behavior.
- Terminology consistency risk across localized docs (`mouse`/`cursor` keywords include English terms).
- Feature-availability caveat (“not available on all systems”) is broad; may need clearer platform-specific detail if upstream changes.
- External URL durability risk (UserBase page path/language behavior could change).

### Study notes
- This is documentation-only, not implementation logic.
- Useful anchor for mapping UI strings/features expected by users in German.
- When auditing docs vs code, verify:
  1. Delete behavior (default theme non-removable).
  2. Size availability per theme hover behavior.
  3. Presence/naming of “Get New Cursors” download dialog and install-from-file flow.

