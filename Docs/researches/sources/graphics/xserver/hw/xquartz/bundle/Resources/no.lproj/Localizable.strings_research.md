# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/no.lproj/Localizable.strings

Source group: `group-022458-d0b2630c0882`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/no.lproj/Localizable.strings`

- **Purpose**: Norwegian (`no.lproj`) localization table for XQuartz UI strings, mainly quit confirmation, RandR mode switch warnings, startup `.xinitrc` prompt, menu items, and common dialog buttons.
- **Important symbols/configuration**:
  - Key-value pairs use English source strings as lookup keys (e.g., `"Do you really want to quit X11?"`).
  - Contains safety-critical warning copy for quitting X11 and changing display resolution (RandR flow).
  - Includes a token-like sequence in one string (`#%#…A`), likely a runtime-substituted keyboard shortcut marker.
  - File content appears UTF-16 style in the snippet (null bytes between characters), consistent with Apple `.strings` variants.
- **Dependencies**:
  - Consumed by Cocoa/Foundation localization loading (`Localizable.strings` convention).
  - Tied to XQuartz code paths that call these exact English keys; key text changes in code will break lookup.
- **Integration role**:
  - Provides localized UX text at runtime for dialogs/menus in the Norwegian language bundle.
  - Works with other locale metadata (`locversion.plist`) to declare compatibility/versioning.
- **Risks**:
  - Locale folder is `no.lproj` (legacy generic Norwegian); modern ecosystems often prefer `nb`/`nn`, which can cause fallback/selection ambiguity.
  - Encoding/diacritic handling is sensitive; accidental re-save in wrong encoding can corrupt strings.
  - The embedded shortcut token must remain exact; translation edits around it can break formatting/substitution.
  - Some translations may be old-style wording; potential terminology drift from current UI language standards.
- **Study notes**:
  - If auditing i18n behavior, verify runtime locale resolution order for `no` vs `nb`.
  - Confirm whether the `#%#…A` marker is interpreted by XQuartz or Cocoa and document expected format.
  - Compare this file against `en.lproj/Localizable.strings` to detect missing/extra keys.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/no.lproj/locversion.plist`

- **Purpose**: Localization metadata manifest for the Norwegian bundle.
- **Important symbols/configuration**:
  - `LprojLocale = no`
  - `LprojVersion = 106.3`
  - `LprojCompatibleVersion = 106.3`
  - `LprojRevisionLevel = 1`
- **Dependencies**:
  - Parsed by XQuartz/packaging localization version checks (and potentially build/update tooling).
  - Must stay aligned with bundle/resource version expectations.
- **Integration role**:
  - Declares locale identity and version compatibility for this `no.lproj` resource set.
  - Acts as bookkeeping for release/update synchronization of localized assets.
- **Risks**:
  - Version drift from actual localized content can cause stale translations to ship unnoticed.
  - Using `no` locale code may inherit same compatibility ambiguity noted above.
- **Study notes**:
  - Track whether other `*.lproj` bundles use the same `106.3` values; mismatches may indicate incomplete localization updates.
  - Verify if tooling still relies on `locversion.plist` or if it is legacy but retained for compatibility.

