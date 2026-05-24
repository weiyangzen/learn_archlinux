# Research: sources/desktop/kwin/po/pt_BR/docs/kcontrol/windowbehaviour/index.docbook

Source group: `group-011126-0048011b2bfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/pt_BR/docs/kcontrol/windowbehaviour/index.docbook`

### Purpose
Brazilian Portuguese (`pt_BR`) DocBook documentation for KWin’s **Window Behavior** settings module in Plasma System Settings. It explains user-facing behavior options for focus, titlebar/window actions, movement snapping, and advanced window-management policies.

### Important symbols / configuration surfaces
- Doc metadata and localization:
  - `<!ENTITY % Brazilian-Portuguese "INCLUDE">`
  - `<article id="windowbehaviour" lang="&language;">`
  - `<date>31/08/2022</date>`, `<releaseinfo>Plasma 5.26</releaseinfo>`
- Major section IDs map to settings pages:
  - `focus`, `titlebar-actions`, `window-actions`, `movement`, `advanced`
- Key option groups documented:
  - Focus policies (6 variants): click-to-focus, focus-follows-mouse variants, focus-under-mouse variants
  - Focus-stealing prevention levels: `Nenhum`, `Baixa`, `Médio`, `Alta`, `Extremo`
  - Raise behavior, multi-screen focus separation
  - Titlebar/frame click, double-click, wheel, maximize-button actions
  - Inactive-window input behavior and modifier-based actions (`Meta`/`Alt`)
  - Movement snap zones (screen edge/window/center)
  - Advanced placement modes, utility-window hiding, virtual desktop behavior
- Cross-reference anchors:
  - `advanced-unshading`, `focus-multiscreen`, `advanced-remember-positions`

### Dependencies
- Depends on KDE DocBook toolchain and entities (`dtd/kdedbx45.dtd`, KDE entity macros like `&kwin;`, `&plasma;`, `&Alt;`, `&Tab;`).
- Content depends on KWin feature availability and backend specifics (explicitly notes X11-only behavior for remembered app window positions, not Wayland).

### Integration role
- Serves as localized help text tied to KWin/System Settings UI.
- Encodes conceptual contract between UI controls and behavior semantics for Portuguese-speaking users.
- Links behavior across modules (Notifications, Screen Edges, Window Rules), helping users navigate related configuration areas.

### Risks / maintenance concerns
- **Feature drift risk**: Documentation references Plasma 5.26; behavior/options may diverge in newer Plasma/KWin releases.
- **Backend caveat sensitivity**: X11 vs Wayland limitations must stay accurate; stale notes can mislead users.
- **Terminology consistency risk**: Repeated action labels across sections need strict consistency with actual UI strings to avoid translation/UI mismatch.
- **Complex-policy comprehension risk**: Focus policy interactions (`focus-under-mouse` and Alt+Tab/focus-stealing notes) are easy to misconfigure and require precise wording.

### Study notes
- Treat this file as a **behavior specification narrative**, not code: section IDs and labels are the key mapping points.
- For research traceability, compare this doc against:
  - Current KWin settings schema/UI labels
  - Backend-dependent behavior docs (X11/Wayland)
  - Other locale versions to detect translation drift or missing option updates.

