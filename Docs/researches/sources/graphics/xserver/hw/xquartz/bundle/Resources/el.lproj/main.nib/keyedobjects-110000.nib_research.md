# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/el.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022447-f30887dd25f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/el.lproj/main.nib/designable.nib`

- **Purpose**: Human-readable Interface Builder XIB for XQuartz Greek (`el`) localization. Defines app menus, Dock menu, preferences panel, and app-menu editor panel.
- **Important symbols/config**
  - Root object is `NSApplication` (`File's Owner`) with outlets to `delegate`, `dockMenu`, and main `menu`.
  - Custom controller object `X11Controller` (id `196`) wires many outlets and actions.
  - Key action selectors wired from menu/buttons include: `prefs_show:`, `prefs_changed:`, `toggle_fullscreen:`, `enable_fullscreen_changed:`, `apps_table_show:`, `apps_table_new:`, `apps_table_delete:`, `apps_table_duplicate:`, `x11_help:`, `close_window:`, `minimize_window:`, `zoom_window:`, `next_window:`, `previous_window:`, `bring_to_front:`.
  - Preference tabs cover input/output/clipboard/windows/security; option names are localized Greek strings.
  - XIB metadata: Cocoa runtime, autolayout enabled, deployment identifier `macosx`, IB Cocoa plugin version `17701`.
- **Dependencies**
  - Cocoa/AppKit classes (`NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, `NSButton`, etc.).
  - Custom class `X11Controller` must implement all connected outlets/actions.
  - MacOS nib loading path in XQuartz bundle localization.
- **Integration role**
  - Defines the localized UI contract between nib resources and XQuartz controller logic.
  - Drives runtime behavior by wiring user actions to controller selectors and prefs controls to specific outlet names.
- **Risks**
  - Selector/outlet drift versus `X11Controller` implementation causes runtime failures.
  - Localization edits can accidentally break key equivalents, titles, or semantic hints.
  - Manual XML edits are fragile (IDs/connections/autolayout metadata).
- **Study notes**
  - Treat as source-of-truth for Greek UI text and control wiring.
  - Cross-check against non-localized nib and `X11Controller` implementation when auditing behavior changes.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/el.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose**: Binary keyed-archive nib payload (compiled Interface Builder object graph) for the same localized UI.
- **Important symbols/config**
  - Contains `NSKeyedArchiver` / `IB.objectdata` structures.
  - Embedded class/action/outlet strings match the XIB wiring (e.g., `X11Controller`, `prefs_changed:`, `enable_fullscreen_changed:`, `apps_table_*`, `x11_help:`).
  - Includes menu/control text, geometry frames, table/scroll view metadata, and system color/font descriptors.
- **Dependencies**
  - AppKit keyed-unarchiving runtime.
  - Same `X11Controller` symbol contract as `designable.nib`.
- **Integration role**
  - Runtime-consumable compiled representation of nib content; likely generated from the editable XIB.
  - Preserves full UI object graph for fast loading without XML parsing.
- **Risks**
  - Binary format is hard to diff/review; merge conflicts are effectively opaque.
  - Can silently drift from `designable.nib` if regeneration workflow is inconsistent.
  - Filename suffix (`-110000`) suggests variant/version targeting; selection mechanism is not visible in this snippet.
- **Study notes**
  - Use `ibtool`/`plutil`/nib inspection tools for deterministic comparisons.
  - Verify this file and `designable.nib` are regenerated together in localization updates.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/el.lproj/main.nib/keyedobjects.nib`

- **Purpose**: Primary binary keyed-archive nib for the same Greek `main.nib` resource set.
- **Important symbols/config**
  - Same archive scaffolding (`NSKeyedArchiver`, `NSIBObjectData`) and same functional symbol set as the XML XIB.
  - Includes outlet/action names for `X11Controller`, menu hierarchy symbols, view metrics, colors/fonts, and control state metadata.
  - Very similar to `keyedobjects-110000.nib`, with some low-level serialized differences (object ordering/flags/encoded values).
- **Dependencies**
  - AppKit nib unarchiver and runtime classes.
  - `X11Controller` implementation compatibility for all serialized connections.
- **Integration role**
  - Bundle-time/runtime nib artifact used by localized app startup/UI loading.
  - Works as compiled counterpart to `designable.nib`.
- **Risks**
  - Opaque binary diffs hinder code review and provenance tracking.
  - Multiple keyedobjects variants in one locale increase chance of stale/unsynced artifacts.
  - Small serialization differences can be toolchain-dependent, making reproducibility sensitive.
- **Study notes**
  - Confirm build/tooling path that produces both `keyedobjects.nib` variants.
  - For source research, prioritize `designable.nib` for semantic understanding and use keyedobjects files mainly for packaging/runtime verification.

