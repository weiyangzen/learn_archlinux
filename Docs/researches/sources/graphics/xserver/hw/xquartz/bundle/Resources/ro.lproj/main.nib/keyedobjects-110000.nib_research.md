# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/ro.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022467-a9a46cd8d875`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/ro.lproj/main.nib/designable.nib`
- **Purpose:** Human-readable Interface Builder (`.xib`) source for the Romanian (`ro.lproj`) XQuartz main UI: app menus, Preferences panel, app-menu editor panel, and Dock menu.
- **Important symbols/config:**
  - `customClass="X11Controller"` object (`id="196"`) is the central controller; it owns many outlets (`enable_tcp`, `enable_auth`, `sync_*`, `focus_*`, `apps_table`, etc.).
  - Menu/action wiring includes selectors like `prefs_show:`, `prefs_changed:`, `toggle_fullscreen:`, `apps_table_*`, `close_window:`, `x11_help:`.
  - Declares `NSApplication` delegate and main menu/dock menu outlets.
  - UI structure includes tabs for **Intrare / Ieșire / Pasteboard / Ferestre / Securitate**.
  - XIB metadata: `toolsVersion="17701"`, Cocoa plugin, deployment `macosx 10.4`, `useAutolayout="YES"`.
- **Dependencies:** AppKit/Cocoa classes (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`) plus project-side Objective-C class `X11Controller` implementing all referenced selectors/outlets.
- **Integration role:** Source-of-truth editable UI resource that is compiled into keyed nib objects used at runtime by XQuartz.
- **Risks:**
  - Outlet/action drift vs `X11Controller` implementation can cause runtime failures (unrecognized selector, missing behavior).
  - Localization-specific text/labels can become inconsistent with other locales or feature behavior.
  - Legacy deployment target + modern tooling may cause subtle compatibility serialization issues.
- **Study notes:** Cross-check `X11Controller` implementation for every referenced selector/outlet; compare Romanian strings against `Base.lproj`/`en.lproj` to catch semantic mistranslations in security and clipboard options.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/ro.lproj/main.nib/keyedobjects-110000.nib`
- **Purpose:** Compiled binary nib archive (`bplist` via `NSKeyedArchiver`) for the same Romanian UI, likely a version-specific build artifact (filename suggests macOS 11-era variant).
- **Important symbols/config observed in archive text:**
  - Encodes the same controller/action graph (`X11Controller`, `prefs_changed:`, `apps_table_*`, `toggle_fullscreen:` etc.).
  - Includes serialized AppKit object graph (`NSMenu`, `NSWindowTemplate`, `NSTableView`, `NSButtonCell`, etc.) and localized Romanian menu/label strings.
- **Dependencies:** Consumed by macOS nib loader; tightly coupled to AppKit class names and `X11Controller` symbol availability at runtime.
- **Integration role:** Runtime-loadable binary counterpart of the designable nib; used for faster loading and compatibility with specific OS/toolchain expectations.
- **Risks:**
  - Binary format is not review-friendly; changes are opaque in diffs.
  - If generated from a different Xcode/AppKit serialization schema, can diverge subtly from source nib behavior.
  - Maintaining multiple compiled nib variants increases desync risk.
- **Study notes:** Prefer validating by regenerating from `designable.nib` and diffing behavioral outputs (menus/actions) rather than raw binary comparison.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/ro.lproj/main.nib/keyedobjects.nib`
- **Purpose:** Primary compiled binary nib archive for Romanian XQuartz main UI.
- **Important symbols/config observed in archive text:**
  - Mirrors the same UI graph and controller wiring seen in `designable.nib`.
  - Contains Romanian localized strings and serialized widgets/windows/menus.
  - Appears very close to `keyedobjects-110000.nib`, with possible serialization-key differences (toolchain/version-dependent fields).
- **Dependencies:** Same as other keyed nib: AppKit nib unarchiving + project `X11Controller` implementation.
- **Integration role:** Main runtime nib payload for `ro.lproj` localization.
- **Risks:**
  - Dual compiled artifacts (`keyedobjects.nib` and `keyedobjects-110000.nib`) can drift and cause platform-specific UI inconsistencies.
  - Binary merge conflicts are hard to resolve correctly.
- **Study notes:** Determine build/install selection logic for `keyedobjects*.nib` in XQuartz build scripts; confirm which file ships/loads on each macOS target and whether both are still required.

