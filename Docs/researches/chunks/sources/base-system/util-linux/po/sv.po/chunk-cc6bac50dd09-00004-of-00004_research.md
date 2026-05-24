### `sources/base-system/util-linux/po/sv.po` (chunk `00004/00004`)

**Purpose**
- Swedish gettext catalog entries for `util-linux`, covering user-facing CLI help/error text for `term-utils/*` and `text-utils/*` (e.g., `setterm`, `wall`, `write`, `column`, `hexdump`, `more`, `pg`, `ul`, etc.).
- This chunk is the tail of the PO file and includes active translations plus a large obsolete history block.

**Important symbols / configuration patterns**
- Standard PO fields: `msgid` (source English), `msgstr` (Swedish translation), source refs (`#: file:line`).
- Flags seen here:
  - `#, c-format` for printf-style placeholders (must preserve `%s`, `%d`, etc.).
  - `#, fuzzy` for uncertain/outdated translations needing review.
  - `msgid_plural` with `msgstr[0]`, `msgstr[1]` plural forms.
  - `#~` obsolete entries (kept for history, not active runtime strings).
- Some active entries remain untranslated (`msgstr ""`), e.g. certain newer `column` options.

**Dependencies**
- Depends on gettext/libintl PO->MO pipeline and runtime locale selection (`sv`).
- Tight coupling to upstream source strings referenced from C files; when source `msgid` changes, PO entries can become fuzzy/obsolete.

**Integration role**
- Feeds localized help, prompts, warnings, and errors across many util-linux binaries.
- Particularly important for command UX consistency in Swedish environments (CLI docs, argument errors, security-mode restrictions, terminal capability failures).

**Risks**
- Placeholder integrity risk in `c-format` entries if `%` tokens drift.
- `fuzzy` or empty `msgstr` can cause mixed-language output or incorrect wording.
- Option/help text formatting is whitespace/newline-sensitive; misalignment can reduce readability.
- Large obsolete section increases maintenance noise and can hide what is actually active.

**Study notes**
- Prioritize review of active `fuzzy` and empty translations in this chunk (`column`, `more`, `wall` examples appear).
- Validate `c-format` entries with automated msgfmt checks.
- Distinguish active vs obsolete blocks during audits; do not “fix” `#~` unless intentionally reviving entries.
- This chunk shows ongoing upstream churn: newer options/messages coexist with legacy retained text.
