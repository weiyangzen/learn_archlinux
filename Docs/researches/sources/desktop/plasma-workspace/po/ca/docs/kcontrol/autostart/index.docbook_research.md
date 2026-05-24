# Research: sources/desktop/plasma-workspace/po/ca/docs/kcontrol/autostart/index.docbook

Source group: `group-012726-faa46750bc55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ca/docs/kcontrol/autostart/index.docbook`

### Purpose
Catalan DocBook manual page for Plasma System Settings module **Autostart** (`kcm_autostart`). It explains how users add/manage startup and shutdown programs/scripts, where files are stored, migration from KDE4, and how to disable distro-provided autostart entries safely.

### Important symbols and configuration
- Doc metadata:
  - `<article id="autostart" lang="&language;">`
  - `<date>5 d'abril de 2021</date>`
  - `<releaseinfo>&plasma; 5.20</releaseinfo>`
- Key filesystem paths documented:
  - `$HOME/.config/autostart/`
  - `$HOME/.config/plasma-workspace/env`
  - `$HOME/.config/plasma-workspace/shutdown`
  - Legacy: `$HOME/.kde/Autostart`
- Desktop-entry keys/flags called out:
  - `X-KDE-AutostartScript=true` (session-start script marker in `.desktop`)
  - `Icon`, `Name`, `Exec` (display/edit behavior)
  - `Hidden=true` (recommended override mechanism to disable package-provided autostart item)
- UI actions documented:
  - Add program
  - Add startup script
  - Add shutdown script
  - Hover-only `Properties` / `Delete` behaviors

### Dependencies and references
- Depends on KDE DocBook DTD and entity system:
  - `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - `dtd/kdedbx45.dtd`
  - entity sets like `&plasma;`, translator/author entities, localized strings.
- Cross-references other KDE help modules:
  - `help:/kcontrol/kcmsmserver` (desktop session)
  - `help:/kcontrol/kded` (background services)

### Integration role in repository
- This is localization/documentation content (Catalan) under `po/ca/docs`, not runtime code.
- It serves end-user guidance aligned with Plasma autostart UX and file semantics.
- It indirectly constrains UX/documentation consistency: behavior described here should match KCM implementation and current Plasma paths/flow.

### Risks / drift points
- Version drift risk: text targets Plasma 5.20; runtime behavior/paths/UI labels may evolve.
- Potential path override nuance: note says Autostart location can be changed in System Settings; docs and code must stay aligned.
- Immediate-apply warning is explicit; if implementation changes to deferred apply, docs become misleading.
- Localization risk: technical keys (`Hidden=true`, `Exec`) must remain exact and untranslated.

### Study notes
- For behavior verification, pair this file with:
  - KCM autostart implementation (entry scanning, add/remove/edit flows).
  - XDG autostart precedence handling (`~/.config/autostart` overrides system entries).
- Migration section is historical but useful for compatibility audits when handling old user profiles.
- Useful test matrix implied by docs: session-start `.desktop`, pre-start env scripts, shutdown scripts, and distro-entry disable via user override.

