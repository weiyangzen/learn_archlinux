# Research: sources/desktop/plasma-desktop/po/pt/docs/kfontview/index.docbook

Source group: `group-012205-59cd9d15a7f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt/docs/kfontview/index.docbook`

### Purpose
Portuguese (`pt`) DocBook user manual page for **KFontview** (font viewer/installer), describing supported font formats, preview modes, Unicode inspection, and install flow (personal vs system-wide).

### Important symbols/configuration
- **DocBook setup**:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">` (KDE DocBook variant)
  - Entities: `kfontview`, `kappname`, `package`, `%Portuguese "INCLUDE"`.
- **Article metadata**:
  - `article id="kfontview" lang="&language;"`
  - Date `2015-04-10`, `releaseinfo` = `Plasma 5.3`.
- **Functional content captured**:
  - Supported formats: `.ttf`, `.otf`, Type1 (`.pfb/.pfm/.pfa/.afm`), `.bdf`, `.pcf`.
  - Preview modes: Normal, All Characters, Unicode Block, Unicode Script/“Programa Unicode”, custom preview text.
  - Install action via `Instalar` button; per-user or system-wide (admin required).
- **Assets/links**:
  - Screenshot reference: `kfontview.png`.
  - Internal help link: `help:/kcontrol/fontinst/index.html`.

### Dependencies
- KDE documentation toolchain and shared entity definitions (`&language;`, `&Windows;`, `&UNIX;`, etc.).
- KDE app/module naming conventions (`systemsettings`, font installer module).
- Localized screenshot asset availability.

### Integration role
This file is part of localized KDE desktop documentation, supplying Portuguese help content for KFontview and likely compiled into KDE Help Center/docs packages.

### Risks / quality flags
- **Staleness risk**: metadata is from 2015 (Plasma 5.3); UI/module paths may have changed.
- **Terminology inconsistency**: mentions “Programa Unicode” and later “Texto Unicode” for mode naming.
- **Possible typo**: `UTF-18` appears where `UTF-16` is likely intended.
- **Commented legacy block** (`FIXME still valid?`) indicates unresolved historical behavior (Konqueror integration).

### Study notes
- Useful as a **feature checklist** for expected KFontview behaviors (preview variants, install scopes, Unicode tooltip fields).
- Good candidate for cross-checking against current UI strings and current KDE help routing during modernization/localization QA.

