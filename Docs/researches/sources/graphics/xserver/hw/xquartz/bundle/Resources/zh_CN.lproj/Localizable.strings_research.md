# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_CN.lproj/Localizable.strings

Source group: `group-022480-49e0b3daaa3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_CN.lproj/Localizable.strings`

**Purpose**
- Simplified Chinese localization table for XQuartz UI text (dialogs, menu items, buttons, prompts).
- Maps English source keys to `zh_CN` translations used at runtime by macOS localization APIs.

**Important symbols / configuration**
- Core user-facing keys include quit confirmation, RandR mode prompt, startup `~/.xinitrc` warning, and generic controls:
  - `"Do you really want to quit X11?"`
  - `"Enter RandR mode?"`
  - `"Allow"`, `"Always Allow"`, `"Cancel"`, `"Quit"`, `"Yes"`, `"No"`, `"Terminal"`, `"Mac Help"`.
- Also includes menu/config text such as:
  - `"window item modifiers" = "command"`
  - `"Check for X11 Updates..."` localized label.

**Dependencies**
- Consumed by Cocoa/XQuartz localization loading (`*.lproj/Localizable.strings` convention).
- Depends on exact key matching with source code; if code-side key changes, lookup falls back (likely to base language).

**Integration role**
- Forms the `zh_CN.lproj` language pack for XQuartz bundle resources.
- Supports user prompts around sensitive actions (quitting X11, display mode change) and onboarding behavior (`.xinitrc` flow).

**Risks**
- File appears UTF-16 (with null-separated characters in snippet); incorrect encoding handling can corrupt translations.
- Some entries look mojibake/garbled in this view, which may indicate either display-decoding issues or potential stored corruption.
- Missing translator comments (“No comment provided by engineer”) increase chance of context-inaccurate wording.

**Study notes**
- Verify actual on-disk encoding and parseability with `plutil`/`iconv` before editing.
- Cross-check key coverage against `Base.lproj` or source locale to detect drift/missing keys.
- Prioritize QA on long multiline dialogs (RandR and `.xinitrc`) where truncation or placeholder issues are most likely.

---

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_CN.lproj/locversion.plist`

**Purpose**
- Metadata file declaring version/compatibility info for the `zh_CN.lproj` localization bundle.

**Important symbols / configuration**
- `LprojCompatibleVersion`: `106.3`
- `LprojVersion`: `106.3`
- `LprojLocale`: `zh_CN`
- `LprojRevisionLevel`: `1`

**Dependencies**
- Read by bundle/localization management tooling (Apple plist consumers) to validate locale package compatibility.
- Tied to release/versioning workflow of XQuartz resource bundles.

**Integration role**
- Acts as control-plane metadata for the locale pack; helps ensure the right localization revision is shipped/loaded.

**Risks**
- Version mismatch with other lproj bundles can cause stale or skipped locale resources.
- Manual edits without synchronized release process can desync compatibility markers from actual translation content.

**Study notes**
- Compare these version fields across sibling `*.lproj/locversion.plist` files for consistency.
- Track whether `LprojRevisionLevel` is incremented when `Localizable.strings` changes in release history.

