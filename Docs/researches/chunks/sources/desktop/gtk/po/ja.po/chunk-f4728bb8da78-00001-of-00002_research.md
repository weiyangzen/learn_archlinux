## `sources/desktop/gtk/po/ja.po` (chunk 1/2)

**Purpose**
- Japanese (`ja`) translation catalog for GTK/GDK/GSK core UI, errors, accessibility labels, printing dialogs, inspector, and CLI tooling messages.
- Maps upstream `msgid` strings to Japanese `msgstr` for user-facing runtime text.

**Important symbols/configuration**
- PO header metadata is present and current in this chunk:
  - `Project-Id-Version: gtk+ main`
  - `POT-Creation-Date: 2026-02-02`
  - `PO-Revision-Date: 2026-02-04`
  - `Language: ja`
  - `Plural-Forms: nplurals=1; plural=0;`
- Uses `msgctxt` heavily (`keyboard label`, `accessibility`, `print option`, `Color name`, etc.) to disambiguate identical English strings by UI context.
- Contains many format-sensitive entries (`%s`, `%d`, `%u`, `%p`, `%1$s/%2$s`, plural forms), plus mnemonic markers (`_Open`, `_Cancel`) and translated date/time format strings.

**Dependencies**
- GNU gettext PO/MO workflow and GTK i18n loading at runtime.
- Tight coupling to source references in `gdk/*`, `gtk/*`, `gsk/*`, `tools/*` (line refs indicate extraction points).
- Depends on locale behavior for formatting, plural rules, mnemonic rendering, and input method/keyboard label conventions.

**Integration role**
- Central localization layer spanning:
  - Core platform backends (X11/Wayland/Win32/macOS/Android)
  - UI widgets/dialogs (file chooser, print, color/font, mount ops)
  - Accessibility semantics/actions
  - Developer tools (`gtk-builder-tool`, `gtk-image-tool`, `gtk-path-tool`, `gtk-rendernode-tool`, `updateiconcache`)
- This chunk shows both end-user UI text and developer-facing CLI diagnostics, so translation quality impacts both desktop UX and tooling output.

**Risks**
- Placeholder/format mismatch risk in `%`-formatted strings can cause runtime issues or garbled output.
- Accelerator conflicts/UX regressions from mnemonic `_` placement are possible in dense dialogs.
- Consistency risk across repeated concepts (e.g., “Default”, “None”, “Open”, “Recent”) across different contexts.
- A few entries in this chunk have empty `msgstr` (for some newer inspector/image-tool options), likely resulting in fallback to English.
- Large obsolete block (`#~`) and some `fuzzy` history indicate churn; not runtime-active but can hide unresolved terminology drift.

**Study notes**
- Prioritize QA for:
  - Format-specifier integrity (`%1$s` ordering, plural entries, escaped punctuation)
  - Accessibility/action terminology consistency
  - Print dialog and filesystem operation wording (high-frequency UI paths)
  - New/untranslated entries in inspector/media/tooling sections
- Because this is chunk 1/2, cross-check chunk 2 for completion state, remaining untranslated strings, and consistency with terms introduced here.
