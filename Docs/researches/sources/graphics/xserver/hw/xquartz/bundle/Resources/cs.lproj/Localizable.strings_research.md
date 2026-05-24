# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/cs.lproj/Localizable.strings

Source group: `group-022442-0b4a3fdf5334`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/cs.lproj/Localizable.strings`

- **Purpose**: Czech (`cs`) localization table for XQuartz UI strings (quit confirmations, RandR mode prompts, startup `.xinitrc` warning, menu labels, common buttons).
- **Important symbols/configuration**:
  - Key-value pairs use English source strings as keys and Czech translations as values.
  - Includes operational UI text, not just labels:
    - Quit flow: `"Do you really want to quit X11?"`, unsaved-data warning.
    - RandR flow: `"Enter RandR mode?"`, long explanation about display mode switching and key sequence fallback.
    - Startup behavior prompt around existing `~/.xinitrc`.
  - Behavioral/config-like string: `"window item modifiers" = "cmd"` (maps modifier label shown in UI).
  - Menu item text includes accelerator marker: `"Check for X11 Updates..." = "... &"`.
- **Dependencies**:
  - Loaded by Apple/XQuartz localization system via `cs.lproj`.
  - Must stay consistent with code paths that look up exact English keys (`NSLocalizedString`-style usage).
  - Encoding-sensitive: snippet shows UTF-16-style null bytes/mojibake; file likely stored in UTF-16 and can be corrupted by wrong editors/encodings.
- **Integration role**:
  - Runtime UI language layer for Czech users; directly affects dialog clarity for safety-critical prompts (quit, display mode change).
- **Risks**:
  - Key drift: changing English key text in code or file breaks lookup silently.
  - Encoding mishandling can corrupt diacritics and placeholders (for example special token like `#%#A` in RandR text).
  - Long warning strings are high risk for truncation/format issues in dialogs.
- **Study notes**:
  - Verify exact on-disk encoding and normalization before edits.
  - Cross-check placeholder/control-token preservation against base locale.
  - Prioritize regression checks on quit/RandR prompts because they carry destructive-action context.

---

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/cs.lproj/locversion.plist`

- **Purpose**: Localization metadata manifest for Czech lproj bundle.
- **Important symbols/configuration**:
  - `LprojLocale = cs`
  - `LprojVersion = 106.5`
  - `LprojCompatibleVersion = 106.5`
  - `LprojRevisionLevel = 1`
- **Dependencies**:
  - Consumed by bundle/versioning logic in Apple localization packaging/tooling.
  - Should track the corresponding base localization/framework version.
- **Integration role**:
  - Declares compatibility/version identity for `cs.lproj`; helps loader/toolchain validate this localization resource set.
- **Risks**:
  - Version mismatch with upstream/base resources can cause stale or skipped locale assets.
  - Manual edits without coordinated version policy can desync localization release state.
- **Study notes**:
  - Compare these version fields with other `*.lproj/locversion.plist` files for consistency.
  - Treat as release metadata: update only with intentional localization revision workflow.

