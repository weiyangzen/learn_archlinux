# Research: sources/desktop/plasma-workspace/po/sl/docs/kcontrol/autostart/index.docbook

Source group: `group-013003-22552a714449`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/sl/docs/kcontrol/autostart/index.docbook`

### Purpose
Slovenian DocBook help page for KDE Plasma’s **Autostart** KCM (`article id="autostart"`), explaining how users manage login/logout/pre-start scripts and applications in System Settings.

### Important Symbols / Configuration
- Doc metadata:
  - `lang="&language;"` with Slovenian entity include.
  - `<releaseinfo>&plasma; 5.20</releaseinfo>` and date `05.04.2021`.
- Key filesystem locations described:
  - `$HOME/.config/autostart/`
  - `$HOME/.config/plasma-workspace/env`
  - `$HOME/.config/plasma-workspace/shutdown`
  - Legacy migration source: `$HOME/.kde/Autostart`
- Important desktop-entry keys called out:
  - `X-KDE-AutostartScript=true` (login-script marker)
  - `Exec`, `Name`, `Icon`
  - `Hidden=true` (user override to disable distro-provided autostart item)
- UI/action semantics documented:
  - Add program, add login script, add logout script
  - “Properties” and “Remove” behaviors
  - Note that changes apply immediately.

### Dependencies
- KDE DocBook toolchain:
  - DTD: `dtd/kdedbx45.dtd`
  - KDE entity set (`&plasma;`, `&kde;`, `&systemsettings;`, app entities, etc.)
- Cross-doc links rely on KDE help center IDs:
  - `help:/kcontrol/kcmsmserver`
  - `help:/kcontrol/kded`

### Integration Role
- Lives under `po/sl/docs/...`, so it is localized end-user documentation integrated into Plasma Workspace docs.
- Bridges UI behavior to underlying XDG/KDE autostart file mechanics for Slovenian users.
- Supports packaging/user support by documenting override pattern (`Hidden=true`) and KDE4→Plasma5 migration paths.

### Risks
- Version staleness risk: content is tied to Plasma 5.20; behavior/paths/UI labels may differ in later Plasma releases.
- Localization drift risk: Slovenian labels may diverge from current UI strings, causing support confusion.
- Documentation can over-assume immediate-effect behavior without discussing edge cases (permissions, broken symlinks, invalid `.desktop` files).

### Study Notes
- Compare with upstream English source to detect translation or semantic drift.
- Validate that referenced paths and KCM actions still match current Plasma branch.
- Check consistency of translated UI terms (`Dodaj program`, `Dodaj prijavni skript`, etc.) with current `po/sl` UI catalogs.
- If researching runtime behavior, map each documented action to actual file operations in autostart KCM code (copy vs symlink vs generated `.desktop`).

