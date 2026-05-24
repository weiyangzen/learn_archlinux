# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_TW.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022483-467ec21613dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_TW.lproj/main.nib/designable.nib`

**Purpose**
- Human-readable Interface Builder XIB for XQuartz Traditional Chinese (`zh_TW`) UI.
- Defines app main menu, Dock menu, Preferences panel, and “Application Menu” editor panel.

**Important symbols / configuration**
- Root objects: `NSApplication` (File’s Owner), `X11Controller` (id `196`), `NSPanel` windows.
- Key menu/action wiring to `X11Controller`: `prefs_show:`, `apps_table_show:`, `toggle_fullscreen:`, `close_window:`, `minimize_window:`, `zoom_window:`, `next_window:`, `previous_window:`, `bring_to_front:`, `x11_help:`.
- Preference outlets map UI controls to controller properties (examples):  
  `enable_fullscreen`, `enable_fullscreen_menu`, `enable_keyequivs`, `option_sends_alt`, `sync_pasteboard*`, `focus_follows_mouse`, `focus_on_new_window`, `enable_auth`, `enable_tcp`, `depth`.
- Localized strings are embedded directly in menu items and control labels.

**Dependencies**
- Cocoa/AppKit runtime (`com.apple.InterfaceBuilder.CocoaPlugin`, `NSMenu`, `NSPanel`, `NSTableView`, etc.).
- XQuartz-specific Objective-C class `X11Controller` and its selectors/outlets.
- macOS deployment metadata present in document header.

**Integration role**
- Source-of-truth editable UI definition for this locale; compiled `.nib` artifacts are derived from this and loaded at runtime.

**Risks**
- Selector/outlet drift: renaming methods/properties in `X11Controller` without updating nib causes runtime crashes/warnings.
- Localization drift: translated labels can diverge from behavior or from other locales.
- UI behavior coupling: many prefs share generic `prefs_changed:`; subtle logic bugs can be hard to trace from nib alone.

**Study notes**
- Use this file for semantic review and localization QA.
- Cross-check each outlet/action against `X11Controller` header/implementation when changing prefs UI.


## `sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_TW.lproj/main.nib/keyedobjects-110000.nib`

**Purpose**
- Binary `NSKeyedArchiver` nib object graph for the same UI; machine-generated build artifact.

**Important symbols / configuration**
- Encodes classes/connectors seen in designable nib: `NSApplication`, `X11Controller`, `NSNibOutletConnector`, `NSNibControlConnector`, menus/panels/table views.
- Contains serialized selector strings and outlet names (e.g., `prefs_changed:`, `toggle_fullscreen:`, `apps_table_*`, `sync_*`, `enable_*`).
- Includes archived visual/state metadata (frames, flags, colors, fonts, table columns).

**Dependencies**
- AppKit nib unarchiving at runtime.
- Exact Objective-C symbol names referenced in archived connectors.

**Integration role**
- Runtime-loadable compiled form consumed by Cocoa nib loader; typically produced by Xcode/ibtool from editable nib sources.

**Risks**
- Not hand-editable in practice; opaque binary diffs make reviews difficult.
- Easy for stale/generated artifact mismatch if source nib changes but compiled output isn’t refreshed.
- Merge conflicts are painful and often unresolved semantically.

**Study notes**
- Treat as derived artifact; inspect with tooling (`ibtool`, `plutil`) when needed.
- Prefer reviewing/editing `designable.nib`, then regenerating binary nibs.


## `sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_TW.lproj/main.nib/keyedobjects.nib`

**Purpose**
- Another compiled binary nib archive for the same locale and interface set.

**Important symbols / configuration**
- Mirrors the same object graph pattern as `keyedobjects-110000.nib` (menus, prefs panel, app table editor, connectors to `X11Controller`).
- Serialized connector/action/outlet names match runtime contract.
- Appears to include additional archived table-view style metadata (e.g., `NSTableViewStyle` key present in stream), suggesting a different tool/runtime serialization variant.

**Dependencies**
- Same as above: Cocoa nib unarchiver + XQuartz controller symbols.

**Integration role**
- Alternate/primary compiled nib payload (project-specific packaging may choose one file by build/runtime path).

**Risks**
- Two near-duplicate compiled nibs can drift; unclear precedence may cause locale/UI inconsistencies across builds.
- Binary artifacts are fragile under manual edits and code review.

**Study notes**
- Verify build scripts or bundle-loading code to confirm which keyedobjects file is authoritative.
- If both are required for compatibility, enforce regeneration of both from the same source nib in CI/build steps.

