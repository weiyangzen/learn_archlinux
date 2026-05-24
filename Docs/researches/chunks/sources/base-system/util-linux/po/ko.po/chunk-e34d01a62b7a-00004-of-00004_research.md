## CHUNK Note: `sources/base-system/util-linux/po/ko.po` (bytes `786432-862434`)

### Purpose
Korean localization catalog (`.po`) for `util-linux` user-facing strings, especially terminal/text utilities (`script`, `scriptlive`, `scriptreplay`, `setterm`, `wall`, `write`, `column`, `hexdump`, `more`, `pg`, `ul`, etc.).

### Important symbols / configuration
- `msgid` / `msgstr`: source English string and Korean translation.
- `#:` references map strings to C sources (e.g., `term-utils/script.c:...`), helping trace behavior to code.
- `#, c-format`: format-string contract; placeholders like `%s`, `%d`, `%<PRIu64>` must stay intact.
- Plural handling appears (`msgid_plural`, `msgstr[0]`) for count-sensitive UI.
- Obsolete entries prefixed by `#~` are retained history, not active runtime strings.

### Dependencies
- GNU gettext pipeline (`xgettext/msgfmt`) and `util-linux` i18n hooks in C sources.
- Runtime locale selection via `LANG/LC_MESSAGES` controls whether this catalog is used.

### Integration role
Provides localized help text, errors, prompts, and interactive UI messages across many binaries. This chunk is heavily CLI-option/help focused, so it directly affects usability and correctness of command guidance for Korean users.

### Risks observed in this chunk
- Visible translation corruption/inconsistency in at least one entry:  
  `option --command ... cannot be combined` has mixed/broken Korean+English text (`...구분할 ㅅcannot be combined`).
- Terminology inconsistency (e.g., “형식스크립트/타입스크립트”, “정숙 실행”, mixed literal styles) may reduce clarity.
- Format-string safety risk if any `%` token/count/order diverges in translated strings.
- Some translations are awkward or semantically off for technical actions, which can mislead option usage.

### Study notes
- Prioritize QA on:
  1. `#, c-format` entries (placeholder integrity),
  2. interactive tools (`more`, `pg`, `script*`) where prompt wording affects behavior,
  3. corrupted/mixed-language lines.
- Obsolete `#~` blocks are useful for historical context but should not be treated as active coverage.
