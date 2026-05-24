# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/ru.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022469-d80663bd5393`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/ru.lproj/main.nib/designable.nib`

- **Purpose**
  - Human-readable Interface Builder XIB/NIB source for XQuartz Russian (`ru`) UI: main menu, dock menu, preferences panel, and app-menu editor panel.
- **Important symbols/configuration**
  - Root `NSApplication` (`File's Owner`) wires:
    - `delegate -> X11Controller` (`id=196`)
    - `dockMenu -> id=423`
    - `menu -> MainMenu id=29`
  - `X11Controller` outlets map to almost all preference controls and menu items (e.g. `enable_fullscreen`, `sync_pasteboard`, `apps_table`, `toggle_fullscreen_item`).
  - Actions/selectors wired to controller/app include:
    - prefs/apps: `prefs_show:`, `prefs_changed:`, `apps_table_show:`, `apps_table_new:`, `apps_table_delete:`, `apps_table_duplicate:`
    - window/fullscreen/help: `close_window:`, `minimize_window:`, `zoom_window:`, `next_window:`, `previous_window:`, `bring_to_front:`, `toggle_fullscreen:`, `x11_help:`
  - Declared IB/runtime metadata:
    - `targetRuntime="MacOSX.Cocoa"`, `useAutolayout="YES"`
    - deployment dependency `macosx` version `1040`
    - Cocoa plugin/tools version `17701` (Xcode-era metadata)
- **Dependencies**
  - AppKit/Cocoa classes (`NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, `NSButton`, etc.).
  - Runtime Objective-C selectors and `X11Controller` implementation must match connection names.
- **Integration role**
  - Canonical localized UI definition for XQuartz app bundle under `ru.lproj`; drives menu text and preference UX for Russian locale.
- **Risks**
  - Selector/outlet drift can cause missing actions at runtime.
  - Many `fixedFrame="YES"` controls + mixed autolayout can cause layout fragility across macOS versions/scales.
  - Translation-specific text length may overflow/clamp in fixed layouts.
- **Study notes**
  - Treat as source-of-truth for UI wiring; compare against controller implementation when debugging preferences/menu behavior.
  - Check parity with other locale nibs to avoid localization-only behavior drift.

---

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/ru.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose**
  - Binary `bplist` serialized nib object graph (`NSKeyedArchiver`) for the same Russian UI; likely a compiled/compatibility artifact variant.
- **Important symbols/configuration (observable from dump)**
  - Contains `NSIBObjectData`, `NSNibConnector`/`NSNibOutletConnector`, `NSMenu`, `NSWindowTemplate`, `NSTableView`, and many Russian strings/selectors matching `designable.nib`.
  - Includes object names/outlets like `X11Controller`, `apps_table`, `prefs_panel`, `toggle_fullscreen_item`.
- **Dependencies**
  - AppKit nib unarchiving path, `NSKeyedArchiver` schema, and runtime class/selector resolution.
- **Integration role**
  - Runtime-loadable compiled nib payload in `ru.lproj`; used by nib loader instead of parsing XML source in normal app execution.
- **Risks**
  - Not human-maintainable; easy to get out of sync with `designable.nib` if regeneration step is missed.
  - Binary churn makes code review/diff auditing difficult.
  - Versioned variant naming (`-110000`) may cause ambiguity if multiple compiled artifacts coexist.
- **Study notes**
  - Use `ibtool`/`plutil` for structured inspection rather than raw binary dumps.
  - Verify build pipeline rule that regenerates this file from editable nib source.

---

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/ru.lproj/main.nib/keyedobjects.nib`

- **Purpose**
  - Main compiled binary nib archive (`bplist`) for Russian XQuartz UI, parallel to `keyedobjects-110000.nib`.
- **Important symbols/configuration (observable from dump)**
  - Same high-level object graph and selectors as `designable.nib` (menus, prefs panel, apps table editor, X11Controller connections).
  - Carries archived UI attributes and AppKit class metadata used by nib loader.
- **Dependencies**
  - Same as above: AppKit nib unarchiver + matching runtime classes/selectors/outlets.
- **Integration role**
  - Primary precompiled nib resource likely consumed at runtime for `ru.lproj` interface loading.
- **Risks**
  - Duplicate compiled nib artifacts (`keyedobjects.nib` and `keyedobjects-110000.nib`) can drift or create uncertain load precedence.
  - Binary format is opaque for manual review; regressions can hide inside generated output.
- **Study notes**
  - Confirm which artifact is actually loaded by target build/runtime path.
  - If modifying UI, regenerate both compiled files consistently (or prune obsolete variant if safe).

