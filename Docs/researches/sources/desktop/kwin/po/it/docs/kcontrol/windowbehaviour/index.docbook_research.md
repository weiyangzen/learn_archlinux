# Research: sources/desktop/kwin/po/it/docs/kcontrol/windowbehaviour/index.docbook

Source group: `group-011057-bc35f27c349a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/it/docs/kcontrol/windowbehaviour/index.docbook`

- **Purpose**: Italian DocBook help page for the KWin “Window Behavior” System Settings module. It documents how focus, raising, titlebar/window mouse actions, movement/snapping, and advanced placement behaviors work for users.
- **Important symbols/configuration**:
  - Doc type and entities: KDE DocBook variant (`kdedbx45.dtd`), language entity switched to Italian.
  - Root metadata: `<article id="windowbehaviour" ...>`, release marker `Plasma 5.26`, date `31/8/2022`.
  - Stable section IDs used for navigation/cross-reference: `focus`, `titlebar-actions`, `window-actions`, `movement`, `advanced`, plus deep anchors like `advanced-unshading`, `advanced-placement`, `focus-multiscreen`.
  - Semantic option matrices: focus policies, focus-stealing prevention levels, titlebar click/wheel actions, modifier+mouse actions, snap-zone parameters, virtual desktop behavior.
- **Dependencies**:
  - KDE documentation toolchain + DocBook entities (`&kwin;`, `&plasma;`, key symbols like `&Alt;`).
  - Internal `linkend` references depend on matching section IDs.
  - Content depends on KWin behavior and Plasma settings UI terminology.
- **Integration role**:
  - Localized user documentation under `po/it/docs`, likely surfaced in KDE Help/System Settings help integration.
  - Acts as behavioral reference for KWin configuration UX, including constraints (e.g., some options only with specific focus policy, multi-screen conditional visibility, X11-only remembered positions).
- **Risks / quality flags**:
  - **Version drift risk**: text anchored to Plasma 5.26 may diverge from newer UI labels/behavior.
  - **Translation consistency risk**: some duplicated directional descriptions in wheel-action entries (up/down text repetition) suggest possible copy/paste issues.
  - **Behavior caveat sensitivity**: warns certain focus modes break/limit features (focus-stealing prevention, `Alt+Tab`), so mistranslation here would be high impact.
- **Study notes**:
  - Treat this as a **user-facing behavior contract**, not implementation logic.
  - For source-level correlation, map these section IDs/options to KWin KCM config keys and UI strings in non-`po` modules.
  - Verify repeated wheel-action lines against upstream English source to confirm whether they are translation defects or inherited text issues.

