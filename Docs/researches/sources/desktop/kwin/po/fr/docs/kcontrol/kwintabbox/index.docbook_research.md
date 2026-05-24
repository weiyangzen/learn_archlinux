# Research: sources/desktop/kwin/po/fr/docs/kcontrol/kwintabbox/index.docbook

Source group: `group-011016-2f2d4b8799d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/fr/docs/kcontrol/kwintabbox/index.docbook`

**Purpose**
- French DocBook user documentation for KWin’s task switcher (`Alt+Tab`) settings module in KDE System Settings.
- Explains behavior and configuration for two independent switcher profiles: `Principale` and `Alternative`.

**Important symbols / configuration surfaced**
- Document metadata: `<article id="kwintabbox">`, date `04-07-2015`, release `plasma 5.4`.
- Dual profile model: separate effects + shortcuts per main/alternative tab.
- Visualization options documented: `Breeze`, `Défilement circulaire`, `Empilement en perspective`, preview/config buttons, and “Afficher la fenêtre sélectionnée”.
- Shortcut constraints: switcher UI requires modifier-based shortcuts (`Alt`, `Ctrl`) to keep list visible during cycling.
- Content/sort options: MRU vs stacking order, include “Afficher le bureau”, one-window-per-application behavior.
- Window filters: current/all desktops, activities, screens (multi-monitor), minimized state filtering.
- Cross-module linkage: `help:/kcontrol/kwinscreenedges/index.html` for screen-edge navigation alternatives.

**Dependencies**
- KDE DocBook variant DTD: `dtd/kdedbx45.dtd`.
- Entity sets/macros: language/authors/product tokens (e.g., `&language;`, `&plasma;`, translator entities, key entities like `&Alt;`).
- Assumes KWin compositor/effects stack semantics (compositing active/suspended fallback behavior).
- Tied to KDE help infrastructure (`help:/...` URI scheme).

**Integration role in repo/product**
- Localization artifact (`po/fr`) for end-user help, not runtime logic.
- Must stay aligned with upstream module UI labels/options; mismatches can confuse users and translators.
- Acts as reference text for KDE Help Center/System Settings docs in French.

**Risks**
- Temporal drift: content targets Plasma 5.4; options/UI may differ in newer Plasma versions.
- Terminology consistency risk across French localization files (e.g., “réduction”, “empilement”, profile tab names).
- Broken/help-link risk if `help:/kcontrol/kwinscreenedges/index.html` path changes.
- Minor language quality issues in text (typos/grammar) can reduce clarity.

**Study notes**
- Treat this file as documentation/localization domain, not behavior source.
- When auditing related code/docs, map each documented option to current KWin config keys/UI controls to detect stale guidance.
- Check entity definitions in shared French/KDE DocBook include files before editing tokens or metadata.

