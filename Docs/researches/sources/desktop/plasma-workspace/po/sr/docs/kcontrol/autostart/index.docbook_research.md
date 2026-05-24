# Research: sources/desktop/plasma-workspace/po/sr/docs/kcontrol/autostart/index.docbook

Source group: `group-013020-be8c68887fb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/sr/docs/kcontrol/autostart/index.docbook`

### Purpose
Serbian (`sr`) DocBook user documentation for Plasma’s **Autostart Manager** KCM. It explains how users add/manage autostart apps/scripts, where files are stored, migration from KDE4 paths, and behavior of UI actions.

### Important symbols / configuration
- Doc metadata:
  - `article id="autostart"`, localized title “Самопокретање”
  - `releaseinfo`: Plasma 5.4
  - Serbian localization entity enabled via `<!ENTITY % Serbian "INCLUDE">`
- Filesystem paths documented as behavior contracts:
  - `$HOME/.config/autostart/`
  - `$HOME/.config/plasma-workspace/env`
  - `$HOME/.config/plasma-workspace/shutdown`
  - KDE4 migration source: `$HOME/.kde/Autostart`
- `.desktop` keys called out:
  - `Name` (display name source)
  - `Exec` (launch command source)
  - `Hidden=true` when disabled in UI
  - `OnlyShowIn=KDE` via “Run only in KDE/Plasma” advanced option
- Execution mode mapping:
  - Startup / Shutdown / Pre-start (`startkde` sourcing `env`)
  - Note: `env` and `shutdown` modes require `.sh` extension.

### Dependencies
- DocBook XML v4.5-based KDE DTD (`dtd/kdedbx45.dtd`).
- KDE help system cross-links:
  - Session management KCM (`kcmsmserver`)
  - Background services (`kded`)
- Depends on Plasma/KCM implementation semantics staying aligned with documented paths/options.

### Integration role
- Part of localized end-user docs under `po/sr/docs/...`.
- Serves as UX-facing spec for Autostart KCM behavior (UI labels, side effects on `.desktop` files, script placement/symlink behavior).
- Bridges migration knowledge from KDE4 to Plasma 5-era directory layout.

### Risks / gaps
- Document includes an explicit known bug note: startup script execution issue (“script cannot be executed after Plasma session start”).
- Version staleness risk: text is tied to Plasma 5.4; actual modern Plasma behavior/UI labels may differ.
- Localization drift risk: Serbian strings may lag implementation changes, causing user confusion.
- Path override note (autostart location configurable in “Locations”) may diverge from current settings UI naming.

### Study notes
- Treat this file as **documentation truth for historical Plasma 5.4 UX**, not guaranteed current runtime truth.
- For source research, track where KCM code actually:
  - scans these directories,
  - toggles `Hidden`,
  - writes `OnlyShowIn`,
  - handles symlink vs copy.
- Useful anchors for code/docs traceability: sections `migration`, `current`, `actions`.

