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
