# Research: sources/desktop/gtk/po/ja.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/ja.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/ja.po/chunk-f4728bb8da78-00001-of-00002_research.md` |
| 2 | 262144-269516 | `Docs/researches/chunks/sources/desktop/gtk/po/ja.po/chunk-f4728bb8da78-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f4728bb8da78-00001-of-00002`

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

### Chunk 2: `chunk-f4728bb8da78-00002-of-00002`

## CHUNK Notes: `sources/desktop/gtk/po/ja.po` (bytes `262144-269516`)

### Purpose
This chunk is part of the Japanese gettext catalog for GTK, and it is dominated by **obsolete entries** (`#~ msgid` / `#~ msgstr`). It preserves older UI/error strings and translations that are no longer active in the current POT template.

### Important Symbols / Format Details
- `#~` marks removed/obsolete translation units.
- `msgctxt` appears for disambiguation (notably input-method menu labels).
- C-style format placeholders are present:
  - Simple `%s`, `%d`
  - Positional forms like `%2$s`, `%1$s` (important for JP word order)
- Time format string appears: `"Yesterday at %-I:%M %P"` translated to Japanese-style ordering.
- One context key has a typo in obsolete data: `input menthod menu` (likely historic source typo).

### Dependencies
- GNU gettext PO tooling (`msgfmt`, `msgmerge`) and runtime locale loading.
- GTK/Glib i18n integration that resolves `msgid` + optional `msgctxt`.
- Upstream source strings from multiple GTK subsystems (printing, builder parsing, CSS inspector, IM modules, serialization errors).

### Integration Role
Even though these entries are obsolete, they act as translation history during merge/update workflows and can help recover prior phrasing when strings reappear. Active runtime UI should not use `#~` entries.

### Risks
- Placeholder mismatch risk if obsolete strings are manually revived without validating `%` specifiers.
- Translation drift: old wording may conflict with current UX terminology if reused blindly.
- Context-sensitive strings (`msgctxt`) can break if context keys change.
- Historic typos in context keys indicate potential merge noise or dead keys.

### Study Notes
- This chunk reflects broad GTK surface coverage: text serialization/parser errors, printing state, input-method labels, CSS/debug UI text.
- If auditing localization quality, prioritize active (non-`#~`) entries first; use this chunk as fallback reference only.
- Validate any reactivated strings with `msgfmt --check-format` to catch format-string issues early.
