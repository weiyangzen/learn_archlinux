# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/Italian.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022433-ca3dacb95a4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/Italian.lproj/main.nib/designable.nib`

- **Purpose:** Human-readable Interface Builder XIB for XQuartz’s Italian-localized main app UI (`MainMenu`, dock menu, preferences panel, app-menu editor panel).
- **Important symbols/configuration:**  
  - `customClass="X11Controller"` (id `196`) is the central controller object.  
  - App-level outlets: `delegate`, `dockMenu`, `menu` wired from `NSApplication` to `X11Controller`/menus.  
  - Menu actions map to selectors like `prefs_show:`, `toggle_fullscreen:`, `apps_table_show:`, `close_window:`, `next_window:`, `x11_help:`.  
  - Preference tabs expose many toggles via outlets: `enable_fullscreen`, `enable_keyequivs`, `sync_pasteboard*`, `focus_follows_mouse`, `enable_auth`, `enable_tcp`, etc.  
  - Most controls send `prefs_changed:`; fullscreen has dedicated `enable_fullscreen_changed:`.
- **Dependencies:** Cocoa/AppKit nib runtime (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`) plus Objective-C implementation of `X11Controller` and all referenced selectors/outlets.
- **Integration role:** Defines the runtime UI wiring for localized Italian resources under XQuartz bundle; startup and preferences behavior depend on these connections.
- **Risks:**  
  - Broken selector/outlet names will fail at runtime (`unrecognized selector` / nil wiring).  
  - Localized copy may drift from behavior if code semantics change.  
  - XIB XML is large and fragile for manual edits; accidental ID/connection changes are easy.
- **Study notes:** This file is the authoritative readable source for UI intent; use it to trace menu/setting-to-selector mapping before debugging controller logic.

---

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/Italian.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose:** Compiled binary nib object archive (`bplist`/`NSKeyedArchiver`) corresponding to the same Italian UI graph.
- **Important symbols/configuration visible in binary strings:** `NSKeyedArchiver`, `IB.objectdata`, `NSNibConnector`, `NSNibOutletConnector`, `X11Controller`, menu titles/actions, outlets like `enable_fullscreen_menu_text`, `sync_pasteboard_to_clipboard`, etc.
- **Dependencies:** Loaded by macOS nib unarchiver; depends on matching Objective-C classes/selectors at runtime exactly like `designable.nib`.
- **Integration role:** Build/runtime artifact consumed directly by nib loader; effectively the serialized form of the designable interface for this locale.
- **Risks:**  
  - Binary format is not review-friendly; diffs are noisy and hard to validate.  
  - If out of sync with `designable.nib`, runtime may not reflect intended source edits.  
  - Merge conflicts/regeneration inconsistencies are common in compiled nib blobs.
- **Study notes:** Use only for confirmation of shipped/serialized wiring; do primary analysis/editing in `designable.nib`.

---

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/Italian.lproj/main.nib/keyedobjects.nib`

- **Purpose:** Another compiled binary nib archive for the same Italian `main.nib` content (likely alternate/generated variant in the nib bundle layout).
- **Important symbols/configuration visible in binary strings:** Same core graph markers (`X11Controller`, `NSNibConnector`, menu/action labels, preference outlets/selectors). Contains serialized UI metadata (frames, styles, control flags, text).
- **Dependencies:** Same AppKit nib-loading pipeline and same controller/selector contracts as above.
- **Integration role:** Runtime-consumable serialized nib peer artifact; together with `keyedobjects-110000.nib` it supports nib compatibility/versioned packaging.
- **Risks:**  
  - Dual compiled artifacts increase drift risk between compiled files and `designable.nib`.  
  - Manual edits are impractical; regeneration tooling/version mismatches can produce subtle runtime differences.
- **Study notes:** Treat as generated data. For source research, compare high-level tokens only; avoid inferring behavior beyond what is also present in `designable.nib`.

