# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/hu.lproj/Localizable.strings

Source group: `group-022454-eccde1cc89eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/hu.lproj/Localizable.strings`

- **Purpose**
  - Hungarian (`hu`) localization table for XQuartz UI text (dialogs, buttons, menu labels, prompts).

- **Important symbols / configuration**
  - String-key mappings where the **English source text is the lookup key** (e.g., quit warning, RandR resolution-change prompt, `Allow`, `Cancel`, `Yes/No`, `Terminal`).
  - Multi-line prompt for existing `~/.xinitrc` uses escaped newlines (`\n\n`).
  - Contains special tokens/placeholders (notably `#%#...A`) embedded in the RandR warning; these must remain intact.
  - Menu translation includes `&` in `"Check for X11 Updates..."`, likely tied to mnemonic/accelerator behavior.

- **Dependencies**
  - Apple/Xcode localization loading via `.lproj` bundles and `Localizable.strings`.
  - XQuartz codepaths that call localized lookups using the exact English keys.

- **Integration role**
  - Runtime language resource selected when locale resolves to Hungarian; drives end-user text in XQuartz prompts and menu items.

- **Risks**
  - File appears UTF-16/legacy-encoded; wrong editor encoding can corrupt accents/placeholders.
  - Any key text change breaks lookup (falls back/misses translation).
  - Placeholder/mnemonic token mistranslation can break UI behavior or remove key-sequence hints.
  - Long warning strings risk truncation in UI controls.

- **Study notes**
  - Validate against the canonical English `Localizable.strings` for key parity.
  - Verify placeholder tokens are byte-for-byte preserved.
  - Smoke-test Hungarian UI paths: quit flow, RandR prompt, startup `.xinitrc` dialog, updates menu label.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/hu.lproj/locversion.plist`

- **Purpose**
  - Localization metadata manifest for Hungarian resource pack.

- **Important symbols / configuration**
  - `LprojLocale = hu`
  - `LprojVersion = 106.5`
  - `LprojCompatibleVersion = 106.5`
  - `LprojRevisionLevel = 1`

- **Dependencies**
  - Consumed by XQuartz/Apple bundle localization/version compatibility logic.

- **Integration role**
  - Declares locale identity and version compatibility for `hu.lproj`, helping resource selection and update/version checks.

- **Risks**
  - Version mismatch with base resources can cause fallback behavior or stale localization acceptance/rejection.
  - Manual edits without coordinated upstream versioning can desync packaging/update tooling.

- **Study notes**
  - Keep version fields aligned with upstream XQuartz localization baseline when updating translations.
  - Increment revision/version intentionally when changing localized assets.

