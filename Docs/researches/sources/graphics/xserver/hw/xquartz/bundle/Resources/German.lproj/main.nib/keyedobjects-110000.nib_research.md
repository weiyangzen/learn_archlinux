# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/German.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022431-cfa92a103b0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/German.lproj/main.nib/designable.nib`
- **Purpose**: Human-readable Interface Builder XIB for the German-localized XQuartz app UI (`MainMenu`, preferences panel, app menu editor panel, dock menu).
- **Important symbols/configuration**:
  - `File's Owner` is `NSApplication`; delegates/menu targets connect to custom object `X11Controller` (`id=196`).
  - Major selectors wired to `X11Controller`: `prefs_show:`, `apps_table_show:`, `apps_table_new:`, `apps_table_delete:`, `apps_table_duplicate:`, `toggle_fullscreen:`, `enable_fullscreen_changed:`, `next_window:`, `previous_window:`, `bring_to_front:`, `x11_help:`, plus many `prefs_changed:`.
  - Outlets map UI controls to controller properties such as `enable_auth`, `enable_tcp`, `sync_pasteboard*`, `focus_follows_mouse`, `click_through`, `option_sends_alt`, `depth`, `toggle_fullscreen_item`.
  - Uses Cocoa runtime with autolayout enabled; declares macOS deployment `1040` and Cocoa plugin metadata.
- **Dependencies**: Cocoa/AppKit classes (`NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, etc.) and a matching ObjC implementation of `X11Controller` with all referenced outlets/selectors.
- **Integration role**: Source-of-truth editable UI resource for `German.lproj`; drives localized labels and behavior wiring for XQuartz menus/preferences.
- **Risks**:
  - Selector/outlet drift if `X11Controller` API changes.
  - Multiple tab items share identifier `"2"`; harmless if not used programmatically, risky if code assumes unique identifiers.
  - Localization-only edits can unintentionally change behavior wiring, not just strings.
- **Study notes**: Best file for auditing UX text, control wiring, and feature toggles; compare directly with controller header/implementation for contract validation.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/German.lproj/main.nib/keyedobjects-110000.nib`
- **Purpose**: Binary `NSKeyedArchiver` form of the same nib object graph (compiled/runtime-oriented).
- **Important symbols/configuration**:
  - Contains serialized classes/keys like `NSIBObjectData`, `NSNibConnector`, `NSNibOutletConnector`, menu/item trees, panels, tables, controls.
  - Preserves German UI strings and action names (`prefs_changed:`, `toggle_fullscreen:`, etc.), indicating behavior linkage is embedded here too.
- **Dependencies**: AppKit runtime unarchiving and identical Objective-C symbol availability at runtime.
- **Integration role**: Packaged nib artifact used by macOS nib loader; effectively machine form of `designable.nib`.
- **Risks**:
  - Hard to review/diff; merge conflicts or corruption are difficult to detect manually.
  - Can become stale relative to `designable.nib` if regeneration step is missed.
- **Study notes**: Use `plutil`/`ibtool` conversion for forensic diffs; treat as generated artifact unless build process explicitly requires checked-in binaries.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/German.lproj/main.nib/keyedobjects.nib`
- **Purpose**: Another binary keyed-object nib archive for the same German `main.nib` payload.
- **Important symbols/configuration**:
  - Same structural signatures as the `-110000` file: `NSKeyedArchiver`, connector graphs, German menu/prefs strings, `X11Controller` action/outlet serialization.
  - Appears near-duplicate but not guaranteed byte-identical; may encode tooling/version-specific serialization differences.
- **Dependencies**: Same as above (AppKit unarchiver + controller symbol compatibility).
- **Integration role**: Primary/alternate compiled nib payload shipped with localization; exact selection mechanism depends on project tooling.
- **Risks**:
  - Dual binary nibs increase sync risk (one updated, the other not).
  - Binary churn creates noisy VCS diffs and obscures real UI changes.
- **Study notes**: Determine canonical artifact in build scripts/packaging rules; if both are retained, enforce deterministic regeneration and equivalence checks.

