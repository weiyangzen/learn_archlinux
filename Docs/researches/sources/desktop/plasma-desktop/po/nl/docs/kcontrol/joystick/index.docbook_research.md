# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/joystick/index.docbook

Source group: `group-012164-d49999bcf5e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/nl/docs/kcontrol/joystick/index.docbook`

**Purpose**
- Dutch (`nl`) DocBook user documentation page for KDE Plasma’s joystick settings module (`kcm_joystick`).
- Explains how to inspect joystick input mapping and perform axis calibration in System Settings.

**Important symbols / configuration**
- Document type and localization setup:
  - `<!DOCTYPE article ... kdedbx45.dtd>` (KDE DocBook variant)
  - Entities: `%Dutch "INCLUDE"`, `%addindex "IGNORE"`, `lang="&language;"`
- Metadata:
  - `<article id="joystick">`
  - `<date>2015-04-09</date>`, `<releaseinfo>Plasma 5.3</releaseinfo>`
  - Keywords include `Systeeminstellingen`, `joystick`, `kalibreren`
- Main section:
  - `<sect1 id="kcm_joystick">` (ties doc to joystick KCM topic)
- UI labels documented (Dutch strings): `Apparaat`, `Positie`, `Knoppen`, `Assen`, `Kalibreren`, `Spoor tonen`, `INGEDRUKT`
- Screenshot assets referenced:
  - `joystick-main.png`
  - `joystick-calibration.png`

**Dependencies**
- KDE documentation toolchain supporting KDocBook 4.5-based DTD (`dtd/kdedbx45.dtd`).
- External entity `&Freek.de.Kruijf;` (translator/contributor entity defined elsewhere in doc set).
- Image files must exist in expected docs asset paths for rendered manuals.

**Integration role**
- Part of Plasma Desktop localized docs tree under `po/nl/docs/kcontrol/joystick`.
- Provides end-user guidance that complements the actual joystick KCM UI behavior (device selection, axis/button readout, calibration workflow).

**Risks / maintenance concerns**
- **UI drift risk:** Text is tied to specific labels and behavior from Plasma 5.3-era module; UI or workflow changes can make instructions stale.
- **Asset/link risk:** Missing or renamed screenshot files will degrade rendered documentation quality.
- **Localization consistency risk:** Dutch terms must stay synchronized with current UI translations to avoid user confusion.

**Study notes**
- This file is documentation-only (no executable logic), so review focus should be:
  - semantic accuracy vs current joystick KCM behavior,
  - correctness of localized UI terminology,
  - validity of DocBook structure/entities and screenshot references.

