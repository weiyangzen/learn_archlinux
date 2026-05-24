# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/th.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022475-1e522bff0948`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/th.lproj/main.nib/designable.nib`

- **Purpose:** Human-readable Interface Builder XIB for XQuartz Thai (`th.lproj`) main UI: app menu bar, dock menu, preferences panel, and app-list editor panel.
- **Important symbols/config:** Central controller object is `X11Controller` (`id=196`) with many outlets and actions. Key selectors include `prefs_changed:`, `enable_fullscreen_changed:`, `toggle_fullscreen:`, `apps_table_show:`, `apps_table_new:`, `apps_table_delete:`, `apps_table_duplicate:`, window ops (`close_window:`, `minimize_window:`, `zoom_window:`), and help/about actions.
- **Dependencies:** AppKit/Cocoa nib runtime (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, `NSButton`, etc.) plus XQuartz Objective-C controller implementation matching all outlet/action names.
- **Integration role:** Defines localized Thai UX text and wires UI controls to runtime behavior; this is the editable source that compiled nib archives are derived from.
- **Risks:** Fixed-frame-heavy layout despite `useAutolayout="YES"` may be fragile with font/OS changes; any selector/outlet drift versus `X11Controller` causes runtime breakage; localization edits can desync from compiled nib artifacts.
- **Study notes:** Trace each outlet/action into `X11Controller` implementation to map preference keys and side effects. Pay special attention to security/network toggles and clipboard sync options because they affect runtime policy and interoperability.

---

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/th.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose:** Binary `NSKeyedArchiver` nib object graph for the same Thai UI, intended for runtime loading (compiled form, not hand-editable).
- **Important symbols/config:** Contains serialized classes/connectors (`NSIBObjectData`, `NSNibConnector`, `NSNibOutletConnector`, `NSNibControlConnector`), same controller/action names, menu/window structures, and localized Thai strings. Also embeds AppKit rendering metadata (fonts/colors, e.g., Generic Gray Gamma 2.2 profile).
- **Dependencies:** macOS nib unarchiver/AppKit plus exact Objective-C symbol compatibility (`X11Controller` selectors/outlets and standard Cocoa classes).
- **Integration role:** Runtime-consumable nib payload likely paired with other keyedobject variants for compatibility/versioned loading.
- **Risks:** Binary format is opaque and hard to review/diff; manual edits are unsafe; if regenerated with different Xcode/AppKit versions, connector IDs or serialized metadata can drift unexpectedly.
- **Study notes:** Treat as build artifact. Validate it against `designable.nib` after any UI/localization change; verify selector parity and panel/menu wiring through runtime smoke tests.

---

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/th.lproj/main.nib/keyedobjects.nib`

- **Purpose:** Primary compiled binary nib archive for the same Thai main nib content.
- **Important symbols/config:** Mirrors `keyedobjects-110000.nib` structure: serialized menus, panels, table columns, control states, outlets/actions to `X11Controller`, and Thai-localized labels/messages.
- **Dependencies:** Same as above: AppKit nib loader + matching controller symbols in XQuartz.
- **Integration role:** Main runtime nib object data that corresponds to `designable.nib`; participates in localized resource loading under `th.lproj`.
- **Risks:** Duplicate compiled nib files (`keyedobjects.nib` and `keyedobjects-110000.nib`) can diverge; regressions may appear only at runtime if one archive is stale.
- **Study notes:** Compare this file and `keyedobjects-110000.nib` during build/release checks to understand why both exist (toolchain/version compatibility) and ensure both are regenerated together when UI changes.

