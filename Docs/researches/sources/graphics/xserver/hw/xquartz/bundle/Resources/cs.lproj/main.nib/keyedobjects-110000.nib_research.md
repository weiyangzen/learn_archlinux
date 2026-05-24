# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/cs.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022443-79c378fd16b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/cs.lproj/main.nib/designable.nib`

- **Purpose:** Human-readable Interface Builder XIB for the Czech (`cs.lproj`) XQuartz app UI: main menu, Dock menu, Preferences panel, and “Applications menu” editor panel.
- **Important symbols/configuration:**
  - Root app wiring: `NSApplication` (`File's Owner`) connects `delegate`, `menu`, `dockMenu`.
  - Custom controller class: `X11Controller` (`id=196`) with many outlets for prefs controls and menu items.
  - Action selectors include `prefs_show:`, `prefs_changed:`, `toggle_fullscreen:`, `apps_table_*`, window actions (`close_window:`, `minimize_window:`), and help.
  - Preference tabs defined in Czech: Input, Output, Clipboard, Windows, Security.
  - XIB metadata: Cocoa runtime, `toolsVersion=17701`, deployment target metadata (`macosx 10.4`), Auto Layout enabled.
- **Dependencies:** AppKit/Cocoa classes (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, etc.) plus project-defined `X11Controller`.
- **Integration role:** Source-of-truth editable UI definition used to generate compiled nib assets for the Czech localization.
- **Risks:**
  - Outlet/action mismatches if `X11Controller` API changes.
  - Localization drift vs other locales (menu labels, warnings, shortcuts).
  - Manual edits to IDs/connections can silently break runtime behavior.
- **Study notes:** Cross-check with `X11Controller` implementation for selector coverage and defaults; verify localized accelerator semantics (`Cmd`, `Alt`, fullscreen toggle) still match current behavior.

---

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/cs.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose:** Compiled binary nib (`bplist`/`NSKeyedArchiver`) representation of the same Czech UI object graph, likely for a specific loader/runtime variant.
- **Important symbols/configuration observed in archive strings:**
  - `NSIBObjectData`, `NSNibConnector`, `NSNibOutletConnector`, `NSNibControlConnector`.
  - Same controller/menu/prefs symbols as XIB: `X11Controller`, `apps_table`, `enable_fullscreen`, `sync_*`, `focus_*`, and action selectors (`prefs_changed:`, `apps_table_new:`, etc.).
  - Contains Czech UI strings and AppKit class names, indicating serialized localization + wiring.
- **Dependencies:** NIB unarchiving via AppKit/Foundation keyed archiver; must stay in sync with Objective-C classes/selectors at runtime.
- **Integration role:** Runtime-loadable compiled artifact corresponding to the editable `designable.nib`.
- **Risks:**
  - Binary format is hard to review/merge; high conflict risk in VCS.
  - If regenerated with different toolchain, subtle archive diffs can appear without obvious semantic changes.
  - Stale compiled nib can diverge from edited XIB.
- **Study notes:** Treat as generated output; prefer reviewing/changing `designable.nib` and regenerating nibs deterministically.

---

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/cs.lproj/main.nib/keyedobjects.nib`

- **Purpose:** Another compiled binary nib archive of the same Czech `main.nib` UI graph (non-human-editable).
- **Important symbols/configuration observed:**
  - Same archived structures and symbols as `keyedobjects-110000.nib` (`NSIBObjectData`, connector classes, `X11Controller`, menu/actions/outlets).
  - Same localized text corpus (Czech menu/prefs labels and help/warning text).
  - AppKit serialization metadata and view/table/window state values are embedded.
- **Dependencies:** Same AppKit unarchiving/runtime selector resolution requirements as other compiled nib assets.
- **Integration role:** Packaged runtime UI resource; coexists with `keyedobjects-110000.nib` likely for compatibility/build target reasons.
- **Risks:**
  - Duplicate compiled assets can drift if only one is regenerated.
  - Binary diffs obscure intent and increase maintenance burden.
- **Study notes:** Verify build pipeline rules for when `keyedobjects.nib` vs `keyedobjects-110000.nib` is produced/used; enforce regeneration from one canonical XIB source.

