# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/hr.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022453-df92e51bef48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/hr.lproj/main.nib/designable.nib`

- **Purpose:** Human-readable Interface Builder XIB for XQuartz’s Croatian (`hr`) UI, defining the app’s main menu, dock menu, preferences panel, and app-list editor panel.
- **Important symbols/configuration:**
  - `File's Owner` is `NSApplication`; delegate and menu outlets wired to `X11Controller` (`id=196`) and `MainMenu`.
  - Central controller class: `X11Controller`, with many outlets (`enable_fullscreen`, `sync_pasteboard`, `focus_follows_mouse`, `apps_table`, etc.) and actions (`prefs_changed:`, `toggle_fullscreen:`, `apps_table_*:`).
  - Menu/action wiring includes standard Cocoa actions (`hide:`, `terminate:`) plus XQuartz-specific selectors (`x11_help:`, `bring_to_front:`, `enable_fullscreen_changed:`).
  - Interface dependency metadata: macOS deployment `1040`, Cocoa plugin, Xcode-8-format compatibility flag.
- **Dependencies:** Cocoa/AppKit object graph (`NSMenu`, `NSWindow/NSPanel`, `NSTabView`, `NSTableView`, controls) plus runtime implementation of `X11Controller` methods/outlets.
- **Integration role:** Source-of-truth localized UI layout that is compiled into keyed nib objects used by XQuartz at runtime.
- **Risks:**
  - Outlet/action mismatch with `X11Controller` code causes runtime failures.
  - Manual XML edits can break object IDs/connections.
  - Localization text drift can misrepresent behavior/security options.
- **Study notes:** Best file for intent-level review; map every selector/outlet to `X11Controller` implementation and compare with base locale to catch missing or stale translations.

---

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/hr.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose:** Binary `NSKeyedArchiver`-serialized nib object graph for the same Croatian Main nib, likely a compatibility/runtime-optimized variant (inferred from suffix and content shape).
- **Important symbols/configuration (visible in dump):**
  - Contains serialized classes/keys for `NSApplication`, `NSMenu`, `NSWindow`, `NSTableView`, `NSTabView`, `NSButton`, `NSTextField`, and custom `X11Controller`.
  - Preserves selector wiring (`prefs_changed:`, `toggle_fullscreen:`, `apps_table_new:`, etc.) and outlet names (`enable_fullscreen_menu_text`, `sync_primary_immediately`, etc.).
  - Includes Croatian UI strings and control geometry values.
- **Dependencies:** AppKit nib loader, Objective-C runtime symbols (class/selector resolution), and matching `X11Controller` binary.
- **Integration role:** Runtime-consumed compiled nib payload; avoids parsing the XML design file directly in normal execution.
- **Risks:**
  - Binary format is opaque and hard to review/merge.
  - If regenerated with different tools, noisy diffs can hide functional changes.
  - Versioned variant can diverge from `designable.nib`/`keyedobjects.nib` if build pipeline is inconsistent.
- **Study notes:** Use `plutil -p`/`ibtool --objects`/`nib2objc`-style tooling for structured diffing; treat as generated artifact and verify parity with source XIB.

---

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/hr.lproj/main.nib/keyedobjects.nib`

- **Purpose:** Primary compiled binary nib archive for the Croatian Main nib.
- **Important symbols/configuration:**
  - Same major object model as `keyedobjects-110000.nib`: serialized menus, preference tabs, app table panel, and `X11Controller` connections.
  - Encodes localization strings, control settings, object IDs, and selector/outlet bindings.
  - Appears very close to the `-110000` archive, with minor serialized-key/ordering differences typical of toolchain/runtime variants.
- **Dependencies:** Same as above: AppKit nib unarchiving + matching Objective-C classes/selectors in XQuartz.
- **Integration role:** Standard runtime nib payload under `hr.lproj`; loaded when Croatian localization is selected.
- **Risks:**
  - Drift between this file and `designable.nib` can create hard-to-diagnose UI inconsistencies.
  - Binary merge conflicts are difficult to resolve safely by hand.
- **Study notes:** For source research, rely on `designable.nib` for semantics and use this file only to confirm compiled parity and packaging completeness.

