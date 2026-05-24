# Research: sources/desktop/mutter/po/yo.po

Source group: `group-011618-74d4b57c3455`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/yo.po`

**Purpose**
- GNU gettext PO catalog for Yoruba (`Language: yo`) localization of Metacity-era strings used in Mutter/Metacity window-management components.
- Translates user-visible UI text, schema descriptions, keybinding labels, warnings, and error/debug messages.

**Important symbols / configuration**
- Standard PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language-Team`, UTF-8 charset.
- `msgid`/`msgstr` pairs map English source strings to Yoruba.
- `#, c-format` marks printf-style strings that must preserve format placeholders.
- `#, fuzzy` marks translations needing review.
- `#~` entries are obsolete/deprecated translations retained for history.
- Source references (`#:`) point to code/schema files (e.g., `src/core/*.c`, `src/ui/*.c`, `metacity.schemas.in.in.h`, `all-keybindings.h`).

**Dependencies**
- Gettext tooling and PO compilation pipeline (`msgfmt`/intltool-like flow).
- Runtime i18n loading by Metacity/Mutter components.
- String extraction templates from C sources, XML schema headers, and desktop metadata.

**Integration role**
- Provides Yoruba locale strings for:
  - Window manager menus/dialogs.
  - Keybinding/action descriptions.
  - Theme parser and configuration diagnostics.
  - Session, display, compositor, and workspace messages.
- Acts as a localization layer only; no behavioral logic, but directly affects UX clarity and supportability for Yoruba users.

**Risks**
- Multiple `fuzzy` and empty `msgstr` entries indicate partial/outdated coverage.
- Placeholder integrity risk in `c-format` strings (`%s`, `%d`, `%lu`, etc.) can cause runtime format issues if mismatched.
- Keyboard-token strings (`Shift`, `Ctrl`, `Alt`, `Super`) are intentionally untranslated per comments; accidental translation would harm accelerator display consistency.
- Very old metadata dates suggest drift from current source text and potential semantic mismatch.
- Large obsolete block (`#~`) can hide stale assumptions during maintenance.

**Study notes**
- Prioritize QA on `fuzzy` + empty translations and all `c-format` entries.
- Validate plural/number and workspace/keybinding terminology consistency across related strings.
- Cross-check with referenced source files for changed semantics (especially compositor/session/theme parser messages).
- Keep UTF-8 Yoruba diacritics normalization consistent to avoid display/search inconsistencies.

