# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/kcmsmserver/index.docbook

Source group: `group-012269-799a0b19dad0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/kcmsmserver/index.docbook`

### Purpose
Slovenian DocBook article for KDE Plasma’s **Session Manager** (`kcmsmserver`) help page in System Settings. It documents logout confirmation behavior, session restore modes, excluded apps, and firmware/UEFI reboot behavior for Plasma 5.27.

### Important symbols / configuration
- Document metadata:
  - `<article id="kcmsmserver" ...>`
  - `<date>30.01.2023</date>`, `<releaseinfo>Plasma 5.27</releaseinfo>`
  - Slovenian translation credit (`Matej Badalič`).
- Main section IDs used for structure/linking:
  - `sessions`
  - `sessions-logoutscreen`
  - `sessions-restore`
  - `sessions-firmware`
- User-facing option labels described:
  - Confirmation on shutdown/restart/logout.
  - Session startup mode:
    - `Ob zadnji prijavi` (restore last session)
    - `Ko je bila seja shranjena ročno` (restore manually saved session)
    - `Začni s prazno sejo` (start empty session)
  - Excluded apps list syntax using `:` or `,` (example: `xterm:konsole`).
  - Firmware flag: reboot once into UEFI setup.

### Dependencies
- KDE DocBook variant DTD:
  - `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - `dtd/kdedbx45.dtd`
- KDE documentation entity system (e.g., `&systemsettings;`, `&plasma;`, author entities like `&Jost.Schenck;`).
- Part of localization tree under `po/sl/docs`, so it depends on upstream English/source doc and KDE l10n build tooling.

### Integration role
- Serves as localized help content tied to the Session Manager KCM (`kcmsmserver`) in Plasma desktop documentation.
- Supports in-product help consistency for Slovenian users, especially around session persistence and power/logout UX behavior.

### Risks
- Translation drift risk vs upstream behavior/UI labels (especially if KCM options change after Plasma 5.27).
- Entity/DTD sensitivity: invalid entity names or malformed XML can break doc build.
- Terminology ambiguity risk around “manual session save” and firmware entry behavior if UI wording changes.

### Study notes
- Good reference for mapping KCM feature set to user-facing docs:
  - Logout confirmation policy
  - Session restoration modes
  - Session exclusion list parsing
  - One-shot UEFI reboot action
- IDs and labels here are useful anchors when tracing corresponding KCM UI strings and localization coverage.

