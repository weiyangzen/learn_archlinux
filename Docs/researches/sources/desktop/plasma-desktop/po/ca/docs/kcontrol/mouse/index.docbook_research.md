# Research: sources/desktop/plasma-desktop/po/ca/docs/kcontrol/mouse/index.docbook

Source group: `group-011971-ac53e6251d97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ca/docs/kcontrol/mouse/index.docbook`

### Purpose
Catalan DocBook page for the KDE System Settings mouse/pointer module (`article id="mouse"`). It documents user-facing behavior for pointer button mapping, middle-click emulation, pointer speed/acceleration, and scroll direction.

### Important symbols / configuration
- DocBook setup:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">` (KDE DocBook variant).
  - Entities: `% addindex "IGNORE"`, `% Catalan "INCLUDE"`.
  - Root: `<article id="mouse" lang="&language;">` (language resolved via entity set).
- Metadata:
  - `<date>6 d'abril de 2021</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`.
- KDE entity references used in text:
  - `&systemsettings;`, `&plasma;`, `&BMR;`, translator/author entities.
- UI option sections documented:
  - `General`:
    - `Ratolí d'esquerrans` (swap left/right primary buttons).
    - `Prémer els botons esquerre i dret per al clic del mig` (middle-click emulation).
  - `Velocitat del punter` (`term id="peripherals-mouse-acceleration"`).
  - `Acceleració del punter` with modes `Estàndard` vs `Sense`.
  - `Inverteix la direcció de desplaçament`.
- Cross-module doc link:
  - `help:/kcontrol/workspaceoptions/index.html` in note about single/double click behavior.

### Dependencies
- KDE DocBook DTD and entity catalog resolution (`kdedbx45.dtd`, named entities).
- KDE help system URI handling (`help:/...`).
- Implicit dependency on upstream UI strings/behavior in System Settings mouse module.

### Integration role
Lives under `po/ca/docs/...`, so this is localized documentation content integrated into Plasma desktop docs/help packaging for Catalan users, not runtime control logic.

### Risks
- Version drift: metadata references Plasma 5.21; note mentions Plasma 5.13 behavior. UI or option names may have changed since.
- Translation drift vs source language can cause mismatch with current labels.
- Entity or DTD resolution failures would break build/rendering.
- `term id="peripherals-mouse-acceleration"` naming may be semantically broader than only acceleration, so anchors should be checked for consistency.

### Study notes
- Compare with the canonical (likely English) `kcontrol/mouse/index.docbook` to detect missing/obsolete sections.
- Validate each documented label against current System Settings UI for Catalan locale.
- Check whether single/double-click guidance still belongs in `workspaceoptions` in current Plasma docs.

