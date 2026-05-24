# Research: sources/desktop/plasma-workspace/po/de/docs/kcontrol/autostart/index.docbook

Source group: `group-012754-888080c767a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/de/docs/kcontrol/autostart/index.docbook`

### Purpose
German DocBook user documentation for KDE Plasma’s **Autostart** KCM (`id="autostart"` / `sect1 id="kcm_autostart"`). It explains how users manage startup/login/logout programs and scripts in System Settings, including migration and disabling distro-provided autostart entries.

### Important symbols and configuration
- Doc metadata:
  - `<!DOCTYPE ... kdedbx45.dtd>` (KDE DocBook variant)
  - entities: `%German "INCLUDE"`, `%addindex "IGNORE"`
  - `<date>2021-04-05</date>`, `<releaseinfo>&plasma; 5.20</releaseinfo>`
- Key runtime paths documented:
  - `$HOME/.config/autostart/` (apps + login script launchers)
  - `$HOME/.config/plasma-workspace/env` (pre-start environment scripts)
  - `$HOME/.config/plasma-workspace/shutdown` (logout scripts)
- Key `.desktop` semantics:
  - `X-KDE-AutostartScript=true` marks login scripts
  - `Exec`, `Name`, `Icon` keys drive UI display/behavior
  - `Hidden=true` used to override and disable distro autostart entries
- Main section IDs:
  - `migration`, `disabling_autostart`, `current`, `actions`

### Dependencies
- KDE DocBook toolchain and shared entity definitions (`&plasma;`, `&systemsettings;`, `&kde;`, etc.).
- Linked help topics via `help:/kcontrol/kcmsmserver` and `help:/kcontrol/kded`.
- Implicit dependency on Plasma autostart file conventions and KCM behavior.

### Integration role
- Part of `po/de` localized docs for Plasma Workspace.
- Serves as user-facing contract for KCM Autostart behavior (immediate apply, add/remove/edit flow, where files are copied/symlinked).
- Helps align localized UI terminology (`Programm hinzufügen`, `Anmeldungs-Skript`, `Abmeldungs-Skript`) with actual system behavior.

### Risks / caveats
- Version drift risk: text targets Plasma 5.20; behavior/paths/UI in newer Plasma versions may differ.
- Potentially destructive UX note is explicit (“changes apply immediately”); if product behavior changes, docs become misleading.
- Migration instructions reference legacy KDE4 path `$HOME/.kde/Autostart`; may be obsolete on some systems.
- Translation consistency risk for technical keys/labels if upstream strings change.

### Study notes
- This is documentation only; no executable logic.
- Most testable claims are filesystem-side effects:
  - add program -> `.desktop` copied into `~/.config/autostart`
  - add logout script -> symlink/copy under `~/.config/plasma-workspace/shutdown`
  - disable distro autostart -> local override with `Hidden=true`
- For future research, compare with current Plasma Autostart KCM implementation/docs to identify stale instructions.

