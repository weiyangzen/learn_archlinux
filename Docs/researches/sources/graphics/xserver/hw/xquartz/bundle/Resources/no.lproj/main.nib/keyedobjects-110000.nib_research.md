# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/no.lproj/main.nib/keyedobjects-110000.nib

Source group: `group-022459-b2a9ac8eaf5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/no.lproj/main.nib/designable.nib`
- **Purpose:** Human-readable XIB for XQuartz’s Norwegian (`no.lproj`) app UI. It defines the main menu, dock menu, Preferences panel, and “Edit Programs” panel.
- **Important symbols/configuration:** Central controller is `X11Controller` (`id="196"`), wired as `NSApplication` delegate and connected to many outlets (`enable_fullscreen`, `enable_tcp`, `sync_*`, `apps_table`, etc.) and actions (`prefs_changed:`, `toggle_fullscreen:`, `apps_table_*`, `x11_help:`). Menus are localized Norwegian strings, with key equivalents (`q`, `h`, `m`, `w`, etc.). Uses `useAutolayout="YES"` but many views are still `fixedFrame="YES"`.
- **Dependencies:** AppKit/Cocoa runtime (`NSApplication`, `NSMenu`, `NSPanel`, `NSTabView`, `NSTableView`, `NSButton`, etc.) and a matching Objective-C implementation of `X11Controller` selectors/outlets.
- **Integration role:** Source-of-truth editable UI definition that is compiled into keyed NIB payloads for runtime loading in this locale.
- **Risks:**  
  - Outlet/action drift can break runtime behavior silently if `X11Controller` code changes.  
  - Localized menu text and shortcuts can conflict with X11 app key usage.  
  - Heavy fixed-frame layout may age poorly across font/scale/accessibility changes.  
  - Security-related preferences are user-facing here; mistranslation can cause unsafe configuration.
- **Study notes:** Verify selector coverage in `X11Controller` first; then inspect preference persistence paths for each `sync_*`/security flag. Treat this file as the easiest review anchor before binary NIBs.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/no.lproj/main.nib/keyedobjects-110000.nib`
- **Purpose:** Binary keyed-archive NIB payload corresponding to the same localized UI, likely a compiled artifact variant.
- **Important symbols/configuration:** Embedded strings show the same structure and symbols as the XIB: `X11Controller`, `MainMenu`, `dockMenu`, `prefs_panel`, `apps_table`, selectors like `prefs_changed:`, `toggle_fullscreen:`, `apps_table_show:`, `x11_help:`, and Norwegian labels.
- **Dependencies:** Loaded by Cocoa `NSKeyedArchiver`/`NSNib` infrastructure at runtime; depends on identical class/selector availability in app code.
- **Integration role:** Runtime-consumable representation used instead of editable XML during app launch/localization loading.
- **Risks:**  
  - Binary format is hard to review and easy to let drift from source XIB in build/release pipelines.  
  - If stale relative to `designable.nib`, locale-specific runtime bugs can appear without obvious source diffs.  
  - Merge/version-control diffs are low-signal due to binary encoding.
- **Study notes:** For reliable audits, decode with `plutil`/`ibtool` and diff against `designable.nib`; prioritize selector/outlet parity checks.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/no.lproj/main.nib/keyedobjects.nib`
- **Purpose:** Another binary keyed-archive NIB for the same Norwegian main nib bundle; appears to be the primary compiled form.
- **Important symbols/configuration:** Same major object graph/signatures are present (`NSIBObjectData`, `X11Controller`, menu/action/outlet names, localized strings). Content closely tracks `designable.nib` and largely overlaps `keyedobjects-110000.nib`.
- **Dependencies:** Cocoa nib loader + XQuartz UI/controller implementation; requires class/selector consistency.
- **Integration role:** Packaged runtime UI artifact that the app can load directly for `no.lproj`.
- **Risks:**  
  - Dual binary artifacts (`keyedobjects.nib` and `keyedobjects-110000.nib`) increase maintenance ambiguity if generation rules are unclear.  
  - Binary-only changes obscure intent and can hide accidental localization regressions.  
  - Subtle toolchain metadata differences may affect behavior on specific macOS/runtime combinations.
- **Study notes:** Determine authoritative build source and whether both keyed files are required; if yes, enforce deterministic regeneration and CI checks against the editable XIB.

