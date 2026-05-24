# Research: sources/desktop/plasma-desktop/po/sr@latin/docs/knetattach/index.docbook

Source group: `group-012301-ee0690a42f48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sr@latin/docs/knetattach/index.docbook`

### Purpose
Serbian Latin DocBook manual for KDE’s `knetattach` (Network Folder Wizard, localized as **K‑mrežohvat**). It documents how users add remote folders (WebDAV, FTP, Samba, SSH), access them via `remote:/`, and navigate integration points in KDE file managers.

### Important Symbols / Configuration
- Doc type and KDE DocBook variant:
  - `<!DOCTYPE book PUBLIC "-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN" ...>`
- Localization/entity setup:
  - `% Serbian-Latin "INCLUDE"` enables Serbian Latin entity set.
  - App-name grammatical entities: `kappname-n/g/d/a/i/l` for localized inflection reuse.
  - `package` entity is set to `kdebase` (legacy package naming).
- Document metadata:
  - `<date>10. 4. 2015.</date>`
  - `<releaseinfo>Plasma 5.3</releaseinfo>`
- Content structure:
  - Chapters: introduction, usage, walkthrough, credits/license.
  - Uses screenshots (`screenshot.png`, `screenshot1.png` … `screenshot4.png`).
  - Ends with `&documentation.index;` index generation hook.

### Dependencies
- KDE documentation toolchain expecting:
  - `dtd/kdedbx45.dtd`
  - shared entities (`&language;`, `&FDLNotice;`, `&underFDL;`, `&underGPL;`, author mail entities).
- Image assets referenced by `fileref` must exist in the corresponding doc resource path.
- Runtime concepts described depend on KDE components (`Dolphin`, `Konqueror`, Places panel, `remote:/` virtual location).

### Integration Role
- Serves as localized end-user help bundled with Plasma/KDE docs for Serbian Latin users.
- Connects UI strings/workflow to KDE network browsing UX (`Mreža` in Places, “Add Network Folder” flow).
- Acts as translation-layer documentation rather than source code logic; supports discoverability and user onboarding.

### Risks
- Potential staleness: references to old packaging (`kdebase`) and Plasma 5.3-era behavior.
- UI drift risk: documented labels/steps/screenshots may diverge from newer Dolphin/Konqueror interfaces.
- Localization consistency risk if app naming/entities diverge from current upstream naming conventions.
- Broken-doc risk if referenced screenshots or shared entities are missing during doc build.

### Study Notes
- This is a pure documentation-localization artifact; no executable behavior is defined here.
- For source research, map this file to:
  1. upstream `knetattach` functionality docs in other locales,
  2. current KDE Help build system entity resolution,
  3. present-day UI flow for `remote:/` to assess documentation drift.


