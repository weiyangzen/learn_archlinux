# Research: sources/desktop/plasma-workspace/po/sl/docs/kcontrol/cursortheme/index.docbook

Source group: `group-013006-ad711cc2158e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/sl/docs/kcontrol/cursortheme/index.docbook`

### Purpose
Slovenian DocBook help page for the KDE Plasma `System Settings` cursor theme module (`Tema kazalke`). It documents user-facing actions: selecting/removing/installing cursor themes, cursor size selection, and launch-feedback behavior.

### Important symbols and configuration
- Root/article metadata:
  - `article id="cursortheme"` with `lang="&language;"`.
  - Date/version markers: `29.01.2023`, `Plasma 5.27`.
- DocBook/KDE entities and structure:
  - DTD: `dtd/kdedbx45.dtd`.
  - Entities/macros used: `&systemsettings;`, `&plasma;`, `&language;`.
- Section anchors:
  - `sect1 id="cursorthemes"`.
  - `sect2` ids: `cursorthememanagement`, `cursorsize`, `lauchfeedback` (note spelling).
- UI labels captured for translation consistency:
  - `Uporabi`, `Pridobi nove kazalke ...`, `Namesti iz datoteke...`,
  - `Velikost`, `Konfiguriraj povratne informacije o zagonu ...`,
  - `Ustavi animacijo po:`, `Omogoči animacijo`, etc.
- Screenshot assets referenced:
  - `main.png`, `get-new-stuff.png`, `cursor-size.png`, `launch-feedback.png`.

### Dependencies
- KDE DocBook toolchain and KDE-specific DTD/entity resolution.
- Localized documentation framework under `plasma-workspace/po/sl/docs/...`.
- Referenced links:
  - External: KDE UserBase page for creating cursor themes.
  - Internal help URI: `help:/plasma-desktop/panel.html`.

### Integration role
- Serves as localized in-app/manual help content for the Cursor Theme KCM in Plasma System Settings.
- Complements UI behavior documentation (including “Get New Stuff” flow and launch feedback options), helping Slovenian users understand configurable behavior that may vary by platform.

### Risks / maintenance concerns
- Anchor typo risk: `id="lauchfeedback"` likely intended as `launchfeedback`; could break expected anchor naming conventions.
- Minor text typos (e.g., `upravljalnka`) may reduce polish.
- Version drift risk: text is tied to Plasma 5.27; UI labels/options may diverge in later releases.
- Screenshot drift: image references can become outdated if UI changes.

### Study notes
- This is documentation/localization content only; no runtime logic.
- Good candidate for consistency checks against:
  1. Current KCM UI strings.
  2. Other locales’ `cursortheme/index.docbook`.
  3. Help anchor usage across cross-references.

