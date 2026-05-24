# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/kcm_recentFiles/index.docbook

Source group: `group-012026-544a39b23d77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/kcm_recentFiles/index.docbook`

### Purpose
Spanish DocBook documentation page for KDE Plasma System Settings module `kcm_recentFiles` (“Archivos recientes”). It explains user-facing privacy/history controls for recent files and per-application tracking behavior.

### Important symbols and configuration
- `<article id="kcm_recentFiles" lang="&language;">`: binds doc identity to the KCM and uses language entity indirection.
- DTD/entity setup:
  - `<!DOCTYPE ... kdedbx45.dtd ...>`
  - `<!ENTITY % Spanish "INCLUDE">` indicates this is the Spanish localization variant.
- Metadata:
  - `<date>2023-11-30</date>`
  - `<releaseinfo>Plasma 6.0</releaseinfo>`
  - Keywords: `KDE`, `Preferencias del sistema`, `Archivos recientes`.
- UI labels documented (must match product strings):
  - `Mantener el historial`
  - `Borrar el historial` with options: `Olvide la última hora`, `... dos últimas horas`, `... un día`, `... todo`
  - Scope options: `Para todas las aplicaciones`, `No recordar`, `Solo para aplicaciones específicas`
  - Toggle: `Ignorar las aplicaciones que no estén en la lista`

### Dependencies
- KDE DocBook toolchain (`kdedbx45.dtd`) and localization entity mechanism.
- Runtime conceptual dependency on Plasma recent-files KCM behavior and wording; this doc must track actual UI text and options.

### Integration role
- Part of localized end-user help for Plasma Desktop docs.
- Connects translation layer (`po/es/docs/...`) to feature discoverability and privacy guidance in System Settings.

### Risks
- Localization drift: translated labels may diverge from actual UI strings, causing user confusion.
- Feature drift: if KCM options/time presets change, this page becomes inaccurate.
- Entity/DTD sensitivity: malformed XML/entity config could break doc build.

### Study notes
- This file is documentation-only; no executable logic.
- For validation, compare listed labels/options against current Plasma 6 KCM UI and source strings before release updates.
- The page emphasizes privacy controls (history retention and selective app tracking), useful when mapping user-facing privacy behavior across Plasma docs.

