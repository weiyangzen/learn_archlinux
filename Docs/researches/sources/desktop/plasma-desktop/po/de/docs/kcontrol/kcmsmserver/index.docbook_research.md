# Research: sources/desktop/plasma-desktop/po/de/docs/kcontrol/kcmsmserver/index.docbook

Source group: `group-012000-4b8636d800ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/de/docs/kcontrol/kcmsmserver/index.docbook`

### Purpose
German DocBook documentation page for the Plasma **Session Management** KCM (`kcmsmserver`) in System Settings.  
It explains logout behavior, login session-restore modes, and default leave actions for end users.

### Important symbols / configuration
- Document metadata:
  - `<article id="kcmsmserver" ...>`
  - `<date>2022-03-22</date>`
  - `<releaseinfo>Plasma 5.25</releaseinfo>`
- Localization/DocBook setup:
  - `<!DOCTYPE ... "dtd/kdedbx45.dtd">`
  - language entity toggle via `% German "INCLUDE"` and `lang="&language;"`
- Key UI option labels documented:
  - `Abmeldung bestätigen`
  - `Optionen für das Herunterfahren anbieten`
  - default logout action (`Aktuelle Sitzung beenden`, `Rechner ausschalten`, `Rechner neu starten`)
  - login restore modes:
    - `Vorherige Sitzung wiederherstellen`
    - `Letzte manuell gespeicherte Sitzung wiederherstellen`
    - `Mit leerer Sitzung starten`
  - exclusion list syntax for apps not to persist (`xterm:konsole` or `xterm,konsole`)

### Dependencies
- KDE DocBook toolchain (`kdedbx45.dtd`) and entity definitions (`&plasma;`, `&systemsettings;`, `&SDDM;`, etc.).
- Tied to Plasma UI/wording and behavior of the session-management KCM.
- Mentions behavior partly dependent on OS and possibly SDDM availability.

### Integration role
- Part of `po/de/docs/...`: localized (German) end-user docs integrated into Plasma documentation/help.
- Serves as UX-facing contract for settings semantics; should track actual KCM labels and runtime behavior.

### Risks
- **Drift risk**: UI labels/workflow may change after Plasma 5.25, causing documentation mismatch.
- **Platform-conditional ambiguity**: notes that some options are OS/SDDM-dependent; unclear availability can confuse users if UI differs.
- **Translation consistency risk**: menu path (`Energieverwaltung / Sitzung`) must match current German UI strings exactly.

### Study notes
- This file is documentation-only (no executable logic), but it encodes expected behavior semantics for session restore and logout defaults.
- Useful anchors for cross-checking implementation/docs alignment:
  - restore mode semantics,
  - manual session-save menu presence,
  - app exclusion list delimiter rules (`:` and `,`).

