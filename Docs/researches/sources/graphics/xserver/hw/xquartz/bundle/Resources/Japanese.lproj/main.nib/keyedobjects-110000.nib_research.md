# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/Japanese.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022435-23a51777bd84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/Japanese.lproj/main.nib/designable.nib`

- **Purpose**: Human-readable Interface Builder XIB for the Japanese-localized XQuartz app UI (`MainMenu`, preferences panel, app-menu editor panel, dock menu).
- **Important symbols/configuration**:
  - Root app wiring: `NSApplication` (`File's Owner`) sets `delegate`, `dockMenu`, and `menu`.
  - Primary controller: `customClass="X11Controller"` (`id=196`) with many outlets and action targets.
  - Key actions/selectors: `prefs_changed:`, `prefs_show:`, `apps_table_show:`, `apps_table_new:`, `apps_table_delete:`, `apps_table_duplicate:`, `toggle_fullscreen:`, `enable_fullscreen_changed:`, window actions (`close_window:`, `minimize_window:`, `zoom_window:`), help (`x11_help:`).
  - Preference tabs represented in UI: input, output, pasteboard sync, window behavior, security.
  - Build metadata: Cocoa XIB, `toolsVersion=17701`, deployment `macosx 10.4`, autolayout enabled but many controls are `fixedFrame="YES"`.
- **Dependencies**:
  - Cocoa runtime classes (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, etc.).
  - Project Objective-C class `X11Controller` and exact selector names expected at runtime.
- **Integration role**:
  - Defines localized UI text and the outlet/action contract used by XQuartz controller logic.
  - Drives menu behavior and preferences dialog wiring for Japanese locale.
- **Risks**:
  - Selector/outlet drift breaks runtime hookups silently.
  - Fixed-frame localized text may clip/truncate with font/OS differences.
  - Localization may become behaviorally stale if new prefs/actions are added in code but not here.
- **Study notes**:
  - Treat `X11Controller` outlet/action names here as the canonical UI-code contract.
  - Cross-check this file against source controller methods when auditing feature toggles.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/Japanese.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose**: Binary `bplist` compiled nib archive for the same Japanese UI object graph (machine-generated, not hand-authored).
- **Important symbols/configuration observed in archive strings**:
  - Contains `NSIBObjectData`, `NSNibConnector`, `NSNibOutletConnector`, Cocoa class/object records.
  - Preserves the same key outlet/action names seen in `designable.nib` (e.g., `prefs_changed:`, `enable_fullscreen_changed:`, `apps_table_*`, `toggle_fullscreen:`).
  - Includes serialized UI properties (frames, colors, fonts, menu/tabs/table structure).
- **Dependencies**:
  - Apple keyed archiving format and Cocoa nib loader.
  - Toolchain/Interface Builder serialization compatibility.
- **Integration role**:
  - Runtime-loadable compiled representation likely used for compatibility/performance in bundle resources.
- **Risks**:
  - Binary format is hard to review/diff; merge conflicts are opaque.
  - Can drift from `designable.nib` if regeneration is missed or done with different tool versions.
- **Study notes**:
  - Prefer editing XML `designable.nib`, then regenerate binary artifacts with consistent tooling.
  - Use `plutil`/`ibtool` for inspection rather than manual editing.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/Japanese.lproj/main.nib/keyedobjects.nib`

- **Purpose**: Another binary compiled nib archive for the same Japanese main nib content.
- **Important symbols/configuration observed**:
  - Same keyed-archive structure and same functional symbol set as `keyedobjects-110000.nib` (controller outlets, selectors, menu/panel/table objects).
  - Serialized UI state includes Japanese strings, menu hierarchy, prefs tabs, and app-table editor panel.
- **Dependencies**:
  - Cocoa nib unarchiving plus exact selector/class availability in XQuartz runtime.
- **Integration role**:
  - Alternate/primary compiled nib payload shipped in the locale bundle; functionally tied to the same `X11Controller` contract.
- **Risks**:
  - Duplicate binary artifacts increase maintenance overhead and confusion about source-of-truth.
  - Tool-version serialization differences can create noisy, non-semantic diffs.
- **Study notes**:
  - Determine project policy for authoritative nib source (`designable.nib` vs compiled files) and regeneration path.
  - When auditing behavior, rely on selector/outlet names and compare all three files for consistency.

