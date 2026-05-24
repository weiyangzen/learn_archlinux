# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/Dutch.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022425-01e4f45e8051`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/Dutch.lproj/main.nib/designable.nib`

- **Purpose:** Human-readable Interface Builder XIB for the Dutch (`Dutch.lproj`) XQuartz app UI: main menu, Dock menu, Preferences panel, and “Edit Programs” panel.
- **Important symbols/configuration:**  
  - `customClass="X11Controller"` object (`id="196"`) is the central controller.  
  - `NSApplication` outlets: `delegate -> X11Controller`, `dockMenu`, `menu`.  
  - Many `X11Controller` outlets map UI controls to runtime prefs (`enable_tcp`, `enable_auth`, `enable_fullscreen`, `sync_*`, `focus_*`, `option_sends_alt`, etc.).  
  - Actions wired to selectors like `prefs_changed:`, `enable_fullscreen_changed:`, `toggle_fullscreen:`, `apps_table_*`, window actions, and help action `x11_help:`.  
  - Dutch-localized menu titles and explanatory text for input/output/clipboard/windows/security tabs.
- **Dependencies:** AppKit/Cocoa nib classes (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, etc.) plus project-side Objective-C selectors and `X11Controller` implementation.
- **Integration role:** Source-of-truth editable UI definition for Dutch localization; runtime behavior depends on selector/outlet name stability with controller code.
- **Risks:**  
  - Renaming/removing selectors or outlets in code without nib updates breaks runtime wiring.  
  - Localization drift (text/shortcuts) can diverge from other locales.  
  - Manual XML edits are fragile; IB-generated IDs/connections are easy to corrupt.
- **Study notes:** Cross-check `X11Controller` implementation for every referenced selector/outlet and verify expected defaults/side effects for each preference control.

---

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/Dutch.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose:** Binary keyed-archived nib (`bplist00`, `NSKeyedArchiver`) representing compiled object graph for the same Dutch UI.
- **Important symbols/configuration:**  
  - Contains serialized classes/connectors (`NSNibOutletConnector`, `NSNibControlConnector`, `NSIBObjectData`).  
  - Readable payload includes same controller names/selectors/outlets and Dutch strings seen in `designable.nib`.
- **Dependencies:** Apple nib unarchiving/runtime machinery (`AppKit`/`Foundation`) and matching controller symbols in XQuartz code.
- **Integration role:** Runtime/packaged artifact consumed by Cocoa nib loader; not intended for hand editing.
- **Risks:**  
  - Binary format is hard to diff/review and prone to opaque merge conflicts.  
  - Any mismatch with controller symbols fails at load/use time and is harder to diagnose than XIB diffs.
- **Study notes:** Treat as generated output; inspect via `ibtool`/nib-unarchive tooling when debugging connector mismatches.

---

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/Dutch.lproj/main.nib/keyedobjects.nib`

- **Purpose:** Another binary keyed-archived nib for the same localized UI (also `bplist00` + `NSKeyedArchiver` object graph).
- **Important symbols/configuration:**  
  - Contains the same major runtime entities: `X11Controller`, menu/panel objects, connector mappings, and Dutch UI strings.  
  - Very close in content to `keyedobjects-110000.nib`, implying parallel generated nib variants.
- **Dependencies:** Same as above: Cocoa nib loader + controller symbol compatibility.
- **Integration role:** Packaged nib resource variant; likely selected/used by build/runtime conventions rather than edited directly.
- **Risks:**  
  - Dual binary nib files can drift if regeneration is inconsistent.  
  - Version-specific serialization differences can create noisy diffs and accidental partial updates.
- **Study notes:** Verify build pipeline rule that generates both keyedobjects files; ensure regeneration is deterministic and done from `designable.nib` to avoid divergence.

