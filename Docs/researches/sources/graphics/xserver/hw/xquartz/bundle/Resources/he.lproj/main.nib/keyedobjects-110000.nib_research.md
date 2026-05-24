# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/he.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022451-df12bc18bc9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/he.lproj/main.nib/designable.nib`
- **Purpose:** Human-readable Interface Builder (`.xib`) source for XQuartz Hebrew (`he.lproj`) UI: main menu, Preferences panel, and Applications editor panel.
- **Important symbols/config:**
  - `customClass="X11Controller"` object (`id="196"`) is the central controller target for most actions/outlets.
  - App wiring: `NSApplication` owner connects `delegate`, `dockMenu`, and main `menu`.
  - Key selectors include `prefs_show:`, `prefs_changed:`, `toggle_fullscreen:`, `enable_fullscreen_changed:`, `apps_table_*`, `next_window:`, `previous_window:`, `bring_to_front:`, `x11_help:`.
  - Preference tabs represented in UI: Security, Windows, Clipboard, Output, Input (all Hebrew labels/RTL alignment).
  - Persisted window identifiers: `frameAutosaveName="x11_prefs"` and `frameAutosaveName="x11_apps"`.
  - IB/runtime metadata: `targetRuntime="MacOSX.Cocoa"`, `deployment 10.4`, Cocoa plugin `17701`, Auto Layout enabled.
- **Dependencies:** Cocoa/AppKit nib loading, Objective-C runtime selectors implemented by `X11Controller`, and localized resources in `he.lproj`.
- **Integration role:** Source-of-truth editable UI definition that is compiled into keyed nib artifacts used at runtime/package time.
- **Risks:**
  - Selector/outlet drift if `X11Controller` code changes without nib updates (runtime unrecognized selector or nil outlets).
  - Localization-only edits can accidentally alter behavior wiring.
  - Mixed fixed-frame + Auto Layout settings can produce layout regressions across macOS versions.
- **Study notes:** Best file for auditing functional UI wiring and Hebrew localization intent; validate action names against controller implementation.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/he.lproj/main.nib/keyedobjects-110000.nib`
- **Purpose:** Compiled binary keyed-nib payload corresponding to the same localized UI, intended for nib loader/runtime consumption.
- **Important symbols/config:**
  - Contains serialized classes/objects (`NSApplication`, `X11Controller`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, connectors).
  - Serialized outlet/action strings are visible (same functional surface as designable nib).
  - Includes lower-level archived UI state (fonts, colors, geometry, view flags, connector tables).
- **Dependencies:** macOS `NSKeyedArchiver`/nib unarchiver compatibility; exact object graph expected by AppKit.
- **Integration role:** Binary artifact consumed during app launch; not practical for manual editing.
- **Risks:**
  - Binary, non-reviewable diffs; hard to code-review intent.
  - Can become stale if regenerated artifact is out of sync with `designable.nib`.
  - Potential compatibility sensitivity to archived IB/toolchain versions.
- **Study notes:** Treat as build/output artifact; use only to confirm compiled presence, not as primary source for behavior review.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/he.lproj/main.nib/keyedobjects.nib`
- **Purpose:** Primary compiled keyed-nib artifact for the same Hebrew main nib, very similar in structure/content to `keyedobjects-110000.nib`.
- **Important symbols/config:**
  - Same core archived graph and connector/action strings as the designable source.
  - Small serialized-key differences vs `keyedobjects-110000.nib` are visible (tool/runtime archiving details), but functional intent appears equivalent from available text.
- **Dependencies:** Same AppKit keyed nib unarchiving path and runtime selector resolution.
- **Integration role:** Runtime-facing compiled nib likely used by packaging/loading flow; paired with localized nib directory.
- **Risks:**
  - Duplicate compiled nib variants increase ambiguity about which artifact is authoritative.
  - Merge/conflict handling is difficult due to binary format.
- **Study notes:** For source research, prioritize `designable.nib` for semantics, then verify compiled nib regeneration policy to avoid artifact drift across the two keyed files.

