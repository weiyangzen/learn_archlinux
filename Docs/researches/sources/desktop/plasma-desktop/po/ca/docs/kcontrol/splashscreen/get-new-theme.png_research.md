# Research: sources/desktop/plasma-desktop/po/ca/docs/kcontrol/splashscreen/get-new-theme.png

Source group: `group-011977-83ff72af34ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/ca/docs/kcontrol/splashscreen/get-new-theme.png`
- **Purpose**: Binary PNG screenshot used in the Catalan splashscreen help page, specifically for the “install new theme” flow.
- **Important symbols/configuration**: No code symbols; this is an image asset referenced by DocBook via `fileref="get-new-theme.png"`.
- **Dependencies**: Depends on the DocBook page to reference it; otherwise standalone binary media.
- **Integration role**: Visual support for the “Obtén pantalles noves de presentació...” section so users can recognize the download/install dialog.
- **Risks**:
  - Binary-only asset: difficult to review changes in text diffs.
  - UI screenshot can become stale as KDE Store dialog/design changes.
  - No machine-readable semantic metadata beyond being embedded with nearby text in DocBook.
- **Study notes**: Treat as documentation media, not executable content; verify visually when updating related docs.

---

### FILE: `sources/desktop/plasma-desktop/po/ca/docs/kcontrol/splashscreen/index.docbook`
- **Purpose**: Catalan DocBook manual page for KDE Plasma System Settings splash screen module.
- **Important symbols/configuration**:
  - `<article id="splashscreen" lang="&language;">`
  - DTD: `dtd/kdedbx45.dtd`
  - Entity toggles:
    - `<!ENTITY % addindex "IGNORE">`
    - `<!ENTITY % Catalan "INCLUDE">`
  - Metadata:
    - Date: `8 d'abril de 2021`
    - Release: `Plasma 5.20`
  - Screenshot bindings:
    - `fileref="splash-main.png"`
    - `fileref="get-new-theme.png"`
  - External link: `https://store.kde.org`
  - Uses shared entities like `&traductor.Antoni.Bella;`, `&Anne-Marie.Mahfouf.mail;`, `&systemsettings;`.
- **Dependencies**:
  - KDE DocBook toolchain + KDE DTD/entities.
  - Local image assets in same folder.
  - External KDE Store URL (informational dependency).
- **Integration role**:
  - End-user help content for splash theme selection/preview/apply/download in System Settings.
  - Localization layer (`po/ca/...`) for Catalan documentation output.
- **Risks**:
  - **Staleness**: release marked Plasma 5.20; UI/behavior may have changed.
  - **Terminology inconsistency**: text says “llista de temes d’emoticones” while context is splash themes (possible copy/edit error).
  - **Entity fragility**: broken shared entities/DTD will fail build/render.
  - **External link drift**: store URL/content may change.
- **Study notes**:
  - Best verification path: build docs and validate entity resolution + screenshot rendering.
  - If updating behavior text, sync with actual System Settings UX and screenshot assets.

---

### FILE: `sources/desktop/plasma-desktop/po/ca/docs/kcontrol/splashscreen/splash-main.png`
- **Purpose**: Main PNG screenshot showing the splashscreen configuration module UI.
- **Important symbols/configuration**: Referenced by DocBook with `fileref="splash-main.png"`; no executable symbols.
- **Dependencies**: Consumed by the DocBook page; otherwise static media file.
- **Integration role**: Primary visual for the module overview section (“vista prèvia de les pantalles...”).
- **Risks**:
  - Screenshot likely to age as Plasma UI evolves.
  - Binary diffs are hard to audit in code review.
  - Mismatch risk between text instructions and shown UI state/version.
- **Study notes**: Keep screenshot updates coupled with text updates to avoid documentation drift.

