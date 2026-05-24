# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/sv.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022473-c413c02404e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/sv.lproj/main.nib/designable.nib`

- **Purpose:** Human-readable Interface Builder XIB for XQuartz’s Swedish (`sv.lproj`) app UI, including main menu, preferences panel, and program-menu editor panel.
- **Important symbols/configuration:**  
  - Root document config: Cocoa XIB (`toolsVersion=17701`), Auto Layout enabled, macOS deployment metadata.  
  - Controller wiring centers on custom class `X11Controller` (`id=196`) with many outlets (`enable_fullscreen`, `sync_pasteboard*`, `focus_*`, `apps_table`, etc.).  
  - Key action selectors include `prefs_changed:`, `enable_fullscreen_changed:`, `toggle_fullscreen:`, `apps_table_*`, `x11_help:`, window ops (`close_window:`, `minimize_window:`).  
  - Main menu entries are Swedish-localized (`Om X11`, `Inställningar...`, `Avsluta X11`, etc.).
- **Dependencies:** Cocoa/AppKit nib runtime (`NSApplication`, `NSMenu`, `NSPanel`, `NSTableView`, `NSButton`, etc.) plus runtime Objective-C classes/selectors implemented elsewhere (not in this file), especially `X11Controller`.
- **Integration role:** Locale-specific UI resource consumed by XQuartz bundle startup; connects UI controls to controller behavior for preferences/state toggles.
- **Risks:**  
  - Selector/outlet name drift can silently break runtime wiring.  
  - Localization edits here must stay synchronized with compiled nib artifacts.  
  - Manual XML edits are error-prone for IDs/connections.
- **Study notes:** Treat as the editable source of truth; verify with Interface Builder tooling and runtime smoke test of menu actions/prefs persistence.

---

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/sv.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose:** Binary keyed-archive nib object graph (compiled form) for the same Swedish UI content.
- **Important symbols/configuration:**  
  - Contains serialized AppKit object graph (`NSKeyedArchiver`, `NSIBObjectData`, `NSNibConnector`, menu/window/control classes).  
  - Readable strings/selectors mirror `designable.nib` content (`X11Controller`, `prefs_changed:`, `toggle_fullscreen:`, Swedish labels).
- **Dependencies:** macOS nib unarchiver/runtime; tightly coupled to matching class/selector names in code.
- **Integration role:** Load-time optimized/compiled nib payload used by runtime/build packaging.
- **Risks:**  
  - Binary format is not review-friendly; merge conflicts and accidental corruption are hard to resolve.  
  - Potential drift from `designable.nib` if regeneration flow is inconsistent.  
  - Filename suffix (`-110000`) suggests variant/versioned artifact; accidental deletion/overwrite could affect compatibility expectations.
- **Study notes:** Do not hand-edit; regenerate from source nib/XIB via build tooling. If investigating behavior, inspect `designable.nib` first, then diff compiled outputs as a validation step.

---

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/sv.lproj/main.nib/keyedobjects.nib`

- **Purpose:** Primary compiled binary nib archive for the same Swedish interface bundle.
- **Important symbols/configuration:**  
  - Same serialized structure family as `keyedobjects-110000.nib` (`NSKeyedArchiver`, connectors, AppKit object hierarchy).  
  - Includes matching localized menu text and selector wiring for `X11Controller`.
- **Dependencies:** AppKit nib loader and runtime Objective-C symbols referenced by serialized connectors.
- **Integration role:** Runtime-consumed nib artifact paired with `designable.nib` in localized resource bundle.
- **Risks:**  
  - Binary duplication (`keyedobjects.nib` + `keyedobjects-110000.nib`) increases chance of stale/unsynced artifacts.  
  - Hard to audit semantic changes in PRs without regeneration discipline.
- **Study notes:** Confirm which compiled nib is authoritative in build/install scripts; enforce deterministic nib compilation to reduce noisy diffs and localization drift.

