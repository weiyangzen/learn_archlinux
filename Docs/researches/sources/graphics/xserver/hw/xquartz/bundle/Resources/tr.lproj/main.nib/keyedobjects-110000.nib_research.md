# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/tr.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022477-e7de68f25f69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/tr.lproj/main.nib/designable.nib`

**Purpose**
Defines the Turkish (`tr.lproj`) MainMenu NIB in editable XIB/XML form for XQuartz: app menus, preferences panel, and app-menu editor panel.

**Important symbols/config**
- `customClass="X11Controller"` object (`id="196"`) is the central controller; it owns most outlets and action targets.
- App-level wiring from `NSApplication` (`File's Owner`) to `delegate`, `dockMenu`, and main `menu`.
- Menus/actions include selectors like `prefs_show:`, `toggle_fullscreen:`, `apps_table_show:`, `close_window:`, `minimize_window:`, `x11_help:`.
- Preference tabs expose many runtime flags via outlets: fullscreen, pasteboard sync modes, key mapping, mouse/focus behavior, TCP/auth security, etc.
- XIB metadata: `useAutolayout="YES"`, `toolsVersion="17701"`, Cocoa plugin `17701`, deployment identifier `macosx` version `1040`.

**Dependencies**
- Cocoa/AppKit runtime classes (`NSApplication`, `NSMenu`, `NSPanel`, `NSTableView`, etc.).
- XQuartz-specific Objective-C class/selectors in `X11Controller` must exist and stay signature-compatible.

**Integration role**
Acts as the source-of-truth localized UI definition; build tooling compiles this graph into binary keyed NIB objects consumed at runtime.

**Risks**
- Outlet/action drift: renaming/removing `X11Controller` properties or selectors will break bindings at load time.
- Localization/UI drift: Turkish strings and key equivalents can desync from other locales or behavior.
- Many `fixedFrame="YES"` controls can cause clipping/truncation on font/metrics changes.

**Study notes**
- For behavior tracing, map each control’s `action selector` to `X11Controller` methods.
- For preference semantics, this file gives the best human-readable control-to-setting mapping.

---

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/tr.lproj/main.nib/keyedobjects-110000.nib`

**Purpose**
Binary `NSKeyedArchiver` serialization of the same NIB object graph, intended for runtime loading (non-editable artifact).

**Important symbols/config**
- Contains `NSIBObjectData`, `NSConnections`, `NSMenu`/`NSWindow` objects, and Turkish UI strings.
- Encodes the same selector/outlet names seen in `designable.nib` (`prefs_changed:`, `enable_fullscreen_changed:`, `apps_table_*`, etc.).
- Includes table/menu/window serialized state (frames, flags, resources, font/color metadata).

**Dependencies**
- AppKit NIB unarchiving and Interface Builder object-key conventions.
- Must stay coherent with the controller class API used by connections.

**Integration role**
Runtime-ready compiled representation paired with locale resources; loader reconstructs object graph and connections without parsing editable XML.

**Risks**
- Binary format is merge-hostile and opaque in reviews.
- Easy to ship stale compiled data if source XIB changes but binary artifacts are not regenerated consistently.
- Variant-file complexity (`keyedobjects-110000.nib` vs `keyedobjects.nib`) can hide subtle divergence.

**Study notes**
- Use for verification of what ships, not authoring.
- String-level inspection confirms real selectors/text are embedded even though structure is binary.

---

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/tr.lproj/main.nib/keyedobjects.nib`

**Purpose**
Primary binary keyed NIB archive for the same Turkish main NIB; functionally similar role to `keyedobjects-110000.nib`.

**Important symbols/config**
- Same archive family (`bplist` + `NSKeyedArchiver` + `NSIBObjectData`) and same major controller/menu/panel wiring surface.
- Contains the same functional selector vocabulary and localized strings.
- Local diff against `keyedobjects-110000.nib` shows nontrivial serialized differences (not identical bytes), including at least one additional key token (`NSTableViewStyle_`) and broad object-index/order changes.

**Dependencies**
- Same AppKit/runtime unarchiver expectations as the `-110000` variant.
- Depends on stable mapping to `X11Controller` outlets/actions.

**Integration role**
Likely the default compiled NIB artifact in this localized bundle; coexists with versioned/alternate compiled variant.

**Risks**
- Dual compiled artifacts increase chance of ambiguous precedence and stale-resource bugs.
- Semantic vs serialization-only differences are hard to prove by text diff alone without NIB tooling.
- Binary conflict resolution in VCS is fragile.

**Study notes**
- Treat `designable.nib` as review target, then validate both binary outputs are regenerated from the same source.
- If behavior differs across macOS/Xcode environments, compare which keyed file is actually loaded at runtime.

