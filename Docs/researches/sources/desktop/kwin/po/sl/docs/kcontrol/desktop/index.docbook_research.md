# Research: sources/desktop/kwin/po/sl/docs/kcontrol/desktop/index.docbook

Source group: `group-011156-29dbc7598ee5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/sl/docs/kcontrol/desktop/index.docbook`

### Purpose
Slovenian DocBook article for KDE System Settings documentation page **“Virtualna namizja”** (Virtual Desktops). It explains end-user configuration of virtual desktops: naming, adding/removing desktops, row layout, navigation behavior, and switch animations/OSD indicators.

### Important symbols / configuration
- Document type and localization scaffolding:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entity toggles: `% addindex "IGNORE"`, `% Slovenian "INCLUDE"`
  - Root metadata: `<article id="desktop" lang="&language;">`
- Versioning metadata:
  - `<date>09.04.2021</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- UI-facing option labels documented in `<variablelist>`:
  - `Obdaja ga navigacija` (wrap-around navigation)
  - `Prikaži animacijo ob menjavi` with choices (`Drsenje`, `Animacija kocke`, `Bledenje`) and tool icon for effect config
  - `Pri preklopu pokaži prikaz na zaslonu` (OSD on switch)
  - `Pokaži indikatorje postavitve namizja` (layout indicators)
- Interaction shortcuts and behavior:
  - Mouse wheel over desktop/pager switches desktops
  - References Desktop Settings → Mouse Actions and key sequences `Alt+D`, `Alt+S`

### Dependencies
- KDE DocBook toolchain and KDE-specific DTD variant (`kdedbx45.dtd`).
- Shared entity definitions (e.g., `&kde;`, `&Mike.McBride;`, `&language;`) resolved externally.
- Terminology must stay aligned with translated UI strings in Plasma/KWin settings and pager components.

### Integration role
Acts as locale-specific documentation content in the `po/sl` tree, contributing Slovenian help pages for the desktop virtual-desktop settings module. It is content-only (no executable logic) but tightly coupled to current UI wording and available options.

### Risks
- **Version drift:** text targets Plasma 5.20 (2021); labels/paths/options may differ in newer Plasma versions.
- **String mismatch risk:** translated labels in docs can diverge from live UI translations, reducing discoverability.
- **Entity/DTD fragility:** missing or changed shared entities/DTD definitions can break doc build/render.

### Study notes
- Compare against the current upstream English source for this same page to detect semantic drift.
- Verify whether listed animation options and navigation/OSD toggles still exist in current Plasma UI.
- Check keybinding references (`Alt+D`, `Alt+S`) against current defaults and locale-specific documentation conventions.

