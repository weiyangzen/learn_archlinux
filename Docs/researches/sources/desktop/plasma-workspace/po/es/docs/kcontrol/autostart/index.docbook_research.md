# Research: sources/desktop/plasma-workspace/po/es/docs/kcontrol/autostart/index.docbook

Source group: `group-012777-0d8f1f90bcd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/es/docs/kcontrol/autostart/index.docbook`

**Purpose**
- Spanish DocBook user documentation for KDE Plasma’s **Autostart KCM** (`Administrador de inicio automático`).
- Explains what autostart items are, where they are stored, how to add/edit/remove them, and KDE4 migration/disabling patterns.

**Important symbols / configuration described**
- DocBook/article metadata: `id="autostart"`, localized `lang="&language;"`, date `2021-04-05`, release `plasma 5.20`.
- Key directories:
  - `$HOME/.config/autostart/`
  - `$HOME/.config/plasma-workspace/env`
  - `$HOME/.config/plasma-workspace/shutdown`
- Legacy migration source:
  - `$HOME/.kde/Autostart`
- `.desktop` semantics called out:
  - `X-KDE-AutostartScript=true` (script-style autostart entry)
  - `Hidden=true` (override/disable distro-provided autostart item)
  - `Icon`, `Name`, `Exec` fields used by UI.

**Dependencies**
- Doc toolchain dependency on KDE DocBook DTD: `dtd/kdedbx45.dtd`.
- Uses KDE DocBook entities/macros (`&plasma;`, `&systemsettings;`, `&kde;`, app entities like `&kalarm;`).
- Cross-doc links depend on other help modules:
  - `help:/kcontrol/kcmsmserver`
  - `help:/kcontrol/kded`.

**Integration role in repo**
- Lives under `po/es/docs`, so it is part of **Spanish localization** for Plasma Workspace docs.
- Serves as user-facing functional spec for expected KCM behavior (immediate apply, file discovery locations, add/remove flows).
- Helps keep translator output aligned with upstream UI/actions and paths.

**Risks / maintenance concerns**
- Version drift risk: tied to Plasma `5.20`; UI labels/flows may diverge in newer Plasma.
- Path behavior note says Autostart folder can be changed in System Settings; docs may become inconsistent if backend logic changes.
- Terminology consistency risk in translation (e.g., “guion” vs “script”, “apagado/cierre de sesión”) affecting clarity.

**Study notes**
- Good reference for how Plasma models autostart as filesystem-backed state plus `.desktop` metadata.
- Explicitly documents user override mechanism (`Hidden=true`) rather than deleting system files.
- Distinguishes three execution phases: pre-start env scripts, login autostart entries, logout/shutdown scripts.

