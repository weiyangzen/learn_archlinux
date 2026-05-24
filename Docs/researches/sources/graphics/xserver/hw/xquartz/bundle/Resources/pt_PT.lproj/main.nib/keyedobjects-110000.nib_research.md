# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/pt_PT.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022465-19f7f80dcfab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/pt_PT.lproj/main.nib/designable.nib`
- **Purpose:** Source Interface Builder XML for the Portuguese (`pt_PT`) XQuartz app UI: main menu, dock menu, Preferences panel, and “Application Menu” editor panel.
- **Important symbols/configuration:** `NSApplication` file owner wires `delegate`, `dockMenu`, and `menu`; central controller is `X11Controller` (id `196`) with many outlets (`enable_fullscreen`, `sync_pasteboard*`, `focus_*`, `apps_table`, etc.) and actions (`prefs_changed:`, `toggle_fullscreen:`, `apps_table_*`, window/navigation actions).
- **UI scope:** Localized menu items (`X11`, `Aplicações`, `Edição`, `Janela`, `Ajuda`) and preference tabs (`Entrada`, `Saída`, `Área de colagem`, `Janelas`, `Segurança`) define most user-facing behavior toggles for input, output/fullscreen, clipboard sync, focus/window behavior, and security/network auth.
- **Dependencies:** Cocoa/AppKit runtime (`targetRuntime="MacOSX.Cocoa"`), Interface Builder/Xcode metadata, and Objective‑C implementation of `X11Controller` selectors/outlets.
- **Integration role:** Canonical editable UI definition; expected source for generated compiled nib archives (`keyedobjects*.nib`) in the same folder.
- **Risks / study notes:** Runtime breakage if selector/outlet names drift from `X11Controller`; duplicate/legacy tab identifiers and old deployment metadata can be fragile; treat as source-of-truth and regenerate compiled nibs via tooling (`ibtool`/Xcode) instead of hand-editing binaries.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/pt_PT.lproj/main.nib/keyedobjects-110000.nib`
- **Purpose:** Compiled binary nib archive (`bplist` via `NSKeyedArchiver`) for the same localized UI, likely variant-targeted by platform/version naming (`-110000`).
- **Important symbols/configuration:** Embedded strings confirm same controller/action graph (`X11Controller`, `prefs_changed:`, `apps_table_*`, `toggle_fullscreen:`), same menu labels, window autosave names (`x11_prefs`, `x11_apps`), geometry, and control metadata.
- **Dependencies:** AppKit classes serialized in archive (`NSMenu`, `NSMenuItem`, `NSWindow`, `NSTabView`, `NSTableView`, `NSButton`, etc.) plus runtime class/method resolution in XQuartz.
- **Integration role:** Runtime-loadable compiled artifact corresponding to `designable.nib`; complements localized resources with faster/compatible loading path.
- **Risks:** Binary, non-reviewable diffs; high chance of silent desync if source nib changes without regeneration; platform-specific variant can diverge from default `keyedobjects.nib`.
- **Study notes:** Do not manually edit; inspect via conversion tools (`plutil`, `ibtool`) and compare against `designable.nib` + `keyedobjects.nib` during UI changes.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/pt_PT.lproj/main.nib/keyedobjects.nib`
- **Purpose:** Default compiled binary nib archive for the same Portuguese XQuartz UI resource set.
- **Important symbols/configuration:** Contains the same serialized object graph patterns as the source nib: `X11Controller` outlets/actions, localized menu/tab text, table columns (`Nome`, `Comando`, `Atalho`), and preferences/security/clipboard controls.
- **Dependencies:** Same Cocoa/AppKit keyed-archive dependency chain and runtime linkage to controller class/selector implementations.
- **Integration role:** Primary compiled nib consumed at runtime (with `keyedobjects-110000.nib` as a likely compatibility/version companion).
- **Risks:** Opaque binary diffs and merge conflicts; stale generated output can mask UI regressions; mismatch between this file and `keyedobjects-110000.nib` may create version-specific behavior differences.
- **Study notes:** Use `designable.nib` as editable source, regenerate both compiled files together, and validate selector/outlet integrity against `X11Controller` code paths.

