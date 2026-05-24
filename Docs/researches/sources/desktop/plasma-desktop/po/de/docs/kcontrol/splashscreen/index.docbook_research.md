# Research: sources/desktop/plasma-desktop/po/de/docs/kcontrol/splashscreen/index.docbook

Source group: `group-012009-a6e20b9ab8a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/de/docs/kcontrol/splashscreen/index.docbook`

**Purpose**
- German DocBook user documentation for KDE Plasma’s **Splash Screen** System Settings module (`article id="splashscreen"`).
- Explains previewing installed splash themes, downloading new ones, and applying a selected theme.

**Important symbols / configuration**
- DocBook setup:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entity flags: `% addindex "IGNORE"`, `% German "INCLUDE"`.
- Document metadata:
  - `<title>Startbildschirm</title>`
  - `<date>2021-04-08</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
  - Translator credit (`Burkhard Lück`) and author credit (`Anne‑Marie Mahfouf`).
- UI strings and flow captured via `<guilabel>` / `<guibutton>`:
  - `Neue Startbildschirme holen ...`
  - `Vorschau für den Startbildschirm`
  - `Installieren`, `Anwenden`.
- External link:
  - `https://store.kde.org` (theme download source).
- Screenshot assets referenced:
  - `splash-main.png`
  - `get-new-theme.png`.

**Dependencies**
- KDE DocBook toolchain and KDE-specific DTD/entity resolution.
- Localized entity definitions (`&language;`, `&Anne-Marie.Mahfouf.mail;`) from shared docs infrastructure.
- Local image files listed in `fileref`.
- Runtime feature dependency described in text: internet connectivity for fetching new themes.

**Integration role**
- Part of German localization tree under `po/de/docs/kcontrol/splashscreen`.
- Serves as end-user help content bundled with Plasma desktop documentation for the splashscreen KCM.

**Risks / maintenance concerns**
- Version drift risk: content is tagged Plasma 5.20; UI labels/workflow may differ in newer Plasma versions.
- External service/link dependency (`store.kde.org`) may change behavior or branding.
- Screenshot staleness can cause mismatch with current UI.
- Entity/DTD resolution failures would break doc build if shared definitions move.

**Study notes**
- This file is translation-facing and UX-instructional, not executable logic.
- For updates, verify:
  1. current KCM button labels/flow,
  2. screenshot relevance,
  3. whether store/download mechanism still matches described steps.

