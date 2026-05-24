# Research: sources/desktop/plasma-workspace/po/sr@latin/docs/kcontrol/autostart/index.docbook

Source group: `group-013028-304242725221`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/sr@latin/docs/kcontrol/autostart/index.docbook`

### Purpose
- Serbian Latin (`sr@latin`) DocBook user documentation for Plasma’s **Autostart Manager** KCM (`kcm_autostart`).
- Explains how users configure startup/shutdown/pre-start scripts and `.desktop` autostart entries in System Settings.

### Important symbols and configuration
- Doc metadata:
- `article id="autostart"`, release target `Plasma 5.4`, date `22.7.2015`.
- Main section IDs:
- `kcm_autostart`, `migration`, `current`, `actions`.
- Filesystem paths described as autostart sources/targets:
- `$HOME/.config/autostart/`
- `$HOME/.config/plasma-workspace/env`
- `$HOME/.config/plasma-workspace/shutdown`
- KDE4 migration source:
- `$HOME/.kde/Autostart`
- `.desktop` keys explicitly documented:
- `Name` (display name), `Exec` (launch command), `Hidden=true` (disabled), `OnlyShowIn=KDE` (Plasma-only startup).
- Runtime command linkage:
- `startkde` reads scripts in `.../plasma-workspace/env`.
- Behavioral constraint documented:
- In `env` and `shutdown` modes, only `.sh` scripts are read.

### Dependencies and cross-references
- Depends on KDE DocBook toolchain/entities (`kdedbx45.dtd`, `&language;`, Serbian-Latin entity include).
- UI terminology tied to Plasma System Settings/KCM controls (`Dodaj program...`, `Dodaj skriptu...`, `Napredno...`).
- Internal KDE help links:
- `help:/kcontrol/kcmsmserver` (session behavior)
- `help:/kcontrol/kded` (background services)

### Integration role
- Serves as localized end-user guidance for Plasma autostart behavior, mapping GUI actions to actual on-disk config changes.
- Likely consumed by KDE Help Center/docs packaging for Serbian Latin locale.

### Risks / caveats
- Documentation is old (`Plasma 5.4`, 2015) and includes a “known bug” note; behavior may differ in modern Plasma.
- Translation-specific wording/typos (e.g., “površi”, “simvezu”) may reduce clarity.
- Hardcoded paths and legacy migration instructions may be inaccurate on systems with customized XDG directories.

### Study notes
- Good reference for understanding KDE’s historical autostart model: GUI state <-> `.desktop` keys <-> directory placement.
- Useful when auditing startup issues: check whether failures are due to mode (`startup/shutdown/pre-start`), extension requirement (`.sh`), or `.desktop` flags (`Hidden`, `OnlyShowIn`).

