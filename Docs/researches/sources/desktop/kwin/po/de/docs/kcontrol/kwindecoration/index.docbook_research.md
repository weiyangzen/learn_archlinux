# Research: sources/desktop/kwin/po/de/docs/kcontrol/kwindecoration/index.docbook

Source group: `group-010983-bc0bf14f003a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/de/docs/kcontrol/kwindecoration/index.docbook`

### Purpose
German DocBook help article for KDE System Settings module **KWin window decorations** (`kwindecoration`). It documents user-facing configuration of window frame style, decoration options, and titlebar button layout.

### Important symbols / configuration
- `<!DOCTYPE article ... kdedbx45.dtd>`: KDE DocBook 4.5-based variant; ties file to KDE docs toolchain.
- Entity toggles:
  - `% German "INCLUDE"`: language selection mechanism for localized build.
  - `% addindex "IGNORE"`: indexing behavior control.
- `<article id="kwindecoration" lang="&language;">`: canonical doc id and localized language binding.
- Metadata:
  - `<date>2021-04-09</date>`
  - `<releaseinfo>Plasma 5.21</releaseinfo>`
  - Keywords for discoverability (`KDE`, `Systemeinstellungen`, `kwin`, etc.).
- Cross-module linkage:
  - `help:/kcontrol/windowspecific` (Window Rules module).
- UI labels/settings documented:
  - “Neue Fensterdekorationen holen”
  - “Fensterspezifische Einstellungen”
  - “Fenster durch Doppelklick auf Menüknopf schließen”
  - “Kurzinfos für Knöpfe der Titelleiste anzeigen”
- Media dependencies:
  - `main.png`, `configure.png`, `decoration.png`, `button.png`.

### Dependencies
- KDE documentation entities (`&Rik.Hemsley;`, `&systemsettings;`, `&eg;`, etc.) from shared entity sets.
- KDE help URI scheme (`help:/...`) and System Settings module naming consistency.
- Screenshot assets referenced by `fileref` must exist in expected doc asset paths.
- Translation infrastructure (`po/de/...`) and localized build pipeline.

### Integration role
- Serves as localized end-user help content shipped with/for KWin System Settings.
- Connects the window decoration module docs to related configuration docs (Window Rules).
- Provides discoverable, UI-aligned guidance for German-speaking users in KDE Help Center context.

### Risks
- **Version drift**: content pinned to Plasma 5.21 may mismatch newer UI labels/flows.
- **Localization drift**: translated strings can fall out of sync with upstream English source.
- **Asset fragility**: broken/moved screenshot files will degrade rendered docs.
- **Terminology inconsistency**: module/tab names must match runtime UI exactly to avoid user confusion.
- Minor textual quality issue visible: duplicated “für” in one screenshot phrase (`Einstellungen für für Knöpfe`).

### Study notes
- This is documentation, not executable logic; behavior assertions should be validated against KWin/System Settings source or current UI.
- For repo-wide research, correlate this file with:
  - upstream English doc for semantic parity,
  - other locale variants for translation consistency,
  - current Plasma docs to identify outdated instructions.

