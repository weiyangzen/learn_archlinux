# Research: sources/desktop/plasma-desktop/po/sl/docs/plasma-desktop/index.docbook

Source group: `group-012281-62caca2c8645`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/plasma-desktop/index.docbook`

### Purpose
Slovenian (`po/sl`) DocBook manual for Plasma Desktop. It provides end-user documentation for core Plasma concepts (widgets/containments, panel, desktop, KRunner, activities, shortcuts), with screenshots and localized UI guidance.

### Important symbols and configuration
- DocBook setup:
  - `<!DOCTYPE book ... "dtd/kdedbx45.dtd">` (KDE DocBook variant).
  - Entities:
    - `kappname` = `&plasma;`
    - `package` = `kde-module`
    - `% Slovenian "INCLUDE"` to select Slovenian language layer.
- Metadata:
  - `<book id="plasma-desktop" lang="&language;">`
  - `<date>23.07.2021</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Structure:
  - Main chapters: `introduction`, `using-kapp`, `credits`.
  - Many `sect1/sect2` anchors used as `linkend` targets (e.g., `panel-launcher`, `panel-taskbar`).
- Assets:
  - Numerous `imagedata fileref="*.png"` screenshots.
  - Annotated screenshot uses imagemap `<area ... coords=... linkends=...>`.

### Dependencies
- KDE documentation toolchain and shared entities/macros (`&plasma;`, `&systemsettings;`, `&knewstuff;`, `&FDLNotice;`, `&underFDL;`, etc.).
- KDE DocBook DTD (`kdedbx45.dtd`) and generated index entity `&documentation.index;`.
- Local image assets referenced by `fileref`.
- Cross-manual links via `help:/kcontrol/...` URLs.

### Integration role
- Acts as the localized user manual source consumed by KDE docs build/install pipeline.
- Supplies translated help content and anchor IDs for intra-document navigation.
- Keeps Slovenian docs aligned with upstream Plasma manual structure while preserving localization metadata and credits.

### Risks
- Version drift: content explicitly tied to Plasma 5.20; UI/workflows may be stale for newer Plasma releases.
- Translation quality/consistency issues (mixed terminology, occasional awkward phrasing) can reduce usability.
- Internal consistency issues:
  - Duplicate/possibly conflicting shortcut entries (e.g., `Meta+=` listed for both zoom in/out, `Meta+Tab` reused with different meanings).
  - Multiple `FIXME` comments and commented-out areas indicate unfinished curation.
- Build/link fragility if screenshot files or entity definitions are missing or renamed.

### Study notes
- Treat this as localization + doc-structure source, not runtime code.
- For maintenance, prioritize:
  1. Sync against current upstream English doc version.
  2. Revalidate shortcut table and UI labels against current Plasma behavior.
  3. Check all `fileref` assets and `linkend` anchors for completeness.
  4. Resolve `FIXME` markers and outdated feature references.

