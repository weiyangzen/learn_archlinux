# Research: sources/desktop/plasma-desktop/po/it/docs/kcontrol/kcmactivities/index.docbook

Source group: `group-012116-05856e67f1cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/it/docs/kcontrol/kcmactivities/index.docbook`

**Purpose**
- Italian DocBook user documentation for KDE System Settings module `kcmactivities` (“Attività”).
- Explains how to configure Plasma Activities, including creation, editing, deletion, privacy behavior, and switching shortcuts.

**Important symbols/configuration**
- Root metadata: `<article id="kcmactivities" lang="&language;">`, `<date>12/04/2021</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
- Localization/entity setup in DOCTYPE subset:
  - `% Italian "INCLUDE"` (language inclusion toggle pattern).
  - `% addindex "IGNORE"`.
- Structural anchors used by internal links:
  - `activities`, `activities-intro`, `activities-main`, `activities-switching`.
- UI options documented for each activity:
  - `Icona`, `Nome`, `Descrizione`, `Riservatezza` (`Non tracciare l'utilizzo di questa attività`), `Scorciatoia per cambiare`.
- Assets and help links:
  - `configure.png`, `edit-delete.png`.
  - External help URI: `help:/fundamentals/shortcuts.html`.

**Dependencies**
- KDE DocBook toolchain and KDE-specific DTD: `dtd/kdedbx45.dtd`.
- Shared KDE doc entities/macros (e.g., `&plasma;`, `&kde;`, `&language;`).
- Referenced image files must exist in the corresponding doc asset path.
- Cross-doc linkage to Fundamentals shortcuts documentation.

**Integration role**
- Sits under `po/it/docs/...`, so this is localized end-user documentation, not executable code.
- Provides Italian UX guidance that should track behavior of Plasma Activities KCM and related shortcut system.
- Works as a translated counterpart of an upstream/base language doc, likely consumed by KDE docs packaging/rendering.

**Risks**
- Version drift: content targets Plasma 5.20; UI/labels/behavior may differ in newer Plasma.
- Translation quality issue visible in intro (“Questo modulo tu permette...”), suggesting possible linguistic defects.
- Screenshot/asset mismatch risk if icons or UI visuals changed.
- `help:/...` link correctness depends on runtime documentation environment.

**Study notes**
- Useful as a feature/UX contract snapshot for Activities settings at 5.20-era behavior.
- Key functional themes to map against code/settings backends: per-activity metadata, privacy tracking toggle, per-activity shortcut binding, and virtual desktop memory toggle (requires restart).

