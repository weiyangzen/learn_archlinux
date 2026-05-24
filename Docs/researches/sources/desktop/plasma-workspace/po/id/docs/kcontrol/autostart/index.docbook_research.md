# Research: sources/desktop/plasma-workspace/po/id/docs/kcontrol/autostart/index.docbook

Source group: `group-012839-03ea80e2d19c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/id/docs/kcontrol/autostart/index.docbook`

**Purpose**  
Indonesian DocBook user documentation for KDE Plasma’s **Autostart KCM** (“Pengelola Automulai”), explaining how users manage apps/scripts that run at Plasma startup, pre-start, and shutdown.

**Important symbols / configuration described**  
- Doc metadata: `article id="autostart"`, date `25-03-2018`, release `plasma 5.12`, translator credit.  
- Runtime locations called out:
  - `$HOME/.config/autostart/`
  - `$HOME/.config/plasma-workspace/env`
  - `$HOME/.config/plasma-workspace/shutdown`
- Migration paths from KDE4:
  - `$HOME/.kde/Autostart` -> new Plasma 5 paths above.
- Desktop-entry keys/behavior documented:
  - `Name` (displayed as Nama)
  - `Exec` (Perintah)
  - `Hidden=true` when disabled
  - `OnlyShowIn=Plasma` via advanced option
- Script timing modes:
  - Startup / pre-session / shutdown
  - `.sh` extension required for pre-session and shutdown script handling.

**Dependencies / external coupling**  
- KDE DocBook toolchain/entities (`kdedbx45.dtd`, KDE entity references like `&plasma;`, `&systemsettings;`).  
- Depends on Plasma session startup/shutdown mechanics (mentions `startkde` sourcing pre-start scripts).  
- Cross-links to related control modules (`kcmsmserver`, `kded`) via `help:/` URLs.

**Integration role in repository**  
Part of `po/id` localized docs for `plasma-workspace`; serves as end-user guidance aligned with the Autostart settings UI actions (Add Program, Add Script, Remove, Properties, Advanced).

**Risks / accuracy concerns**  
- Version-staleness risk: text targets Plasma `5.12` (2018); behavior/UI labels may differ in newer Plasma versions.  
- Translation quality/terminology inconsistency risk (mixed/awkward Indonesian phrasing) may reduce clarity.  
- Mentions immediate-apply behavior and file operations (copy/symlink/delete); if implementation changed, doc can mislead users.

**Study notes**  
- Useful as a behavior spec for legacy Autostart UX and filesystem conventions.  
- Key practical mapping: UI toggles -> concrete desktop-entry keys and target directories.  
- If researching current behavior, verify against newer Plasma docs/code before treating this as authoritative.

