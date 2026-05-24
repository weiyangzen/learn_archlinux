# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/pl.lproj/Localizable.strings

Source group: `group-022460-b0f93514ef81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/pl.lproj/Localizable.strings`

**Purpose**
- Polish (`pl`) localization table for XQuartz UI strings.
- Provides translations for quit confirmation, RandR mode prompts, startup `.xinitrc` warning, menu items, and common buttons (`Allow`, `Cancel`, `Yes/No`, `Quit`).

**Important symbols / configuration**
- Standard Apple `.strings` key-value entries: English source key on left, Polish translation on right.
- Keys include long user-facing dialog bodies and short action labels.
- Contains translator comments (`/* ... */`) that indicate context (quit dialog, RandR dialog, etc.).
- File content appears UTF-16 encoded in the excerpt (NUL-separated bytes), with some visibly garbled glyphs in this view.

**Dependencies**
- Consumed by Cocoa/XQuartz localization lookup (e.g., `NSBundle` localized string resolution for `pl.lproj`).
- Coupled to exact source-string keys used by XQuartz code/UI resources.

**Integration role**
- One locale resource in XQuartz bundle; selected when UI locale is Polish.
- Works alongside locale metadata (`locversion.plist`) to identify compatibility/version of this translation set.

**Risks**
- Encoding/view corruption risk: garbled characters in excerpt suggest potential display/encoding mismatch; Polish diacritics and special tokens could be broken if file is edited with wrong encoding.
- Key drift risk: if upstream English keys change, translations stop resolving (fallback to base language).
- Placeholder/token integrity risk in long RandR string (visible odd token sequence) if symbolic shortcut markers are altered.

**Study notes**
- Verify canonical on-disk encoding before edits (likely UTF-16 as typical for older Apple `.strings` files).
- Compare with base `Localizable.strings` to ensure all keys are present and placeholder syntax matches exactly.
- High-value regression checks: quit flow, RandR permission prompt, startup `.xinitrc` dialog, update menu title.

---

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/pl.lproj/locversion.plist`

**Purpose**
- Locale metadata manifest for Polish lproj resources.

**Important symbols / configuration**
- `LprojLocale = pl`
- `LprojCompatibleVersion = 106.3`
- `LprojVersion = 106.3`
- `LprojRevisionLevel = 1`

**Dependencies**
- Used by XQuartz/localization packaging logic to track locale resource compatibility/versioning.
- Implicitly tied to corresponding `.lproj` string/resource files.

**Integration role**
- Lightweight version gate/descriptor for this locale bundle.
- Helps keep translation pack aligned with expected XQuartz resource version.

**Risks**
- Version mismatch risk if strings are updated without bumping or aligning locale version metadata.
- Operational ambiguity if tooling expects specific semantics for `CompatibleVersion` vs `Version` and they diverge unexpectedly.

**Study notes**
- Treat this as release/packaging metadata, not runtime UI text.
- When updating Polish translations in a release workflow, confirm whether `LprojVersion`/`RevisionLevel` should be incremented in lockstep with upstream policy.

