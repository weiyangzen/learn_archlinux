# Research: sources/desktop/plasma-workspace/po/pt_BR/docs/kcontrol/autostart/index.docbook

Source group: `group-012956-a064ad6bad8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/pt_BR/docs/kcontrol/autostart/index.docbook`

**Purpose**
- Brazilian Portuguese DocBook help page for Plasma System Settings module “Autostart” (`Gerenciador de Inicialização`).
- Explains how users manage autostart programs/scripts at login and logout, including migration and disabling distro-provided entries.

**Important symbols / configuration**
- Doc metadata: `article id="autostart"`, `lang="&language;"`, release `&plasma; 5.20`, date `05/04/2021`.
- DocBook/KDE entities and DTD:
  - `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - `% Brazilian-Portuguese "INCLUDE"`.
- Key filesystem paths documented:
  - `$HOME/.config/autostart/`
  - `$HOME/.config/plasma-workspace/env`
  - `$HOME/.config/plasma-workspace/shutdown`
  - Legacy: `$HOME/.kde/Autostart`
- Autostart semantics called out:
  - `.desktop` login scripts flagged with `X-KDE-AutostartScript=true`
  - Disabling packaged autostart by per-user override + `Hidden=true`
  - UI fields derived from `.desktop` keys: `Icon`, `Name`, `Exec`.

**Dependencies**
- Depends on KDE documentation toolchain (DocBook + KDE DTD/entities).
- Cross-references other KDE help modules via `help:/kcontrol/kcmsmserver` and `help:/kcontrol/kded`.
- Content depends on Plasma autostart KCM behavior and XDG-style user config locations.

**Integration role**
- End-user documentation layer for Plasma Workspace autostart KCM.
- Guides expected user workflow for add/remove/edit actions and script placement rules.
- Acts as localized (`pt_BR`) counterpart of upstream help content; should track source-language changes.

**Risks / maintenance concerns**
- Version drift risk: text references Plasma `5.20`; behavior/paths/UI may differ in Plasma 6+.
- Localization drift risk: translated instructions can lag behind upstream technical changes.
- Potential user-impact risk if documented paths/menus differ by distro packaging or System Settings layout.
- Immediate-apply warning is prominent; inaccurate wording here could cause unexpected user actions.

**Study notes**
- Distinguishes three execution phases clearly: pre-start (`env`), login autostart (`.desktop`), logout (`shutdown`).
- Documents safe method to disable distro autostart: override same filename in user autostart dir with `Hidden=true`.
- Captures KDE4→Plasma migration steps explicitly, useful for historical behavior mapping.
- UI behavior details (hover-only buttons, immutable logout command path) are useful for validating KCM UX against docs.

