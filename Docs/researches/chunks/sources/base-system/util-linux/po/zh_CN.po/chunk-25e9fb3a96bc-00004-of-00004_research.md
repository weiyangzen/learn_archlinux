### CHUNK: `sources/base-system/util-linux/po/zh_CN.po` (bytes `786432-981237`)

- **Purpose**: This chunk is a Simplified Chinese gettext catalog segment for `util-linux`, translating CLI help, errors, prompts, and interactive pager text across tools like `write`, `bits`, `col*`, `column`, `hexdump`, `more`, `pg`, `rev`, and `ul`.

- **Important symbols/configuration**:
  - Uses standard PO fields: `msgid` (source), `msgstr` (translation), source refs like `#: text-utils/column.c:1026`.
  - Quality/state markers appear heavily: `#, fuzzy` (needs review), empty `msgstr ""` (untranslated), and `#~` (obsolete/removed strings kept as comments).
  - Format-sensitive strings include C placeholders (`%s`, `%02d`, `%zu`, `%d`) and plural pairs (`msgid`/`msgid_plural` + indexed `msgstr[0]`), which must remain placeholder-compatible.
  - Many entries are option/help lines for command flags; these are tightly coupled to exact CLI syntax.

- **Dependencies**:
  - GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and util-linux build i18n integration.
  - Runtime locale selection via standard locale environment (`LANG`/`LC_MESSAGES`) to load this catalog.
  - Tight coupling to upstream source strings in referenced `.c` files; source text drift causes fuzzy/obsolete churn.

- **Integration role**:
  - Provides Chinese UX consistency for interactive and non-interactive utilities.
  - Impacts usability and operator safety in help/error contexts (e.g., paging commands, parsing errors, permission/security-mode messages, column/table option guidance).

- **Risks observed in this chunk**:
  - Multiple untranslated/fuzzy entries in newer areas (`text-utils/bits.c`, parts of `column.c`, `more.c`) may cause mixed-language output.
  - Placeholder mismatch risk is high in fuzzy entries copied from unrelated prior strings (e.g., reused translations originally for different options).
  - Large `#~` obsolete tail suggests ongoing command-option evolution; stale translations can mislead maintainers during future merges if not pruned/reviewed.
  - Pager/help text is dense and command-specific; small translation inaccuracies can change operational meaning.

- **Study notes**:
  - Prioritize reviewing fuzzy/untranslated entries for `bits`, `column` JSON/table options, and `more` secure/help text.
  - Run format checks (`msgfmt --check-format`) to catch `%`-specifier mismatches early.
  - Treat `#~` as historical context only; active runtime strings are non-`#~` entries.
  - For this chunk specifically, focus on correctness of new option descriptions and tree/JSON/table terminology consistency.
