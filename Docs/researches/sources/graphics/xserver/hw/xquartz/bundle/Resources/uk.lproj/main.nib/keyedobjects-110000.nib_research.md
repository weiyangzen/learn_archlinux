# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/uk.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022479-77ccf4f79285`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/uk.lproj/main.nib/designable.nib`

- **Purpose**: Human-readable Interface Builder XIB for the Ukrainian (`uk.lproj`) XQuartz app UI: main menu, Preferences panel, “Edit Programs” panel, and Dock menu.
- **Important symbols/config**:
  - File owner is `NSApplication`; outlets connect `delegate`, `dockMenu`, and `menu`.
  - Central controller object is `X11Controller` (id `196`) with many outlets (prefs controls, menu items, table, dock submenu separators).
  - Key actions/selectors wired to `X11Controller`: `prefs_show:`, `prefs_changed:`, `enable_fullscreen_changed:`, `toggle_fullscreen:`, `apps_table_show/new/delete/duplicate:`, `x11_help:`, window actions (`close_window:`, `minimize_window:`, `zoom_window:`, `next_window:`, `previous_window:`, `bring_to_front:`).
  - Document config: Cocoa XIB, `targetRuntime="MacOSX.Cocoa"`, `useAutolayout="YES"`, deployment `macosx 10.4`.
  - Two main panels with autosave names: `x11_prefs` and `x11_apps`.
- **Dependencies**:
  - AppKit classes (`NSApplication`, `NSMenu`, `NSPanel`, `NSTableView`, `NSTabView`, etc.).
  - Runtime Objective-C methods/properties on `X11Controller` must match outlet/action names.
- **Integration role**:
  - Locale-specific UI contract between Cocoa nib loading and XQuartz controller logic.
  - Defines which preference toggles and menu commands are exposed in Ukrainian.
- **Risks**:
  - Outlet/action drift if `X11Controller` API changes.
  - Shortcut/localized-title inconsistency risks UX regressions.
  - Mixed fixed frames + autolayout may behave differently across macOS versions/scales.
  - Some repeated tab identifiers (e.g., multiple `identifier="2"`) can complicate programmatic tab targeting.
- **Study notes**:
  - Treat as authoritative editable source for UI intent/localized strings.
  - Cross-check every selector/outlet in `X11Controller` implementation before refactors.

---

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/uk.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose**: Binary `NSKeyedArchiver` nib object graph for the same Ukrainian UI resources; machine-generated form of Interface Builder data.
- **Important symbols/config (observable)**:
  - Contains serialized AppKit object graph (`NSApplication`, `NSMenu`, `NSNibConnector`, `NSTableView`, `NSWindowTemplate`, etc.).
  - Contains same key outlet/action names seen in XIB (`prefs_changed:`, `enable_fullscreen_changed:`, `apps_table_*`, `x11_help:`, window actions).
  - Includes localized Ukrainian strings and menu/prefs text.
- **Dependencies**:
  - Loaded by Cocoa nib runtime; tightly coupled to exact class/action/outlet names.
  - Depends on nib compilation pipeline matching target macOS nib expectations.
- **Integration role**:
  - Runtime-consumable compiled artifact for this locale; likely used directly by bundle loading on some paths.
- **Risks**:
  - Not human-reviewable; hard to audit in diffs/merges.
  - Potential drift from `designable.nib` if regeneration is skipped.
  - Filename suggests variant-specific build output (`-110000`), so wrong selection logic could load stale/incorrect archive.
- **Study notes**:
  - Do not hand-edit.
  - Regenerate from XIB and verify nib-loading path picks the intended variant.

---

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/uk.lproj/main.nib/keyedobjects.nib`

- **Purpose**: Primary binary keyed nib archive for the same Ukrainian main nib content.
- **Important symbols/config (observable)**:
  - Same structural signatures as `keyedobjects-110000.nib`: AppKit classes, serialized connectors, Ukrainian strings, `X11Controller` outlets/actions.
  - Includes serialized table/panel/menu metadata (frames, autosave names, control flags).
- **Dependencies**:
  - Cocoa nib loader + `X11Controller` runtime API compatibility.
  - Build tooling that compiles XIB into keyed archive.
- **Integration role**:
  - Default compiled nib payload for `uk.lproj/main.nib`; likely the normal runtime nib.
  - Acts as binary counterpart to `designable.nib`.
- **Risks**:
  - Same binary-maintenance risks: opaque diffs, conflict-prone, easy desync from source XIB.
  - Coexistence with `keyedobjects-110000.nib` increases ambiguity unless loader/build rules are explicit.
- **Study notes**:
  - Keep `designable.nib` as source-of-truth and regenerate both keyed archives together.
  - If behavior differs by OS/toolchain, document when each keyedobjects file is produced/used.

