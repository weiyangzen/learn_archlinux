# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/fi.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022449-d265decbe8a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/fi.lproj/main.nib/designable.nib`
- **Purpose**: Human-readable Interface Builder XIB for the Finnish (`fi.lproj`) XQuartz main UI: app menu bar, dock menu, preferences panel, and “Edit Programs” panel.
- **Important symbols/configuration**:
  - File owner is `NSApplication`; delegate is wired to custom `X11Controller` object (`id=196`).
  - Core outlets on `X11Controller` include prefs controls such as `enable_fullscreen`, `enable_tcp`, `enable_auth`, clipboard sync toggles, focus/click behavior, apps table refs, and dock/menu items.
  - Core actions wired to `X11Controller`: `prefs_changed:`, `enable_fullscreen_changed:`, `toggle_fullscreen:`, window ops (`close_window:`, `minimize_window:`, `zoom_window:`), app table ops (`apps_table_new:`, `apps_table_delete:`, `apps_table_duplicate:`, `apps_table_show:`), and help (`x11_help:`).
  - UI strings are Finnish-localized menu/prefs text (e.g., X11 menu, input/output/clipboard/windows/security tabs).
- **Dependencies**:
  - AppKit/Cocoa nib runtime (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, etc.).
  - XQuartz app-side Objective-C controller class `X11Controller` implementing all selectors/outlets above.
- **Integration role**: Locale-specific source-of-truth UI definition that IB tools compile into keyed nib objects consumed at runtime.
- **Risks**:
  - Outlet/action drift versus `X11Controller` implementation can cause nib load failures or unrecognized selector crashes.
  - Localization-only edits can accidentally alter behavior wiring (not just text).
  - Manual XML edits are fragile for large nibs.
- **Study notes**:
  - Verify selector/outlet parity against `X11Controller` headers/impl.
  - Compare against base/English nib to detect localization divergence beyond strings.
  - Treat as generated UI artifact; prefer editing in Interface Builder then regenerating compiled nibs.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/fi.lproj/main.nib/keyedobjects-110000.nib`
- **Purpose**: Binary `NSKeyedArchiver` nib payload corresponding to the same Finnish UI, likely an IB-compiled/runtime-specific variant.
- **Important symbols/configuration**:
  - Contains serialized classes/objects (`NSApplication`, `NSMenu`, `NSWindowTemplate`, `NSTabView`, `NSTableView`, etc.) and many Finnish strings.
  - Preserves wiring names visible in plaintext segments: `X11Controller`, outlets (`enable_tcp`, `sync_pasteboard`, `option_sends_alt`, etc.), and selectors (`prefs_changed:`, `toggle_fullscreen:`, `apps_table_*`, window actions).
- **Dependencies**:
  - macOS nib unarchiving (`NSKeyedArchiver`) and AppKit runtime.
  - Same controller/action contracts as the designable source nib.
- **Integration role**: Runtime-consumable compiled representation of the localized nib; not intended for hand editing.
- **Risks**:
  - Binary format is opaque and hard to review/merge.
  - If regenerated with different Xcode/IB versions, diffs become noisy and can mask real wiring changes.
  - Potential drift if this file and `designable.nib` are not regenerated together.
- **Study notes**:
  - Use `ibtool`/Xcode to inspect or regenerate rather than manual edits.
  - Validate by launching XQuartz under `fi` locale and exercising prefs/menu actions.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/fi.lproj/main.nib/keyedobjects.nib`
- **Purpose**: Primary compiled binary nib archive for the Finnish main nib (same UI domain as above).
- **Important symbols/configuration**:
  - Serialized object graph again includes `X11Controller` hooks, menu hierarchy, prefs tabs, app-table panel, dock menu, and Finnish localized labels.
  - Plaintext fragments show same action/outlet vocabulary as `designable.nib` and `keyedobjects-110000.nib`.
- **Dependencies**:
  - Same AppKit nib loading/unarchiving path.
  - Same controller contract (`X11Controller` selectors/outlets must match).
- **Integration role**: Deployed nib artifact for localized runtime UI; coexists with `keyedobjects-110000.nib` as a compatibility/build-output variant.
- **Risks**:
  - Two compiled keyedobject files increase chance of version skew.
  - Binary artifacts can carry incidental metadata/style differences (tooling/version-dependent) that are difficult to audit.
- **Study notes**:
  - Confirm build pipeline expectation for why both keyedobjects files are kept.
  - If touching UI/localization, regenerate both artifacts in one controlled toolchain and review selector/outlet deltas only.

