# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/pt.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022463-6e1314accd2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/pt.lproj/main.nib/designable.nib`

- **Purpose**: Human-readable Interface Builder XIB for the Portuguese (`pt.lproj`) XQuartz main UI, including app menus, Dock menu, Preferences panel, and “Edit Programs” panel.
- **Important symbols/configuration**:
  - Root owner is `NSApplication`; delegate is wired to `X11Controller` (`id=196`).
  - Many menu actions target `X11Controller` selectors, e.g. `prefs_show:`, `toggle_fullscreen:`, `apps_table_show:`, `close_window:`, `x11_help:`, `prefs_changed:`.
  - `X11Controller` outlets map to many preference controls (`enable_fullscreen`, `enable_tcp`, `sync_*`, `focus_*`, `option_sends_alt`, etc.).
  - Preferences organized into tabs: **Entrada**, **Saída**, **Área de Colagem**, **Janelas**, **Segurança**.
  - Contains localized strings for menu titles, option labels, and explanatory help text.
- **Dependencies**:
  - AppKit/Cocoa classes (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, `NSButton`, etc.).
  - Runtime Objective-C class `X11Controller` must implement all connected selectors and outlets.
- **Integration role**:
  - Defines the Portuguese UI wiring for XQuartz behavior toggles; UI controls map directly to runtime preference handling via `prefs_changed:` and related actions.
- **Risks**:
  - Selector/outlet mismatch with `X11Controller` can break UI at runtime.
  - Localization edits can drift from behavior semantics (especially security/clipboard/fullscreen options).
  - Duplicate source-of-truth risk if this XIB and compiled nib binaries diverge.
- **Study notes**:
  - Validate every action/outlet against `X11Controller` implementation.
  - Compare with base/English nib to detect translation-only vs structural differences.
  - Treat this as the canonical editable form; binary nibs should be regenerated, not hand-edited.

---

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/pt.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose**: Compiled binary nib archive (`bplist`) for the same Portuguese main nib content.
- **Important symbols/configuration observed in archive strings**:
  - Same core object graph appears: `NSApplication`, `X11Controller`, menus/panels, table columns (`Nome`, `Comando`, `Atalho`), and Portuguese labels.
  - Same action/outlet names appear serialized (`prefs_changed:`, `apps_table_*`, `toggle_fullscreen:`, `enable_fullscreen_changed:`, etc.).
  - Includes serialized AppKit state metadata (table/scroll/header view flags, fonts, colors, geometry).
- **Dependencies**:
  - Nib loader / `NSKeyedArchiver` format compatibility.
  - Same runtime dependency on `X11Controller` selector/outlet contract.
- **Integration role**:
  - Runtime-loadable compiled form of the Portuguese nib resources; likely used instead of XML at app load time.
- **Risks**:
  - Hard to review/merge manually; binary conflicts are opaque.
  - If regenerated from a different toolchain/version, subtle serialized differences may appear without obvious functional intent.
  - Can silently go stale versus `designable.nib`.
- **Study notes**:
  - Use `plutil`/`ibtool`/`strings` for auditing and diffing.
  - Prefer source-level changes in `designable.nib`, then regenerate this artifact consistently.

---

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/pt.lproj/main.nib/keyedobjects.nib`

- **Purpose**: Primary compiled binary nib archive for the Portuguese main nib bundle.
- **Important symbols/configuration**:
  - Same serialized UI/action/outlet model as `keyedobjects-110000.nib`, including `X11Controller` bindings and Portuguese strings.
  - Contains low-level serialized AppKit object/property state (frames, flags, fonts/colors, menu structure, tab/panel content).
- **Dependencies**:
  - Cocoa nib unarchiving and `X11Controller` runtime ABI (selector names/outlet keys).
- **Integration role**:
  - Main compiled nib payload for `pt.lproj/main.nib`; drives actual localized UI loading in packaged app resources.
- **Risks**:
  - Same binary-maintenance risks as above (non-reviewable diffs, merge pain, accidental drift).
  - Presence of both `keyedobjects.nib` and `keyedobjects-110000.nib` introduces synchronization risk if regeneration/update flow is inconsistent.
- **Study notes**:
  - Treat both keyedobject files as generated artifacts and keep regeneration deterministic.
  - Verify behavioral parity by checking that all selectors/outlets found here still exist in code after refactors.

