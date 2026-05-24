# Research: sources/desktop/plasma-desktop/po/ca/docs/kcontrol/paths/index.docbook

Source group: `group-011972-7c53e50ba664`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ca/docs/kcontrol/paths/index.docbook`

- **Purpose:** Catalan DocBook article for the Plasma “Paths/Locations” KCM, explaining configurable user directories (Desktop, Documents, Downloads, Videos, Images, Music) and apply-time behavior.
- **Important symbols/configuration:**
  - `<!DOCTYPE ... "dtd/kdedbx45.dtd">` ties it to KDE’s DocBook toolchain.
  - Entities: `% Catalan "INCLUDE"`, `lang="&language;"`, `&plasma;`, `&kde;`, `&traductor.Antoni.Bella;`.
  - Metadata anchors scope/version: date `5 de setembre de 2021`, `releaseinfo` = `Plasma 5.22`.
  - UI semantics are encoded with `<guilabel>`, `<guibutton>Aplica</guibutton>`, `<variablelist>`.
  - Screenshot dependency via `<imagedata fileref="paths.png" format="PNG"/>`.
- **Dependencies:** KDE DocBook DTD/entities, translation entity catalogs, and local image asset `paths.png`.
- **Integration role:** Localized end-user documentation under `po/ca/docs/kcontrol/paths`, consumed by KDE documentation build/help systems for Plasma Desktop.
- **Risks:**
  - Version drift: text targets Plasma 5.22; current UI/behavior may differ.
  - Behavioral claim risk: automounted-drive restriction may have changed in newer Plasma/KIO.
  - Asset coupling: missing/renamed `paths.png` breaks screenshot rendering in built docs.
- **Study notes:** Compare with upstream English source for translation/update drift; verify this KCM still maps to XDG user dirs and still offers the “move contents vs. keep files” apply dialog.

## FILE: `sources/desktop/plasma-desktop/po/ca/docs/kcontrol/paths/paths.png`

- **Purpose:** Screenshot asset referenced by the DocBook page to visually show the Paths KCM configuration UI.
- **Important symbols/configuration:**
  - Valid PNG structure is visible (`PNG` signature, `IHDR`, `pHYs`, `IDAT`, `IEND`).
  - `IHDR` indicates 8-bit RGBA PNG (`08 06`), suitable for UI screenshots with full color and alpha.
  - `pHYs` chunk exists (pixel density metadata present).
- **Dependencies:** Loaded by `index.docbook` through `fileref="paths.png"`; otherwise standalone binary asset.
- **Integration role:** Documentation illustration for the Catalan page; complements textual path-setting instructions.
- **Risks:**
  - Screenshot staleness vs. current Plasma UI can mislead users even if text is correct.
  - Binary asset size/noise in source control; harder to diff-review than text.
  - If image language/theme differs from text, localization clarity drops.
- **Study notes:** Validate file integrity with PNG tooling during audits, and periodically refresh screenshot when KCM layout/labels change.

