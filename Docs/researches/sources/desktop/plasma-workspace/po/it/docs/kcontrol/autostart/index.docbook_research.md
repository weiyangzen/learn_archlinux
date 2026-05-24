# Research: sources/desktop/plasma-workspace/po/it/docs/kcontrol/autostart/index.docbook

Source group: `group-012858-a4915c7013a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/it/docs/kcontrol/autostart/index.docbook`

### Purpose
Italian DocBook documentation page for KDE Plasma’s **Autostart KCM** (`id="autostart"`). It explains how users manage startup/shutdown programs and scripts in Plasma, including UI behavior, file locations, and migration/override patterns.

### Important symbols and configuration
- Doc metadata:
  - `<!DOCTYPE ... kdedbx45.dtd>` (KDE DocBook variant)
  - `lang="&language;"` with Italian entity include
  - `date` = `2021-04-05`, `releaseinfo` = `Plasma 5.20`
- Core section IDs:
  - `kcm_autostart`, `migration`, `disabling_autostart`, `current`, `actions`
- Key filesystem paths documented:
  - `$HOME/.config/autostart/`
  - `$HOME/.config/plasma-workspace/env`
  - `$HOME/.config/plasma-workspace/shutdown`
  - Legacy: `$HOME/.kde/Autostart`
- Key desktop-entry semantics:
  - `X-KDE-AutostartScript=true` for login scripts represented as `.desktop`
  - `Exec`, `Name`, `Icon` keys consumed from `.desktop`
  - `Hidden=true` override method to disable distro-provided autostart entries

### Dependencies
- KDE DocBook toolchain and entity catalog (`kdedbx45.dtd`, entity refs like `&plasma;`, `&systemsettings;`, `&kalarm;`).
- Cross-doc links to related modules:
  - `help:/kcontrol/kcmsmserver` (session behavior)
  - `help:/kcontrol/kded` (background services)
- Behavior described depends on Plasma Autostart KCM implementation and XDG/autostart file conventions.

### Integration role
- Acts as user-facing guidance for the Autostart control module in Italian locale.
- Bridges UI actions (“Aggiungi programma/script”, remove/properties) to underlying filesystem effects (copy/link/remove `.desktop` or scripts).
- Documents precedence/override model between user autostart entries and distribution defaults.

### Risks / maintenance concerns
- Version drift risk: tied to Plasma 5.20-era behavior; UI labels, paths, or semantics may have changed in newer Plasma versions.
- Localization drift risk: translated UI terms may diverge from current actual UI strings.
- Legacy migration section (`$HOME/.kde/Autostart`) may be less relevant for modern-only installs but still preserved for upgrade paths.

### Study notes
- Useful for understanding Plasma startup lifecycle split:
  1. pre-start env scripts,
  2. login/autostart apps and scripts,
  3. shutdown scripts.
- Captures a practical disabling pattern (`Hidden=true`) without editing system package files directly.
- Emphasizes immediate-apply behavior of this KCM, important for testing and rollback expectations.

