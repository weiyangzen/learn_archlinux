# Research: sources/desktop/gtk/po/fi.po

Source group: `group-010652-cb9eed0245fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/fi.po`

**Purpose**
- Finnish (`fi`) gettext catalog for GTK/GDK/GSK and GTK tooling UI/error strings.
- Maps upstream `msgid` strings to localized `msgstr` values used at runtime for Finnish locales.

**Important symbols/configuration**
- Header metadata defines catalog identity and workflow:
  - `Project-Id-Version: gtk+`
  - `POT-Creation-Date: 2026-02-20`
  - `PO-Revision-Date: 2026-02-20`
  - `Language: fi`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses standard PO mechanisms:
  - `msgctxt` for context-separated keys (keyboard labels, accessibility roles, print options, etc.).
  - `#, c-format` / `#, no-c-format` for printf-style placeholder handling.
  - `#, fuzzy` marks uncertain/outdated translations needing review.
  - `#~` obsolete entries retained for history.

**Dependencies**
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and GTK i18n loading path.
- Source-string linkage to many GTK modules (GDK backends, Inspector, print backends, tools).
- Editing workflow/tooling (notably `Poedit 3.8` per header).

**Integration role**
- Central Finnish localization layer across:
  - Core runtime messages (clipboard, GL/Vulkan/EGL, DnD, encoding, file chooser).
  - Accessibility labels/actions and inspector/debug UI.
  - Print stack dialogs/options and command-line tool help/errors.
- Acts as the locale contract between C source `msgid`s and user-visible text.

**Risks**
- Many `fuzzy` and some empty `msgstr` entries can surface mixed-language UI.
- Format-string safety risk if `%` placeholders diverge from source (`%s/%d/%u/%p`, plural forms).
- Context-sensitive keys (`msgctxt`) must remain semantically aligned; wrong context can mislabel controls.
- Large file scope increases merge-conflict/churn risk when upstream POT updates.

**Study notes**
- Prioritize review of newly added technical strings (e.g., `GDK_DISABLE`, CICP/color-state, inspector/tooling additions).
- Validate all `c-format` entries with automated checks (`msgfmt --check-format`).
- Audit consistency for key UX domains: accessibility roles, file chooser actions, print options, keyboard labels.
- Treat `#~` obsolete blocks as reference only; avoid reintroducing deprecated phrasing unless source returns.

