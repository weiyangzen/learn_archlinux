# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/ca.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022441-0442601377e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/ca.lproj/main.nib/designable.nib`
- **Purpose:** Human-readable Interface Builder XIB for XQuartz’s Catalan (`ca.lproj`) UI: app menu bar, Dock menu, Preferences panel, and Applications editor panel.
- **Important symbols/configuration:** `File's Owner` is `NSApplication`; custom controller object `X11Controller` (id `196`) is the central integration point. Major outlets include prefs controls (`enable_fullscreen`, `enable_tcp`, `sync_pasteboard*`, `focus_*`, `option_sends_alt`, etc.) and menu items (`toggle_fullscreen_item`, `x11_about_item`). Major actions include `prefs_changed:`, `enable_fullscreen_changed:`, `toggle_fullscreen:`, window actions (`close_window:`, `minimize_window:`), apps-table actions (`apps_table_new:`, `apps_table_delete:`), and help.
- **Dependencies:** AppKit/Cocoa classes (`NSApplication`, `NSMenu`, `NSMenuItem`, `NSPanel`, `NSTabView`, `NSTableView`, etc.); Interface Builder metadata (`toolsVersion=17701`, Cocoa plugin `17701`, deployment identifier `macosx` version `1040`).
- **Integration role:** Defines localized strings and wires UI controls to Objective-C selectors/properties expected by `X11Controller`; this is the source layout/connection definition that runtime nib artifacts are built from.
- **Risks:** Any controller API drift (renamed outlet/action/property) breaks wiring at runtime; localized key equivalents/menu text can create shortcut conflicts; manual edits to object ids/connections can silently desync generated binary nibs.
- **Study notes:** Best read/edit target for behavior and localization auditing. Use it as canonical mapping from UI text -> outlet -> selector.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/ca.lproj/main.nib/keyedobjects-110000.nib`
- **Purpose:** Compiled binary nib archive (`bplist00`) representing the same Catalan UI graph in keyed-object form for runtime unarchiving.
- **Important symbols/configuration:** Contains serialized `NSIBObjectData`, `NSNibConnector`/`NSNibOutletConnector`/`NSNibControlConnector`, classes (`X11Controller`, `NSApplication`, `NSMenu`, `NSPanel`, etc.), and the same outlet/action names seen in `designable.nib` (e.g., `prefs_changed:`, `toggle_fullscreen:`, `apps_table_show:`). Includes encoded UI strings, geometry, and color/font payloads.
- **Dependencies:** Cocoa unarchiving/runtime nib loader; exact object-key schema depends on the Interface Builder/Xcode version that produced this binary.
- **Integration role:** Runtime-consumable artifact for localized nib loading; avoids parsing XML at runtime.
- **Risks:** Not practical for manual review; merge conflicts are opaque; small source changes create large binary diffs; hard to verify semantic differences without tooling.
- **Study notes:** Treat as generated. Use `plutil -p`, `ibtool --objects/--connections`, or reconvert to XML for diff/inspection against source XIB.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/ca.lproj/main.nib/keyedobjects.nib`
- **Purpose:** Another compiled binary nib archive for the same localized UI bundle, also in keyed-object format.
- **Important symbols/configuration:** Structure and symbol set substantially mirror `keyedobjects-110000.nib` (same controller/action/outlet vocabulary and Catalan strings). The dump suggests minor archive-schema differences (e.g., key set variations) rather than functional UI redesign.
- **Dependencies:** Same AppKit nib unarchiving pipeline; version-sensitive keyed-object schema.
- **Integration role:** Runtime nib payload used by XQuartz localization resources; likely paired with toolchain/version compatibility expectations in the bundle.
- **Risks:** Coexistence of multiple keyedobjects variants can cause confusion during maintenance/release if regeneration steps are inconsistent; binary-only edits are unsafe.
- **Study notes:** For behavior changes, edit `designable.nib` then regenerate binary nibs consistently; verify both keyedobjects files are produced by the intended build/export process.

