# Research: sources/desktop/plasma-workspace/po/pt/docs/kcontrol/autostart/index.docbook

Source group: `group-012942-65864afe0e9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/pt/docs/kcontrol/autostart/index.docbook`

### Purpose
Portuguese (`pt`) DocBook user documentation for KDE Plasma System Settings module **Autostart** (`kcm_autostart`). It explains how users configure programs/scripts that run at session start, pre-start, and shutdown.

### Important Symbols / Configuration
- Doc metadata:
  - `article id="autostart"`, date `2015-07-22`, release `Plasma 5.4`.
  - Uses KDE DocBook DTD and localization entities (`&Portuguese;`, `&plasma;`, etc.).
- Key directories described:
  - `$HOME/.config/autostart/`
  - `$KDEHOME/.config/plasma-workspace/env`
  - `$HOME/.config/plasma-workspace/shutdown`
- Behavior mappings documented:
  - Desktop-entry fields: `Name`, `Exec`, `Hidden`, `OnlyShowIn`.
  - “Inactive” state sets `Hidden=true` in autostart desktop file.
  - “Only KDE” option writes `OnlyShowIn=KDE`.
- Script constraints:
  - For pre-start/shutdown, only `.sh` scripts are read.
- Migration instructions from KDE4:
  - Copy from `$HOME/.kde/Autostart` into new Plasma 5 paths.

### Dependencies
- KDE documentation toolchain (DocBook + KDE DTD/entities).
- Runtime concepts from Plasma/KDE startup stack (`startkde`, desktop files, session manager behavior).
- Cross-references to related help modules:
  - session management (`kcmsmserver`)
  - background services (`kded`)

### Integration Role
- End-user localized help content for Plasma’s Autostart KCM.
- Acts as a UX contract/documentation layer for how UI actions map to filesystem and `.desktop` semantics.
- Supports migration and troubleshooting workflows for legacy KDE4 users.

### Risks / Gaps
- Contains an explicit known-bug note: cannot run a program *after* Plasma session startup (at time of writing).
- Version age risk: content is tied to Plasma 5.4 (2015); paths/behavior/UI labels may now differ.
- Minor terminology/typo quality issues in text (e.g., repeated “Adicionar um Programa” button section, “destkop” typo), which can confuse readers.
- Immediate-apply warning implies high user impact for accidental edits; docs emphasize this but no rollback guidance.

### Study Notes
- Treat this file as **localized documentation**, not implementation logic.
- For behavior verification, pair with actual KCM code and current Plasma docs to detect drift from 5.4-era behavior.
- Useful anchors for startup model:
  1. `.desktop` entry management in `autostart/`
  2. shell-script lifecycle hooks in `env/` and `shutdown/`
  3. UI toggles translating into desktop-entry key changes.

