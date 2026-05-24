# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/German.lproj/Localizable.strings

Source group: `group-022430-e252e99e860b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/German.lproj/Localizable.strings`

- **Purpose**: German localization table for XQuartz UI strings (quit confirmation, RandR resolution-change prompts, startup `.xinitrc` migration prompt, common buttons/menu labels).
- **Important symbols/configuration**:
  - Keys are English source strings; values are German translations (standard Apple `.strings` pattern).
  - Contains high-impact UX/security-ish decision labels: `"Allow"`, `"Always Allow"`, `"Cancel"`, `"Quit"`, `"Yes"`, `"No"`.
  - Contains behavior-related text for display mode switching (`"Enter RandR mode?"`, forced return key sequence mention) and startup environment migration (`~/.xinitrc` dialog).
  - `"window item modifiers" = "command"` indicates platform-specific modifier naming in localized UI.
- **Dependencies**:
  - Consumed by macOS localization APIs in XQuartz bundle loading (`German.lproj` locale directory).
  - Strongly coupled to exact key text in source code; any English key change breaks lookup for this locale.
- **Integration role**:
  - Provides user-facing German copy for critical dialogs that gate quitting X11, permission-like actions, and display mode changes.
  - Keeps menu and action labels aligned with the rest of localized bundle resources.
- **Risks**:
  - The provided content shows UTF-16-style null-separated bytes and apparent mojibake/control-sequence artifacts (for umlauts and key-sequence token), suggesting encoding/escaping fragility.
  - Long translated strings with embedded control placeholders (e.g., forced-return shortcut token) can break formatting if placeholder semantics differ from source.
  - Some comments are generic (“No comment provided by engineer”), so translator intent/context is weak for future maintenance.
- **Study notes**:
  - Verify actual on-disk encoding (`UTF-16` vs `UTF-8`) and ensure tooling preserves it.
  - Cross-check placeholder/control token handling in RandR warning strings against the base locale.
  - Audit for key drift versus upstream English `Localizable.strings` during upgrades.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/German.lproj/locversion.plist`

- **Purpose**: Locale metadata/version manifest for `German.lproj`.
- **Important symbols/configuration**:
  - `LprojLocale = de`
  - `LprojCompatibleVersion = 106`
  - `LprojVersion = 106`
  - `LprojRevisionLevel = 1`
- **Dependencies**:
  - Read by bundle/localization versioning logic during packaging/runtime compatibility checks.
- **Integration role**:
  - Declares that this German localization set matches resource schema/version `106`, enabling compatibility gating with the corresponding base resources.
- **Risks**:
  - Version mismatch against base localization resources can cause stale/incomplete translations or runtime fallback behavior.
  - Manual version bumps without string parity checks can hide missing/obsolete keys.
- **Study notes**:
  - Compare these version fields with other `*.lproj/locversion.plist` files and the canonical/base locale to confirm synchronization policy.

