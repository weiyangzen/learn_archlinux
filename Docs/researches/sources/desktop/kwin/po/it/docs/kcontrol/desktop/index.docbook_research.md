# Research: sources/desktop/kwin/po/it/docs/kcontrol/desktop/index.docbook

Source group: `group-011050-b661c13aa36e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/it/docs/kcontrol/desktop/index.docbook`

**Purpose**
- Italian DocBook user documentation page for KDE Plasma **Virtual Desktops** settings (`Desktop virtuali`), targeting System Settings/KCM help content.
- Describes end-user operations: add/remove/rename desktops, row layout, switching behavior, and visual effects.

**Important symbols / configuration surfaced**
- Document metadata: `article id="desktop"`, language entity include (`Italian`), date `09/04/2021`, release `Plasma 5.20`.
- UI options documented:
- `Scorrimento ad anello` (wrap-around navigation across edges).
- `Mostra animazione al cambio` with effect choices: slide, cube, fade, or disabled.
- `Mostra visualizzazione su schermo durante il cambio` (OSD on switch).
- `Mostra indicatori per la disposizione dei desktop` (layout indicators).
- Workflow controls: `Aggiungi`, `Rinomina`, remove via trash icon, and desktop row count in switcher.
- Input behavior references: mouse wheel switching and override via `Azioni del mouse` in desktop settings with shortcuts shown (`Alt+D`, `Alt+S`).

**Dependencies**
- KDE DocBook toolchain and DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` via `dtd/kdedbx45.dtd`.
- KDE entity sets/macros (e.g., `&kde;`, author/mail entities, `&Alt;`) resolved externally at build time.
- Translation integration depends on matching current Plasma UI strings and available effects/plugins.

**Integration role**
- Localized help asset in `po/it` path; likely compiled into KDE help/documentation bundles for Italian users.
- Acts as UX-reference text tied to KWin/desktop settings UI behavior rather than executable logic.

**Risks / maintenance concerns**
- UI drift risk: labels, iconography, and available animations may change after Plasma 5.20, making guidance stale.
- Shortcut/path references may become inaccurate if settings navigation changes.
- Translation consistency risk if terminology diverges from current Italian KDE glossary.
- Hardcoded translator emails and old release/date metadata may require policy review or refresh.

**Study notes**
- Treat this as **documentation-source**, not behavior-source; validate runtime behavior in corresponding KCM/QML/C++ modules.
- For repo-wide research, cross-check with:
- Other locale variants for canonical phrasing.
- Upstream English doc to detect translation lag.
- Current KWin virtual desktop settings implementation to confirm option availability.

