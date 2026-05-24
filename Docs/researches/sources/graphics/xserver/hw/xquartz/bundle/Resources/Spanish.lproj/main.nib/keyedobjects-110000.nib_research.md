# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/Spanish.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022437-7b9282a0f772`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/Spanish.lproj/main.nib/designable.nib`
- **Purpose**: Human-editable Interface Builder XML for XQuartz’s Spanish UI (`MainMenu`, Preferences panel, Apps editor panel, Dock menu).
- **Important symbols/config**:
  - `customClass="X11Controller"` object (`id="196"`) is the central controller.
  - App-level outlets from `NSApplication`: `delegate`, `dockMenu`, `menu`.
  - Many UI-to-controller actions: `prefs_changed:`, `prefs_show:`, `apps_table_*`, `toggle_fullscreen:`, `enable_fullscreen_changed:`, window actions (`close_window:`, `next_window:`), help/about.
  - Preference outlet names map directly to runtime settings (`enable_auth`, `enable_tcp`, `sync_*`, `focus_*`, `option_sends_alt`, `scroll_in_device_direction`, `fake_buttons`, etc.).
  - Menu/panel strings are fully localized in Spanish (X11, Aplicaciones, Edición, Ventana, Ayuda, and all prefs tab text).
- **Dependencies**: AppKit/Cocoa nib runtime (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`) plus project class `X11Controller` implementing the selectors/outlets.
- **Integration role**: Source-of-truth localized UI definition loaded at runtime (or during nib compilation) for Spanish locale.
- **Risks**:
  - Outlet/action drift if `X11Controller` API changes.
  - Localized text can become inconsistent with other locales/base nib.
  - XML nibs are large and easy to break with manual edits.
- **Study notes**:
  - Cross-check against base/English nib for missing or stale strings.
  - Validate every selector exists in `X11Controller`.
  - Treat IDs as unstable implementation detail; focus on outlet/action names.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/Spanish.lproj/main.nib/keyedobjects-110000.nib`
- **Purpose**: Binary `bplist`/`NSKeyedArchiver` representation of the same Spanish nib object graph.
- **Important symbols/config**:
  - Contains serialized AppKit objects (`NSMenu`, `NSWindowTemplate`, `NSTabView`, `NSTableView`, controls/cells/colors/fonts).
  - Preserves localized labels and all controller wiring (`X11Controller`, outlet names, selectors like `prefs_changed:`, `apps_table_show:`, `toggle_fullscreen:`).
  - Includes archived Interface Builder metadata (`IB.objectdata`, class names, object IDs, connector records).
- **Dependencies**: Cocoa unarchiving at load/build time; tightly coupled to nib/object schema expected by Apple tooling.
- **Integration role**: Build/runtime artifact for nib loading compatibility (likely version-targeted by filename suffix `-110000`).
- **Risks**:
  - Binary format is opaque and merge-hostile.
  - Easy to desync from `designable.nib` if regenerated inconsistently.
  - Corruption or partial edits are hard to detect in reviews.
- **Study notes**:
  - Prefer editing `designable.nib`; regenerate binary nib artifacts via toolchain.
  - Use `plutil -p`/`ibtool` for inspection instead of raw diffing.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/Spanish.lproj/main.nib/keyedobjects.nib`
- **Purpose**: Another compiled binary keyed-archive nib for the same Spanish UI.
- **Important symbols/config**:
  - Same core graph and wiring pattern as `keyedobjects-110000.nib` (menus, windows, Spanish strings, `X11Controller` outlets/actions).
  - Contains AppKit serialization details (cells, colors, fonts, connector maps, window templates).
  - Appears to include small schema/detail differences vs `keyedobjects-110000.nib` (consistent with tool/runtime variant outputs).
- **Dependencies**: Same Cocoa nib unarchiving stack and Interface Builder serialization format.
- **Integration role**: Alternate/default compiled nib payload in the locale bundle; likely consumed depending on platform/toolchain expectations.
- **Risks**:
  - Duplicate compiled nib files increase maintenance and drift risk.
  - Manual edits are unsafe; binary diffs are low-signal in code review.
- **Study notes**:
  - Treat both `keyedobjects*.nib` as generated artifacts.
  - If behavior/localization changes, verify both binaries are regenerated from the same source nib to avoid locale/runtime mismatch.

