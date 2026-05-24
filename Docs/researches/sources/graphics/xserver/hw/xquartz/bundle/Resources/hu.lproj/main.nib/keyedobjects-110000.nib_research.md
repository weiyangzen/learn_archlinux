# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/hu.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022455-afd7b4db901e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/hu.lproj/main.nib/designable.nib`

- **Purpose**: Human-readable Interface Builder XIB for XQuartz’s Hungarian (`hu.lproj`) app UI. Defines main menu, Dock menu, preferences panel, and “Applications” editor panel.
- **Important symbols/config**:
  - Root document: Cocoa XIB, `useAutolayout="YES"`, deployment `macosx` version `1040`, Cocoa plugin `17701`.
  - File owner is `NSApplication` with outlets to `delegate`, `dockMenu`, and main `menu`.
  - Central controller object: `X11Controller` (`id=196`) with many outlets (`enable_fullscreen`, `sync_pasteboard*`, `focus_follows_mouse`, `apps_table`, etc.).
  - Actions wired to controller/app: `prefs_show:`, `prefs_changed:`, `toggle_fullscreen:`, `enable_fullscreen_changed:`, window ops (`close_window:`, `minimize_window:`), app-table ops (`apps_table_new:`, `apps_table_delete:`), help (`x11_help:`).
  - Preferences UI tabs cover Input, Output, Clipboard, Windows, Security; all strings are Hungarian-localized.
- **Dependencies**:
  - AppKit/Cocoa classes (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, `NSButton`, etc.).
  - Runtime dependency on `X11Controller` implementing all declared outlets/selectors.
- **Integration role**:
  - Source-of-truth editable UI for this locale; compiled into keyed nib archives used at runtime.
  - Connects UI controls directly to XQuartz behavior/state via `X11Controller`.
- **Risks**:
  - Outlet/selector drift causes load-time/action failures (`unrecognized selector`, nil outlets).
  - Localization can drift semantically from behavior (notably security/clipboard wording).
  - Mixed fixed frames + autolayout can produce layout regressions on newer macOS/UI scaling.
- **Study notes**:
  - Treat this file as the maintainable localization/edit surface.
  - When changing menu items or prefs options, verify matching controller symbols and localized text consistency across other `.lproj`.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/hu.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose**: Binary NSKeyedArchiver representation of the same nib graph for runtime loading (compiled form, not hand-editable).
- **Important symbols/config**:
  - Contains serialized `NSIBObjectData`, `NSNibConnector`/`NSNibOutletConnector`/`NSNibControlConnector`, object graph, frames, colors/fonts, and Hungarian UI strings.
  - Encodes the same controller wiring (`X11Controller`, actions/outlets) and menus/panels defined in `designable.nib`.
- **Dependencies**:
  - Cocoa nib unarchiving machinery and exact class/selector availability at runtime.
  - Build pipeline that generates this from the designable source.
- **Integration role**:
  - Runtime artifact used by XQuartz to instantiate localized UI quickly without parsing XIB XML.
  - Likely a versioned compiled variant (`-110000`) kept for compatibility/toolchain reasons.
- **Risks**:
  - Manual edits are unsafe and non-reviewable.
  - Can become stale if `designable.nib` changes without regenerating compiled nibs.
- **Study notes**:
  - For source research, inspect only for confirming serialized symbols/strings; make functional edits in `designable.nib`, then regenerate.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/hu.lproj/main.nib/keyedobjects.nib`

- **Purpose**: Primary compiled keyed nib archive for this localized UI (binary plist).
- **Important symbols/config**:
  - Same serialized structure as above: `NSIBObjectData`, object IDs, menu/action wiring, control metadata, localized strings.
  - Appears near-identical in content to `keyedobjects-110000.nib`, with archive-level/key-order/version nuances.
- **Dependencies**:
  - Same Cocoa unarchiver/runtime class and selector dependencies as other compiled nib.
- **Integration role**:
  - Runtime-loaded companion artifact to `designable.nib`; part of localization bundle consumed by XQuartz launch/UI init.
- **Risks**:
  - Duplication with `keyedobjects-110000.nib` can hide divergence if regeneration/update scripts miss one file.
  - Binary diffs are hard to audit in code review.
- **Study notes**:
  - Compare this and `keyedobjects-110000.nib` only when debugging packaging/toolchain issues.
  - Standard workflow should treat this as generated output from the designable source.

