# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/French.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022429-150094e74865`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/French.lproj/main.nib/designable.nib`
- **Purpose:** Human-readable Interface Builder XIB for French-localized XQuartz main UI: app menu bar, dock menu, Preferences panel, and “Applications” editor panel.
- **Important symbols/configuration:**  
  `NSApplication` File’s Owner connects `delegate`, `dockMenu`, `menu`.  
  Central controller object is `X11Controller` (`id=196`) with many outlets (`enable_auth`, `enable_tcp`, `enable_fullscreen`, `sync_*`, `apps_table`, etc.) and actions (`prefs_changed:`, `toggle_fullscreen:`, `apps_table_*`, window actions).  
  Preferences tabs cover input/output/clipboard/windows/security behavior.  
  Document metadata shows Cocoa XIB, Xcode 8+ format, Auto Layout enabled, but many controls still use `fixedFrame`.
- **Dependencies:** AppKit/Cocoa nib loader plus runtime Objective‑C class/method availability (`X11Controller`, selector names). Depends on matching localized resources and corresponding controller implementation.
- **Integration role:** Source-of-truth editable UI definition for French locale; compiled into keyed nib archives (`keyedobjects*.nib`) used at runtime.
- **Risks:** Selector/outlet drift causes runtime failures; fixed-frame layouts can clip translated text; localization quality/consistency issues; duplicated tab identifiers and legacy layout patterns may confuse maintenance.
- **Study notes:** Cross-check every outlet/action in `X11Controller` implementation and compare with English nib to detect translation or behavior drift before UI edits.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/French.lproj/main.nib/keyedobjects-110000.nib`
- **Purpose:** Binary compiled nib archive (NSKeyedArchiver format) for the same French UI graph; not intended for manual editing.
- **Important symbols/configuration:** Serialized object graph includes `X11Controller`, `NSNibOutletConnector`, `NSNibControlConnector`, menu items, selectors (`prefs_changed:`, `enable_fullscreen_changed:`, `apps_table_*`, etc.), and control metadata.
- **Dependencies:** Loaded by Cocoa nib runtime; requires exact class/selector compatibility with app binary.
- **Integration role:** Precompiled runtime resource variant alongside `keyedobjects.nib`; filename suggests compatibility/version-specific archive handling.
- **Risks:** Binary, large, and diff-hostile; easy to become stale versus `designable.nib`; merge conflicts and review blind spots; accidental text or geometry divergence from other nib artifacts.
- **Study notes:** Treat as generated artifact; verify reproducibility from `designable.nib` and track whether build tooling still consumes this `-110000` variant.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/French.lproj/main.nib/keyedobjects.nib`
- **Purpose:** Main binary compiled nib archive for French `main.nib`, containing serialized menus, windows, controls, connections, and localized strings.
- **Important symbols/configuration:** Same core runtime symbols as above: `X11Controller`, outlet/control connector objects, menu/action selectors, preference-control serialization, geometry/state values.
- **Dependencies:** Cocoa/AppKit nib unarchiving plus matching Objective‑C runtime symbols.
- **Integration role:** Primary runtime nib payload paired with `designable.nib`; likely the default compiled archive used when the French locale is loaded.
- **Risks:** Non-readable binary format obscures semantic diffs; potential mismatch with `designable.nib` or `keyedobjects-110000.nib`; localization regressions can slip in without text-based review.
- **Study notes:** For meaningful audits, decode/decompile nib objects (or regenerate from XIB) and compare against `designable.nib`; keep compiled nibs synchronized in build/release workflows.

