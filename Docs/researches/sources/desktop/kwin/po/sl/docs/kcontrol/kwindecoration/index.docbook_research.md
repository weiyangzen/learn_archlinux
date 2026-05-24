# Research: sources/desktop/kwin/po/sl/docs/kcontrol/kwindecoration/index.docbook

Source group: `group-011157-5bb3db245baa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/sl/docs/kcontrol/kwindecoration/index.docbook`

### Purpose
Slovenian DocBook help page for KDE System Settings module **KWin Window Decorations**. It explains how users choose decoration themes, configure per-theme options, and arrange titlebar buttons.

### Important symbols / configuration
- Root metadata:
  - `<article id="kwindecoration" lang="&language;">`
  - `<date>09.04.2021</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`
- Localization/DocBook setup:
  - DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - Entities: `% Slovenian "INCLUDE"`, `% addindex "IGNORE"`
- Main content sections:
  - `<sect1 id="window-deco">` with subsections:
    - `Dekoracija oken` (theme selection, download new decorations)
    - `Dekoracija` (style-specific options dialog)
    - `Gumbi naslovne vrstice` (drag/drop titlebar button layout)
- Referenced UI labels/features:
  - `Pridobi nove dekoracije oken`
  - Breeze (`Vetrič`) as default style
  - Per-window behavior note via `Ročno nastavljanje oken`
  - Tooltip/double-click menu close options
- Assets/links:
  - Images: `main.png`, `configure.png`, `decoration.png`, `button.png`
  - Internal help link: `help:/kcontrol/windowspecific` (Window Rules)
  - External dev link: `https://develop.kde.org/docs/extend/plasma/aurorae/`

### Dependencies
- KDE DocBook toolchain and entity catalog (e.g., `&systemsettings;`, `&eg;`, `&language;`).
- Localized image assets referenced by `fileref`.
- KDE HelpCenter URL scheme (`help:/...`) for cross-module navigation.

### Integration role
Part of KWin’s `po/sl` documentation set; integrates with KDE Help/System Settings so Slovenian users get localized guidance for the Window Decorations KCM, including accessibility-oriented border-size guidance and links to related modules.

### Risks
- **Version drift**: content targets Plasma 5.21; UI/options may differ in newer Plasma.
- **Translation drift**: Slovenian labels can become inconsistent with current UI strings.
- **Link drift**: external Aurorae developer URL may change.
- **Screenshot mismatch**: referenced PNGs may not match modern UI, reducing usability.
- **Entity fragility**: unresolved entities/macros will break build/rendering.

### Study notes
- Verify against current upstream English source to detect outdated behavior/text.
- Cross-check mentioned UI options against current KWin decoration KCM.
- Validate that all `fileref` images exist and render in generated help output.
- Confirm `help:/kcontrol/windowspecific` still resolves correctly in current KDE docs.

