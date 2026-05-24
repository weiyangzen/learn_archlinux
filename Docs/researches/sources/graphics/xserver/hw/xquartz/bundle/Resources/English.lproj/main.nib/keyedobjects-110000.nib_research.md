# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/English.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022427-e820e9efe1fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/English.lproj/main.nib/designable.nib`
- **Purpose:** Human-readable Interface Builder source (`.xib`) for XQuartz main app UI: menu bar, Dock menu, Preferences panel, and “Application Menu” editor panel.
- **Important symbols/configuration:** `X11Controller` (`id=196`) is the central controller with many outlets (`enable_tcp`, `enable_auth`, `sync_*`, `focus_*`, `apps_table`, `toggle_fullscreen_item`) and actions (`prefs_changed:`, `toggle_fullscreen:`, `enable_fullscreen_changed:`, window/menu commands). `NSApplication` owner wires `delegate`, `dockMenu`, and `menu`. Deployment target metadata is old (`macosx 10.4`) with autolayout enabled.
- **Dependencies:** Cocoa/AppKit (`NSApplication`, `NSMenu`, `NSPanel`, `NSTableView`, `NSButton`, etc.) plus project-local ObjC class `X11Controller` implementing all referenced selectors/outlets.
- **Integration role:** Source-of-truth UI definition used to generate compiled nib payloads and to bind runtime menu actions/preferences state to XQuartz controller logic.
- **Risks:** Any selector/outlet drift in `X11Controller` causes runtime failures or dead UI controls. Mixed legacy fixed-frame layout (including negative Y positions in some explanatory labels) raises maintenance/visual regression risk. Security/network toggles can expose weak configs if controller-side validation is incomplete.
- **Study notes:** Trace every selector in this file into `X11Controller` implementation and map each control to persisted preference keys/defaults; verify full-screen, clipboard sync, and auth/network option coupling logic.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/English.lproj/main.nib/keyedobjects-110000.nib`
- **Purpose:** Binary keyed-archive nib object graph (compiled form) corresponding to the same UI/resources.
- **Important symbols/configuration:** Contains serialized `NSIBObjectData`, `NSNibOutletConnector`/`NSNibControlConnector`, class names (`X11Controller`, `NSApplication`, `NSMenuItem`, etc.), selectors (`prefs_changed:`, `apps_table_*`, `toggle_fullscreen:`), and concrete geometry/font/color payloads.
- **Dependencies:** Loaded by Cocoa nib unarchiving at runtime; tightly coupled to AppKit class schema and the `X11Controller` API surface.
- **Integration role:** Runtime-consumable compiled artifact for fast nib loading without XML parsing; likely version-specific companion given the `-110000` suffix.
- **Risks:** Binary, non-reviewable diffs; easy to become stale against `designable.nib`; corruption or mismatched serialization schema can break app startup/UI loading.
- **Study notes:** Treat as generated artifact; use `ibtool --objects/--connections` (or conversion to XML) for meaningful diffs and compare against `designable.nib` when debugging UI wiring issues.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/English.lproj/main.nib/keyedobjects.nib`
- **Purpose:** Primary compiled keyed-archive nib for the same Main nib UI.
- **Important symbols/configuration:** Mirrors the same controller outlets/actions and menu/window structures seen in `designable.nib`; includes serialized AppKit object graph, frames, system font descriptors, and resource/color metadata.
- **Dependencies:** Same as other compiled nibs: AppKit unarchiver compatibility + `X11Controller` symbol stability.
- **Integration role:** Core runtime nib payload in the bundle; appears to coexist with `keyedobjects-110000.nib`, implying parallel compiled variants for compatibility/toolchain/runtime differences.
- **Risks:** Maintaining multiple compiled nib variants can hide divergence; if one variant is updated without the other, behavior may differ by load path/runtime.
- **Study notes:** Confirm build/release process that regenerates both compiled nib files from `designable.nib`; add consistency checks in CI or packaging to detect accidental drift between compiled variants.

