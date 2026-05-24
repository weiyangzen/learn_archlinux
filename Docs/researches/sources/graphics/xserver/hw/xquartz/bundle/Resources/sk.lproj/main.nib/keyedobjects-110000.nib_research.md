# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/sk.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022471-2573c8130b31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/sk.lproj/main.nib/designable.nib`

- **Purpose:** Human-readable Interface Builder XIB for XQuartz Slovak (`sk.lproj`) main UI: app menus, preferences panel, app-list editor panel, and dock menu wiring.
- **Important symbols/configuration:** `File's Owner` is `NSApplication`, delegate is `X11Controller` (`id=196`), main menu is `id=29`, dock menu is `id=423`. `X11Controller` exposes many outlets for prefs controls (`enable_fullscreen`, `enable_tcp`, `sync_*`, `focus_*`, `click_through`, etc.) and menu items (`toggle_fullscreen_item`, `x11_about_item`). Many actions map to selectors like `prefs_changed:`, `enable_fullscreen_changed:`, `apps_table_*`, `close_window:`, `next_window:`, `toggle_fullscreen:`, `x11_help:`.
- **Dependencies:** AppKit/Cocoa classes (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, `NSButton`, etc.) plus project class `X11Controller` implementing all bound selectors/outlets.
- **Integration role:** Defines localized Slovak UI text and interaction bindings for XQuartz startup NIB (`MainMenu`, prefs window `x11_prefs`, app editor `x11_apps`) consumed by runtime nib loading.
- **Risks:** Selector/outlet drift can break UI at runtime; many fixed-frame controls despite Auto Layout can regress on newer macOS sizing; localization text changes can desync with behavior labels/warnings.
- **Study notes:** Treat this as source-of-truth editable UI definition; cross-check against `en.lproj` for semantic parity and verify all `X11Controller` selectors exist.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/sk.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose:** Binary keyed-archive NIB artifact for the same Slovak main interface, in an alternate/versioned keyedobjects format (`-110000` suffix).
- **Important symbols/configuration:** Serialized objects include `X11Controller`, `NSApplication`, menus/windows, outlet names (`enable_fullscreen`, `sync_pasteboard`, `apps_table`, etc.), and action selectors (`prefs_changed:`, `apps_table_show:`, `toggle_fullscreen:`). UTF-16 menu/prefs Slovak strings are embedded.
- **Dependencies:** `NSKeyedArchiver`/AppKit nib unarchiving path and matching Objective-C runtime classes/selectors.
- **Integration role:** Precompiled nib payload used for runtime loading/performance/compatibility; functionally mirrors `designable.nib` content.
- **Risks:** Binary format is hard to review/merge manually; silent divergence from `designable.nib` is possible; corruption or stale regeneration can cause runtime nib load failures.
- **Study notes:** Inspect via `plutil`/`ibtool`/`nibtool` rather than raw text; verify regeneration pipeline keeps this file synchronized with editable XIB.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/sk.lproj/main.nib/keyedobjects.nib`

- **Purpose:** Primary binary keyed-archive NIB for Slovak XQuartz main UI (non-`110000` variant), representing compiled Interface Builder object graph.
- **Important symbols/configuration:** Contains same core object graph/signatures as above: `X11Controller` outlets/actions, main menu/dock menu, prefs/app-editor windows (`x11_prefs`, `x11_apps`), tabbed prefs sections, and Slovak localized UI strings.
- **Dependencies:** Cocoa nib unarchiver plus exact class/selector compatibility with XQuartz controller code.
- **Integration role:** Runtime-consumed compiled nib counterpart to `designable.nib`; likely the default keyedobjects artifact in this bundle.
- **Risks:** Same binary-maintenance risks as `keyedobjects-110000.nib`; potential format/version skew between the two keyed files; difficult code review signal in diffs.
- **Study notes:** Compare this and `keyedobjects-110000.nib` only via structured nib/plist tools; prioritize validating semantic equivalence to `designable.nib` after any UI/localization change.

