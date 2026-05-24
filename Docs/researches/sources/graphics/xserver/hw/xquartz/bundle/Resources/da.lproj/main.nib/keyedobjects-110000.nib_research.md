# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/da.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022445-014241af51c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/da.lproj/main.nib/designable.nib`

- **Purpose**
  - Danish-localized Interface Builder source (`.xib`-style XML) for XQuartz main UI: app menu, dock menu, preferences panel, and “Edit Programs” panel.

- **Important symbols / configuration**
  - Root app object: `NSApplication` with outlets to `delegate`, `dockMenu`, and `menu`.
  - Main controller object: custom class `X11Controller` (`id=196`) with many outlets for prefs widgets:
    - Input/window/security/clipboard/fullscreen toggles (`enable_tcp`, `enable_auth`, `enable_fullscreen`, `sync_*`, `focus_*`, `click_through`, `option_sends_alt`, etc.).
  - Action selectors wired to controller/app include:
    - `prefs_show:`, `prefs_changed:`, `enable_fullscreen_changed:`
    - window actions (`close_window:`, `minimize_window:`, `zoom_window:`, `next_window:`, `previous_window:`, `bring_to_front:`)
    - app menu actions (`toggle_fullscreen:`, `x11_help:`, `apps_table_*`).
  - IB metadata indicates macOS Cocoa runtime, deployment `1040`, Cocoa plugin `17701`, autolayout enabled.

- **Dependencies**
  - AppKit/Cocoa classes (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, etc.).
  - Runtime dependency on `X11Controller` implementing all connected selectors/outlets.

- **Integration role**
  - Acts as the authoritative editable UI definition for `da.lproj` (Danish localization).
  - Connects visible localized strings and controls to XQuartz runtime behavior through `X11Controller`.

- **Risks**
  - Broken outlet/action wiring causes runtime nib-load failures or silent nonfunctional controls.
  - Localization drift: Danish strings may diverge from behavior if base nib/controller changes.
  - Duplicate tab identifiers (`identifier="2"` repeated) may be intentional but is a potential maintenance hazard.

- **Study notes**
  - Treat this file as the source-of-truth for UI edits; compiled keyedobject nibs should be regenerated, not hand-edited.
  - Cross-check selector names in `X11Controller` implementation when auditing preference behavior.

---

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/da.lproj/main.nib/keyedobjects-110000.nib`

- **Purpose**
  - Compiled binary nib payload (`NSKeyedArchiver` bplist) for the same Danish `main.nib` UI, likely tied to a specific tool/runtime format variant.

- **Important symbols / configuration**
  - Contains serialized object graph markers: `NSIBObjectData`, `NSMenu`, `NSWindowTemplate`, `NSTabView`, `NSTableView`, etc.
  - Retains class/action/outlet strings seen in source nib (e.g., `X11Controller`, `prefs_changed:`, `toggle_fullscreen:`, `apps_table_*`, `sync_*`, `enable_*`).
  - Includes localized Danish UI strings and menu labels in encoded form.

- **Dependencies**
  - macOS nib unarchiving machinery (`NSKeyedArchiver`/AppKit).
  - Must match runtime expectations of `X11Controller` symbols and outlet names.

- **Integration role**
  - Runtime-consumable compiled artifact corresponding to the editable `designable.nib`.
  - Likely loaded by bundle resource lookup for `da.lproj`.

- **Risks**
  - Binary format is opaque and hard to review in diffs; accidental corruption is easy to miss.
  - Can become stale relative to `designable.nib` if regeneration pipeline is skipped.
  - Merge conflicts are difficult to resolve semantically.

- **Study notes**
  - Prefer inspecting/editing `designable.nib`; use Xcode/`ibtool` workflows to regenerate this file.
  - For code reviews, validate symbolic strings/selectors remain aligned rather than diffing raw binary bytes.

---

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/da.lproj/main.nib/keyedobjects.nib`

- **Purpose**
  - Another compiled binary nib archive for the same Danish `main.nib` resource set (non-`-110000` variant).

- **Important symbols / configuration**
  - Same serialized UI domains as above: app/menu/prefs/edit-programs windows and control graph.
  - Contains same key runtime hooks (`X11Controller`, menu actions, prefs selectors/outlets) and Danish labels.

- **Dependencies**
  - Same AppKit nib loader and controller symbol contracts as `keyedobjects-110000.nib`.

- **Integration role**
  - Companion compiled nib artifact; may serve compatibility across tooling/runtime revisions.
  - Together with `keyedobjects-110000.nib`, suggests multiple generated outputs from one source nib.

- **Risks**
  - Dual compiled artifacts increase chance of drift (one regenerated, one stale).
  - Binary-only diffs reduce auditability and can hide unintended UI wiring changes.

- **Study notes**
  - Confirm build/release process defines which compiled keyedobjects file is canonical at runtime.
  - When updating localized UI, regenerate both compiled outputs consistently from `designable.nib`.

