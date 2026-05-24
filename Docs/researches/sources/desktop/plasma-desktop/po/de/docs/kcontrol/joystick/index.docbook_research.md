# Research: sources/desktop/plasma-desktop/po/de/docs/kcontrol/joystick/index.docbook

Source group: `group-011997-a1edf6761cd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/de/docs/kcontrol/joystick/index.docbook`

**Purpose**
- German DocBook user documentation for KDE/Plasma joystick (game controller) settings module.
- Explains calibration workflow and UI interpretation (device selection, axis position, button states, axis values).

**Important symbols / configuration**
- Root: `<article id="joystick" lang="&language;">`
- Doc type: KDE DocBook XML 4.5 variant (`dtd/kdedbx45.dtd`).
- Entity flags:
  - `addindex` set to `IGNORE`
  - `German` set to `INCLUDE`
- Section anchor: `<sect1 id="kcm_joystick">` (likely maps to KCM joystick help topic).
- Metadata:
  - Date `2015-04-09`
  - Release `Plasma 5.3`
  - Translator credit and German keyword set.
- UI labels documented: `Gerät`, `Position`, `Bedienknöpfe`, `Achsen`, `Einstellen/Kalibrieren`, button `Kalibrieren`, option `Spur anzeigen`.

**Dependencies**
- Depends on KDE DocBook DTD and entity resolution (`&language;`).
- References image assets:
  - `joystick-main.png`
  - `joystick-calibration.png`
- Uses KDE help/doc toolchain conventions (IDs, guilabel/guibutton markup, screenshots).

**Integration role**
- Part of localized (`po/de`) end-user docs for Plasma Desktop control modules.
- Provides in-app/help-center guidance for joystick calibration and logical mapping verification.
- Acts as German translation layer of an upstream/base joystick KCM doc.

**Risks / maintenance concerns**
- Release/version is old (`Plasma 5.3`), so UI text/screenshots may drift from current Plasma behavior.
- Hardcoded screenshot filenames can break rendering if assets are moved/renamed.
- Minor wording/grammar issues in German text may reduce clarity (e.g., typo-like phrasing around calibration dialog).

**Study notes**
- For source research, pair with:
  - original (likely English) joystick doc to detect translation drift,
  - current KCM joystick UI for label parity,
  - packaging path for screenshot assets to confirm they ship with docs.
- No executable logic here; risk is documentation accuracy, not runtime behavior.

