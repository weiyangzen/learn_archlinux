# Research: sources/desktop/plasma-desktop/po/ca/docs/kcontrol/kcm_recentFiles/index.docbook

Source group: `group-011964-040ef6def55c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ca/docs/kcontrol/kcm_recentFiles/index.docbook`

### Purpose
Catalan DocBook help page for the Plasma System Settings module **Recent Files** (`kcm_recentFiles`). It documents:
- History retention window (“Mantén l'historial”).
- Manual cleanup actions via “Neteja historial” (last hour, last two hours, one day, all).
- App-scoped remembering policy (all apps / none / specific apps).
- Optional blocking of apps not in the allowlist.

### Important symbols / configuration
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: KDE DocBook 4.5 variant.
- Entity toggles:
  - `<!ENTITY % Catalan "INCLUDE">` selects Catalan language block.
  - `% addindex "IGNORE"` disables index additions in this file context.
- Root metadata:
  - `<article id="kcm_recentFiles" lang="&language;">`
  - `<date>30 de novembre de 2023</date>`
  - `<releaseinfo>Plasma 6.0</releaseinfo>`
- Reused entities/tokens:
  - `&traductor.JosepMa.Ferrer;` (translator credit entity).
  - `&plasma;` (product entity).
- UI labels encoded as DocBook UI tags (`guilabel`, `guibutton`, `guimenuitem`), tightly coupling text to visible UI strings.

### Dependencies
- KDE documentation build toolchain and DocBook DTD (`kdedbx45.dtd`).
- Shared entity definitions for `&language;`, translator, and product macros (provided externally in KDE docs infrastructure).
- Plasma KCM behavior and naming consistency (docs must match actual UI/options).

### Integration role
This file is part of localized documentation under `po/ca/...`, contributing Catalan help content for the `kcm_recentFiles` module in Plasma Desktop docs. It is a user-facing reference tied to Plasma 6.0 settings UX.

### Risks
- **Localization drift**: translated labels may diverge from current UI text after KCM changes.
- **Behavior drift**: described cleanup intervals/options may change in code without doc updates.
- **Entity fragility**: missing/renamed shared entities can break doc build.
- **Version staleness**: `releaseinfo` pinned to Plasma 6.0; future behavior may differ.

### Study notes
- Cross-check against the canonical source language doc for `kcm_recentFiles` to detect semantic drift.
- Validate each mentioned option against current KCM UI and backend policy semantics.
- Verify build-time entity resolution in the Catalan doc pipeline (especially translator/product macros).

