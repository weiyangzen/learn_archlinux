# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/pl.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022461-164da3471afc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/pl.lproj/main.nib/designable.nib`
- **Purpose:** Interface Builder source (`.xib`) for the Polish (`pl.lproj`) XQuartz app UI: main menu, preferences panel, app-list editor panel, and Dock menu.
- **Important symbols/configuration:** `NSApplication` file owner routes `delegate`, `dockMenu`, and `menu`; central controller is custom class `X11Controller` (id `196`) with many outlets and actions.
- **Key UI wiring:** Menu actions call selectors like `prefs_show:`, `toggle_fullscreen:`, `apps_table_show:`, `close_window:`, `minimize_window:`, `next_window:`, `x11_help:`; most preference controls call `prefs_changed:`, plus `enable_fullscreen_changed:`.
- **Preferences scope exposed in UI:** Input (mouse emulation, key equivalents, keymap, Option-as-Alt, scroll direction), Output (color depth, fullscreen, fullscreen menu bar), Clipboard sync matrix (`CLIPBOARD`/`PRIMARY`/macOS pasteboard), Window focus behavior, Security (`enable_auth`, `enable_tcp`).
- **Dependencies:** AppKit/NIB loader and a matching `X11Controller` implementation with all referenced selectors/outlets; localization text is embedded directly in Polish.
- **Integration role + risks + study notes:** This is the editable source-of-truth for this locale; compiled `.nib` files should be regenerated from it. Main risks are stale outlet/action links and localization drift. Best study path is mapping each outlet/control ID to corresponding `X11Controller` property/handler.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/pl.lproj/main.nib/keyedobjects-110000.nib`
- **Purpose:** Binary keyed-archive compiled NIB payload (runtime-targeted variant, likely for a specific macOS generation per `-110000` suffix).
- **Important symbols/configuration:** Serialized AppKit object graph includes `NSApplication`, `X11Controller`, menus, panels, table columns, controls, fonts/colors, and the same Polish strings/selectors seen in `designable.nib`.
- **Dependencies:** `NSKeyedArchiver` + Cocoa/AppKit class availability at load time; exact selector/outlet names must match runtime classes.
- **Integration role:** Runtime-consumable artifact used instead of editable XML for loading localized UI.
- **Risks:** Binary format is hard to diff/review, easy to desync from source XIB, and brittle if controller API changes (load-time failures for missing outlets/actions).
- **Study notes:** Treat as generated output; inspect with `plutil`/`ibtool` when debugging load issues, but make edits in `designable.nib` and recompile.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/pl.lproj/main.nib/keyedobjects.nib`
- **Purpose:** Default compiled binary keyed-archive NIB for the same Polish UI bundle.
- **Important symbols/configuration:** Near-identical serialized object graph to `keyedobjects-110000.nib` (same controller/menu/prefs content), with archive-level serialization differences (e.g., additional keys such as `NSTableViewStyle` in this dump).
- **Dependencies:** Same AppKit + `X11Controller` symbol contract as other NIB artifacts.
- **Integration role:** Baseline compiled resource for this localization; likely fallback/default alongside version-suffixed keyedobjects variant(s).
- **Risks:** Maintaining multiple compiled NIB variants can create silent divergence; binary merge conflicts and accidental manual edits are high risk.
- **Study notes:** Compare this and `keyedobjects-110000.nib` only for packaging/runtime compatibility questions; functional intent should be reviewed from `designable.nib`.

