# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/splashscreen/index.docbook

Source group: `group-012278-02c4855de6ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/splashscreen/index.docbook`

### Purpose
Slovenian DocBook user documentation for the KDE Plasma **Splash Screen** settings module (`article id="splashscreen"`). It explains viewing installed splash themes, previewing them, and downloading new ones.

### Important symbols / configuration
- Doc type and entities:
  - `<!DOCTYPE article ... kdedbx45.dtd ...>`
  - `% Slovenian "INCLUDE"` and `lang="&language;"` indicate localized build context.
- Metadata:
  - Author: Anne‑Marie Mahfouf
  - Translator: Luka Puhar
  - `<date>08.04.2021</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
- UI labels documented (Slovenian):
  - `Predogled začetnega zaslona`
  - `Pridobi nove pozdravne zaslone ...`
  - `Namesti`
  - `Potrdi`
- Assets referenced:
  - `splash-main.png`
  - `get-new-theme.png`
- External service reference:
  - `https://store.kde.org`

### Dependencies
- KDE DocBook toolchain / DTD (`kdedbx45.dtd`).
- Entity definitions for shared KDE tokens (e.g., `&systemsettings;`, `&language;`).
- Screenshot image files must exist in expected doc asset paths.
- Network-backed “Get New…” flow depends on KDE Store availability.

### Integration role
Acts as localized end-user help under Plasma desktop docs (`po/sl/.../kcontrol/splashscreen`), likely surfaced in KDE Help/System Settings documentation builds. It mirrors UX flows of the splashscreen KCM and ties UI strings to user guidance.

### Risks
- Version drift: content is pinned to Plasma 5.20; UI text/behavior may differ in newer Plasma.
- Translation drift: Slovenian labels may desync from current UI strings.
- Broken docs rendering if image assets or entities are missing.
- External URL dependency (`store.kde.org`) may change behavior or availability.

### Study notes
- If auditing accuracy, compare documented button labels against current Slovenian `.po` UI strings.
- Verify screenshot relevance against current KCM layout.
- Check whether “Get New” dialog naming (`&systemsettings; ...`) still matches current product wording.

