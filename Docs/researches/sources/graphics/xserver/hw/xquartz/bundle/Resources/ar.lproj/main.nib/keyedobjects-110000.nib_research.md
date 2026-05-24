# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/ar.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022439-4f59f05aea0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/ar.lproj/main.nib/designable.nib`

- **Purpose**
  - Human-editable Interface Builder XML for the Arabic (`ar.lproj`) XQuartz main UI: app menus, Preferences panel, and Applications editor panel.
- **Important symbols/configuration**
  - `File's Owner` is `NSApplication`; wired to:
    - `delegate` -> object `196` (`X11Controller`)
    - `dockMenu` -> menu `423`
    - `menu` -> main menu `29`
  - Central controller: `X11Controller` with many outlets (`enable_tcp`, `enable_auth`, `enable_fullscreen`, `sync_pasteboard*`, `focus_follows_mouse`, `option_sends_alt`, etc.).
  - Actions/selectors wired to controller include:
    - `prefs_show:`, `prefs_changed:`, `enable_fullscreen_changed:`
    - window/menu actions (`close_window:`, `minimize_window:`, `next_window:`, `previous_window:`, `bring_to_front:`)
    - apps table actions (`apps_table_new:`, `apps_table_delete:`, `apps_table_duplicate:`, `apps_table_show:`)
    - help/fullscreen (`x11_help:`, `toggle_fullscreen:`)
  - UI structure:
    - Main menu (`X11`, `Applications`, `Edit`, `Window`, `Help`) localized in Arabic.
    - Preferences `NSPanel` with tabbed sections: Security, Windows, Pasteboard, Output, Input.
    - Separate `NSPanel` for custom app-launch entries (name/command/shortcut table).
- **Dependencies**
  - AppKit/Cocoa nib runtime (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, `NSButton`, etc.).
  - Objective-C runtime selectors implemented by `X11Controller`.
- **Integration role**
  - Primary source-of-truth UI definition for Arabic localization; compiled into keyed nib object archives used at runtime.
- **Risks**
  - Selector/outlet drift if `X11Controller` signatures or ivars change.
  - Many controls use fixed frames; Arabic RTL text expansion can cause clipping/overlap.
  - Duplicate behavior switches (clipboard sync options) are easy to miswire.
- **Study notes**
  - Cross-check with `X11Controller` implementation for each selector/outlet.
  - Treat this file as editable canonical UI; compiled nibs should be regenerated, not hand-edited.

---

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/ar.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose**
  - Binary `NSKeyedArchiver` serialization of the same nib graph for runtime loading.
- **Important symbols/configuration (observable in payload text)**
  - Contains serialized classes/connectors: `NSNibOutletConnector`, `NSNibControlConnector`, `NSMenu`, `NSMenuItem`, `NSPanel`, `NSTableView`, etc.
  - Contains same controller-facing symbol names visible in cleartext:
    - Outlets like `enable_tcp`, `enable_auth`, `sync_pasteboard`, `toggle_fullscreen_item`, `apps_table`, etc.
    - Actions like `prefs_changed:`, `prefs_show:`, `apps_table_*:`, `toggle_fullscreen:`, `x11_help:`.
  - Includes Arabic UI strings and menu labels, confirming localized payload embedding.
- **Dependencies**
  - AppKit nib loader and Objective-C selector dispatch.
- **Integration role**
  - Runtime-optimized compiled nib artifact likely generated from the editable nib for a specific keyedobjects format/version variant.
- **Risks**
  - Binary, non-reviewable in normal diffs; easy to carry stale UI wiring if not regenerated.
  - Merge conflict handling is poor; accidental corruption risk is high.
- **Study notes**
  - Validate via nib loading/UI smoke tests rather than textual diff.
  - If behavior differs from `designable.nib`, regenerate compiled nibs from source XIB.

---

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/ar.lproj/main.nib/keyedobjects.nib`

- **Purpose**
  - Main compiled keyed-object nib archive for Arabic main nib resources.
- **Important symbols/configuration (observable)**
  - Same core serialized object graph as above: `NSApplication` owner, `X11Controller` connectors, menu/panel/table structures.
  - Cleartext confirms identical functional surface: fullscreen toggles, clipboard sync, input/window/security prefs, apps-table actions/selectors.
  - Contains additional serialized view/control metadata (e.g., table/view style and layout keys) expected in compiled AppKit archives.
- **Dependencies**
  - Same runtime dependencies as `keyedobjects-110000.nib`: AppKit + `X11Controller` selectors/outlets.
- **Integration role**
  - Primary compiled nib consumed by app bundle at runtime; pairs with localization directory and controller implementation.
- **Risks**
  - Binary artifact drift from `designable.nib`.
  - Hard to audit semantic changes; requires regeneration discipline and runtime verification.
- **Study notes**
  - Compare behavior/functionality through UI-level regression tests, not blob inspection.
  - Keep `designable.nib` under primary review, and treat keyedobject files as generated outputs.

