# Research: sources/desktop/kwin/po/uk/docs/kcontrol/windowbehaviour/index.docbook

Source group: `group-011216-d21054dcbd02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/uk/docs/kcontrol/windowbehaviour/index.docbook`

- **Purpose**
  - Ukrainian DocBook localization of KWin “Window Behavior” settings documentation (System Settings module).
  - Explains user-facing behavior across tabs: Focus, Titlebar Actions, Window Actions, Movement/Snapping, Advanced options.

- **Important symbols / configuration surface**
  - Doc metadata: `<article id="windowbehaviour" ...>`, date `31 серпня 2022 року`, release `Плазма 5.26`.
  - Structural anchors used for navigation and cross-links:
    - `sect2` ids: `focus`, `titlebar-actions`, `window-actions`, `movement`, `advanced`.
    - Key deep-link ids: `focus-focuspolicy`, `focus-focusstealing`, `focus-multiscreen`, `advanced-placement`, `advanced-remember-positions`, `advanced-virtual-desktop-behavior`.
  - Rich option enumerations via `<variablelist>` for:
    - Focus policies (6 modes), focus-stealing prevention levels, raise behavior.
    - Mouse actions on titlebar/frame/window, maximize-button mappings.
    - Snapping (“zones of attraction”), placement strategies, virtual desktop behavior.
  - Cross references via `<link linkend="...">` connect related sections (e.g., unshading and multi-screen notes).

- **Dependencies**
  - KDE DocBook stack (`kdedbx45.dtd`), entities (`&kwin;`, `&Alt;`, author entities, language entity).
  - Translation pipeline assumptions for `po/uk` docs and entity resolution.
  - Semantic dependency on KWin behavior and Plasma UI wording (must match runtime settings labels).

- **Integration role**
  - Serves as localized help content for KWin window-management settings in KDE/Plasma docs.
  - Acts as authoritative UX explanation for setting semantics, interactions, and caveats (X11/Wayland differences, multi-monitor behavior).

- **Risks / maintenance concerns**
  - **Version drift:** marked for Plasma 5.26; options/labels may change in newer Plasma/KWin.
  - **Platform caveat sensitivity:** explicitly notes X11-only behavior for remembered positions; can become stale as Wayland support evolves.
  - **Terminology consistency risk:** many near-duplicate action names across sections increase mistranslation risk.
  - **Behavioral coupling risk:** docs describe nuanced interactions (focus vs raise, anti-focus-stealing incompatibilities); mismatches are user-visible.

- **Study notes**
  - Treat this file as a behavior matrix for KWin input/focus policy, not just prose.
  - For audits, verify section ids and `<link linkend>` targets first, then compare option labels against current UI strings.
  - High-value verification targets: focus-policy descriptions, anti-focus-stealing levels, multi-screen focus split, X11/Wayland notes, and virtual-desktop activation behavior.

