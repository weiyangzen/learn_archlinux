# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/ko.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022457-3475bcd49004`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/xserver/hw/xquartz/bundle/Resources/ko.lproj/main.nib/designable.nib](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/hw/xquartz/bundle/Resources/ko.lproj/main.nib/designable.nib)
- **Purpose:** Human-readable Interface Builder document (`com.apple.InterfaceBuilder3.Cocoa.XIB`) for the Korean (`ko.lproj`) XQuartz main UI: app menus, Preferences panel, app-menu editor panel, and dock menu.
- **Important symbols/configuration:** Central controller object is `X11Controller` (`id="196"`), wired as `NSApplication.delegate`; many outlets map UI controls to prefs state (`enable_auth`, `enable_tcp`, `enable_fullscreen`, `sync_*`, `focus_*`, `option_sends_alt`, etc.); actions include `prefs_changed:`, `enable_fullscreen_changed:`, `toggle_fullscreen:`, window actions (`close_window:`, `minimize_window:`), app table actions, and help/about actions.
- **Dependencies:** AppKit/Cocoa runtime (`targetRuntime="MacOSX.Cocoa"`), Interface Builder plugin metadata, and a compiled implementation of `X11Controller` that must provide all referenced selectors/outlets.
- **Integration role:** Defines localized Korean UX text and command wiring for core XQuartz behavior (input/output, clipboard sync, window focus behavior, security/auth options, app launcher menu management).
- **Risks:** Selector/outlet drift can break runtime nib loading; Korean copy for security/network toggles must remain precise (misleading text could cause unsafe settings); mix of legacy fixed-frame layout with autolayout metadata can make UI maintenance brittle.
- **Study notes:** Treat as authoritative editable source among the three files; when auditing behavior, start from `X11Controller` selector names found here and map to implementation.

### [sources/graphics/xserver/hw/xquartz/bundle/Resources/ko.lproj/main.nib/keyedobjects-110000.nib](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/hw/xquartz/bundle/Resources/ko.lproj/main.nib/keyedobjects-110000.nib)
- **Purpose:** Binary keyed-archive nib payload (`bplist00`) for the same Korean UI object graph, likely a version-targeted compiled form (suffix `-110000`).
- **Important symbols/configuration:** Contains serialized AppKit object graph (`NSIBObjectData`) with same semantic objects seen in `designable.nib` (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, `NSButton`, `X11Controller`) and the same selector/outlet strings (`prefs_changed:`, `enable_fullscreen_changed:`, etc.).
- **Dependencies:** Consumed by macOS nib loader (`NSKeyedArchiver` format) and tied to AppKit class availability/serialization schema.
- **Integration role:** Runtime-consumable compiled resource for this locale; paired with `designable.nib` and likely chosen by loader/toolchain compatibility rules.
- **Risks:** Binary, non-reviewable diff surface; easy for generated artifacts to become stale or inconsistent with editable source; corruption or manual edits are hard to detect by inspection.
- **Study notes:** Verify only by decompilation/tooling (`ibtool`, `plutil`, nib loader tests), not manual text diff.

### [sources/graphics/xserver/hw/xquartz/bundle/Resources/ko.lproj/main.nib/keyedobjects.nib](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/hw/xquartz/bundle/Resources/ko.lproj/main.nib/keyedobjects.nib)
- **Purpose:** Default binary keyed-archive nib payload for the same Korean main nib bundle.
- **Important symbols/configuration:** Same serialized controller/menu/window graph and selector/outlet vocabulary as `designable.nib`; includes broad AppKit metadata fields (control flags, layout metrics, table/scroll view internals, window templates).
- **Dependencies:** Same macOS nib deserialization path and AppKit class model as `keyedobjects-110000.nib`.
- **Integration role:** Companion compiled nib artifact; together with `keyedobjects-110000.nib`, provides loader-ready forms of the same localized UI.
- **Risks:** Dual compiled artifacts increase mismatch risk (one regenerated, other stale); binary storage obscures meaningful code review; locale regressions may hide until runtime.
- **Study notes:** For source research, treat `designable.nib` as primary for intent and these keyedobjects files as generated runtime products to validate, not hand-edit.

