# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/el.lproj/Localizable.strings

Source group: `group-022446-52623eca62d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/el.lproj/Localizable.strings`

- **Purpose**
  - Greek (`el`) localization table for XQuartz UI strings (quit prompts, RandR prompt text, menu/actions, startup `~/.xinitrc` warning, update check label).

- **Important symbols/configuration**
  - Standard Apple `.strings` key/value pairs where **English source text is the key** and Greek translation is the value.
  - Includes control/keycap glyph sequence `⌥⌘A` in the RandR recovery instruction; this is user-facing and should remain exact.
  - File encoding is **UTF-16 big-endian**; content includes Greek characters and ellipsis (`…`).

- **Dependencies**
  - Loaded by Cocoa/XQuartz localization lookup via `el.lproj` bundle conventions and `NSLocalizedString`-style key matching.
  - Depends on source code using these exact English keys; any source-string drift breaks lookup.

- **Integration role**
  - Supplies Greek text for runtime dialogs/menus in XQuartz, including:
    - Quit confirmation and data-loss warning.
    - RandR mode transition warning/instructions.
    - Generic actions (`Allow`, `Always Allow`, `Cancel`, `Quit`, `Yes/No`, `Terminal`).
    - Startup migration dialog for existing `~/.xinitrc`.
    - Update menu item: `Check for X11 Updates...`.

- **Risks**
  - **Encoding risk**: editing with tools that assume UTF-8 can corrupt file or characters.
  - **Key-coupling risk**: keys are full English sentences; punctuation/spacing changes in code can silently cause fallback to base locale.
  - **UX consistency risk**: strings with platform symbols (`⌥⌘A`) and punctuation (ellipsis vs `...`) should stay consistent with actual shortcuts/UI conventions.

- **Study notes**
  - Treat as localization artifact, not logic.
  - When auditing translation completeness, compare keys against base `Localizable.strings`.
  - Preserve newline escapes (`\n\n`) in long dialog strings.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/el.lproj/locversion.plist`

- **Purpose**
  - Locale metadata manifest for Greek lproj resource versioning/compatibility.

- **Important symbols/configuration**
  - `LprojLocale = el`
  - `LprojVersion = 106.5`
  - `LprojCompatibleVersion = 106.5`
  - `LprojRevisionLevel = 1`

- **Dependencies**
  - Consumed by XQuartz/Apple bundle localization packaging/version checks (build/distribution tooling and/or runtime locale asset validation).

- **Integration role**
  - Declares that this Greek localization bundle matches localization version `106.5` and revision `1`, enabling compatibility tracking across resource updates.

- **Risks**
  - Version mismatch with other locale bundles or base resources can cause stale/incomplete localization state.
  - Manual edits without synchronized release/version policy can break tooling expectations.

- **Study notes**
  - Keep this file aligned with upstream localization release tags.
  - Changes here are metadata-only but should be reviewed together with `.strings` updates.

