# Research: sources/desktop/plasma-desktop/po/pt/docs/knetattach/index.docbook

Source group: `group-012206-e3f4456f0f74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt/docs/knetattach/index.docbook`

### Purpose
Portuguese (`pt`) DocBook manual for `knetattach` (Network Folder Wizard), describing how KDE users add and access remote folders (WebDAV, FTP, Samba, SSH) via `remote:/` in Dolphin/Konqueror.

### Important symbols and configuration
- DocBook/KDE entities and metadata:
  - `<!ENTITY kappname "&knetattach;">`
  - `<!ENTITY package "kdebase">`
  - `% Portuguese "INCLUDE"` (language-specific entity inclusion path)
  - `<book id="knetattach" lang="&language;">`
- Versioning/doc metadata:
  - `<date>2015-04-10</date>`
  - `<releaseinfo>Plasma 5.3</releaseinfo>`
- Main structured sections:
  - `introduction`
  - `using-knetattach`
  - `knetattach-features`
  - `knetattach-walkthrough`
  - `credits`
- UI option vocabulary documented for the wizard:
  - `Nome`, `Utilizador`, `Servidor`, `Porto`, `Pasta`, `Codificação`
  - Toggles like `Criar um ícone...` and `Usar encriptação`
- Static assets referenced:
  - `screenshot.png`, `screenshot1.png`, `screenshot2.png`, `screenshot3.png`, `screenshot4.png`

### Dependencies
- KDE DocBook DTD: `dtd/kdedbx45.dtd`
- KDE entity sets/macros (e.g., `&FDLNotice;`, `&underFDL;`, `&underGPL;`, app/person entities)
- Screenshot image files in the same doc asset set
- KDE help/documentation toolchain that resolves entities and builds localized manuals

### Integration role
- Lives under `po/pt/docs`, so this is localization-facing documentation integrated into Plasma desktop docs/help.
- Bridges user workflow between `knetattach` wizard and file managers (`dolphin`, `konqueror`) through `remote:/`.
- Serves as Portuguese end-user guidance rather than executable code or runtime configuration.

### Risks / maintenance concerns
- Potential staleness: comments mention “in kde 4 no application any more,” while metadata says Plasma 5.3; behavior/UI labels may have drifted.
- Tight coupling to exact UI strings and screenshots; localization can become inconsistent with current UI.
- Entity/DTD dependency means broken includes or renamed entities can fail doc build.
- Protocol/security guidance is minimal and may under-explain encryption/auth expectations for modern setups.

### Study notes
- Treat this file as **localized documentation source**, not feature logic.
- For source research, map claims here against:
  - current `knetattach` UI flow,
  - current `remote:/` behavior in Dolphin,
  - whether all listed protocols/options still exist.
- If updating, validate both language accuracy and screenshot relevance together; this document is screenshot-heavy and walkthrough-dependent.

