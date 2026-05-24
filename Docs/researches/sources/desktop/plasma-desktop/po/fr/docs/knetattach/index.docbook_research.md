# Research: sources/desktop/plasma-desktop/po/fr/docs/knetattach/index.docbook

Source group: `group-012064-16143218ab05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/fr/docs/knetattach/index.docbook`

### Purpose
French DocBook manual for `knetattach` (Network Folder Wizard) in KDE/Plasma docs.  
It explains supported remote protocols, wizard fields, and a walkthrough for accessing network folders via `remote:/` in Konqueror/Dolphin.

### Important symbols / configuration
- Doc type and KDE docs DTD:
  - `<!DOCTYPE book PUBLIC "-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN" ...>`
- Key entities:
  - `kappname` -> `&knetattach;`
  - `package` -> `kdebase` (legacy note in comment says it likely came from kdebase)
  - `%French "INCLUDE"` for localization layer
- Metadata:
  - `<date>10-04-2015</date>`
  - `<releaseinfo>Plasma 5.3</releaseinfo>`
- Structure:
  - Chapters: `introduction`, `using-knetattach`, `knetattach-walkthrough`, `credits`
  - Uses glossary-like `variablelist` for wizard fields (`Nom`, `Utilisateur`, `Serveur`, `Port`, etc.)
- Assets referenced:
  - `screenshot.png`, `screenshot1.png`, `screenshot2.png`, `screenshot3.png`, `screenshot4.png`

### Dependencies
- KDE documentation entity sets (`general.entities`, language user entities via `&language;` and named author/license entities).
- KDE DocBook toolchain (`kdedbx45.dtd`) for validation/build.
- Image files must exist at expected relative paths for rendered docs.

### Integration role
- Localized (`fr`) end-user documentation within Plasma desktop docs tree.
- Connects UI behavior in Dolphin/Konqueror (`remote:/`, “Réseau”, “Ajouter un dossier réseau”) to user-facing help content.
- Serves as translation + adaptation of upstream/manual content rather than executable code.

### Risks / maintenance concerns
- Potential staleness:
  - Comments mention KDE4 transition and “no application any more,” while releaseinfo is Plasma 5.3.
  - Protocol/UI behavior may have changed in newer Plasma versions.
- Legacy package tag `kdebase` may be historically correct but organizationally outdated.
- Typographic/grammar issues in French text (minor quality risk for localization polish).
- Broken-doc risk if screenshot assets are missing or renamed.
- Entity dependency fragility: missing entity definitions will break build/preview.

### Study notes
- This file is documentation-only; no runtime logic.
- For future audits, verify:
  1. `knetattach` current availability and UI entry points in modern Plasma.
  2. `remote:/` workflow accuracy in current Dolphin.
  3. Presence and correctness of referenced screenshots.
  4. Consistency of metadata (`releaseinfo`, package naming) with repository standards.

