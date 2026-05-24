# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/sv.lproj/Localizable.strings

Source group: `group-022472-fca8e1ef524f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/sv.lproj/Localizable.strings`

**Purpose**
- Swedish (`sv`) localization map for XQuartz UI strings.
- Provides translated dialog titles/messages, button labels, menu items, and prompts used at runtime.

**Important symbols / configuration**
- Standard Apple `.strings` key-value entries where the **English source string is the key** and Swedish text is the value.
- Notable functional string groups:
  - Quit confirmation (`"Do you really want to quit X11?"`, unsaved-changes warning).
  - RandR mode prompts (`"Enter RandR mode?"`, long resolution-change warning).
  - Generic controls (`Allow`, `Always Allow`, `Cancel`, `Quit`, `Yes`, `No`).
  - Startup `.xinitrc` migration/compatibility dialog.
  - `"window item modifiers" = "command"` (likely menu shortcut modifier localization/setting text).
  - Update menu entry (`"Check for X11 Updates..."`).

**Dependencies**
- Consumed by Cocoa/Foundation localization loading (`sv.lproj`) in XQuartz bundle resources.
- Depends on exact string-key matches with source/UI code; key drift breaks lookup.
- File appears UTF-16-encoded (null-separated bytes in excerpt), so tooling must preserve encoding.

**Integration role**
- Part of XQuartz i18n resource set for Swedish users.
- Works with other locale assets and app code that calls localized string lookup by English key.

**Risks**
- Key-coupling risk: editing English keys (instead of values) silently disables localization.
- Encoding risk: converting UTF-16 `.strings` to UTF-8/plain text without care can corrupt characters (`å/ä/ö`) or parsing.
- Placeholder/control-sequence risk: embedded token near `#%#...A` in RandR warning looks special/non-printable; accidental modification may break runtime formatting/help text.
- Translation quality/terminology consistency risk (e.g., mixed UI style, legacy OS X phrasing).

**Study notes**
- Verify this file against sibling locale files to confirm placeholder semantics and key parity.
- If modernizing, consider migration to key-based localization IDs to avoid English-key fragility.
- Add lint/checks for missing/extra keys and encoding validation in CI.

---

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/sv.lproj/locversion.plist`

**Purpose**
- Metadata plist describing version/compatibility for the Swedish localization bundle.

**Important symbols / configuration**
- `LprojLocale = sv`
- `LprojVersion = 106.3`
- `LprojCompatibleVersion = 106.3`
- `LprojRevisionLevel = 1`

**Dependencies**
- Read by bundle/localization management logic (build or runtime) to validate locale resource version compatibility.

**Integration role**
- Companion manifest for `sv.lproj` resources; helps ensure the Swedish localization pack matches expected XQuartz localization versioning.

**Risks**
- Version skew: if strings are updated without corresponding plist version discipline, compatibility checks or release tracking may become unreliable.
- Manual edits can introduce inconsistent semantic meaning between `Version` and `CompatibleVersion`.

**Study notes**
- Compare this plist with other `*.lproj/locversion.plist` files for uniform version policy.
- Confirm whether build/release scripts actually enforce these fields or they are informational only.

