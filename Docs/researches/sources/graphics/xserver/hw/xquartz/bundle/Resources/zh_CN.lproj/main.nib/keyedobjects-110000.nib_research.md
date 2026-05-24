# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_CN.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022481-ebf2c3111dac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_CN.lproj/main.nib/designable.nib`
- **Purpose:** Human-readable Interface Builder XIB/NIB source for XQuartz Chinese (`zh_CN`) main UI: app menu bar, dock menu, preferences panel, and “Applications menu” editor panel.
- **Important symbols/configuration:**  
  - Top-level app wiring: `NSApplication` (`File's Owner`) connects `delegate`, `dockMenu`, `menu`.  
  - Controller object: `X11Controller` (`id=196`) with many outlets (e.g., `enable_fullscreen`, `sync_pasteboard*`, `focus_follows_mouse`, `apps_table`) and actions (`prefs_changed:`, `enable_fullscreen_changed:`, `apps_table_*`, window/menu actions).  
  - Menus include localized entries for `X11`, `应用程序`, `编辑`, `窗口`, `帮助`; key equivalents and selectors are explicitly bound.
  - Prefs UI is tabbed: `输入`, `输出`, `粘贴板`, `窗口`, `安全性`; plus separate editable app-command table window.
  - Declares `deployment version="1040"` and `toolsVersion="17701"` with autolayout enabled.
- **Dependencies:** AppKit/Cocoa classes (`NSApplication`, `NSMenu`, `NSPanel`, `NSTableView`, etc.) plus project-defined `X11Controller` implementation and its selectors/outlets.
- **Integration role:** Canonical editable localization-specific UI definition that is compiled into keyed/binary nib artifacts used at runtime.
- **Risks:**  
  - Outlet/action drift vs `X11Controller` code can cause runtime disconnects or unrecognized selector failures.  
  - Mixed fixed frames + autolayout may regress on newer macOS metrics.  
  - Duplicate/near-duplicate tab identifiers and many manually wired controls increase maintenance error risk.  
  - Security/clipboard option wording is nuanced; translation inaccuracies can mislead user behavior.
- **Study notes:** Best entry point for behavior tracing is mapping each bound selector/outlet to `X11Controller` source and preference persistence logic.

---

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_CN.lproj/main.nib/keyedobjects-110000.nib`
- **Purpose:** Compiled binary nib (`bplist`/`NSKeyedArchiver`) for the same zh_CN UI, intended for runtime loading (not manual editing).
- **Important symbols/configuration:**  
  - Contains serialized object graph (`NSIBObjectData`) with AppKit classes, menu titles, selectors, and outlet names visible in string table.  
  - Strings/selectors align with `designable.nib` concepts: `X11Controller`, `prefs_changed:`, `enable_fullscreen_changed:`, `apps_table_*`, `next_window:`, `toggle_fullscreen:` etc.
- **Dependencies:** Cocoa nib loader at runtime, AppKit classes, and matching `X11Controller` API surface.
- **Integration role:** Runtime-ready localization artifact paired with the editable `designable.nib`; loader can instantiate menus/windows/connections directly from this archive.
- **Risks:**  
  - Binary format is opaque and merge-unfriendly; manual edits are unsafe.  
  - If regenerated inconsistently with source XIB, runtime UI behavior/localization can silently drift.  
  - Multiple compiled variants (`keyedobjects*`) can fall out of sync.
- **Study notes:** Treat as generated output; inspect with plist/nib tooling for diffs, but make source edits in `designable.nib`.

---

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_CN.lproj/main.nib/keyedobjects.nib`
- **Purpose:** Primary compiled binary nib archive for the same zh_CN main interface (parallel role to `keyedobjects-110000.nib`).
- **Important symbols/configuration:**  
  - Also `NSKeyedArchiver`/`NSIBObjectData` with same core controller/menu/control symbol set.  
  - Includes serialized control/window metadata, table columns, menu wiring, and localized strings matching the designable source.
- **Dependencies:** Same as other nib artifact: AppKit nib unarchiving plus exact selector/outlet compatibility in `X11Controller`.
- **Integration role:** One of the shipped runtime nib payloads under localized bundle resources; selected/loaded by platform nib-loading behavior/build conventions.
- **Risks:**  
  - Same binary-maintenance hazards as `keyedobjects-110000.nib` (non-diffable, high accidental drift risk).  
  - Coexistence of two compiled nib files increases chance of stale artifact shipping if build/update pipeline is incomplete.
- **Study notes:** Validate consistency by diffing decoded object graphs across `designable.nib`, `keyedobjects.nib`, and `keyedobjects-110000.nib`; prioritize source-of-truth edits in `designable.nib`.

