# Research: sources/desktop/plasma-desktop/po/it/docs/kfontview/index.docbook

Source group: `group-012128-ff3e540f1665`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/it/docs/kfontview/index.docbook`

**Purpose**
- Italian DocBook user manual page for `kfontview` (KDE Font Viewer), focused on previewing and installing fonts, with UI usage guidance and format support overview.

**Important symbols / configuration**
- XML/DocBook setup:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">` (KDE DocBook variant).
  - Entity toggles: `addindex "IGNORE"`, `Italian "INCLUDE"`.
  - Root metadata: `<article id="kfontview" lang="&language;">`.
- Document metadata:
  - Date: `31/03/2018`, release: `Plasma 5.12`.
  - Translator credit and keyword set for indexing/search.
- Content-level identifiers and UI labels:
  - Font format extensions (`.ttf`, `.otf`, `.pfb/.pfm`, `.pfa/.afm`, `.bdf`, `.pcf`).
  - Preview modes (`Anteprima standard`, `Tutti i caratteri`, `Blocco Unicode`, `Script Unicode`, `Cambia testo`).
- Asset/link references:
  - Screenshot file: `kfontview.png`.
  - Help link: `help:/kcontrol/fontinst/index.html` (Font Management module).

**Dependencies**
- KDE documentation toolchain and shared entity definitions (`&kfontview;`, `&TrueType;`, `&systemsettings;`, etc.).
- Localized help infrastructure resolving `help:/...` links.
- Packaged image asset (`kfontview.png`) for rendered docs.

**Integration role**
- Ships as localized end-user help under Plasma desktop docs (`po/it/docs/...`).
- Complements the System Settings font management module by documenting `kfontview` preview/install capabilities.

**Risks / maintenance concerns**
- Content is version-stamped to Plasma 5.12 (potential UI/behavior drift in newer Plasma).
- Contains a commented `FIXME still valid?` block, indicating known uncertainty about old Konqueror workflow text.
- Possible minor string inconsistency around OpenType extension formatting (`otf` vs `.otf`).
- If `kfontview.png` or help target path changes, rendered docs may degrade (broken image/link).

**Study notes**
- Compare with upstream English source to detect translation lag and outdated workflows.
- Validate whether referenced UI labels and install flow still match current Plasma.
- Check whether app restart requirement after font install is still universally true or app-dependent.

