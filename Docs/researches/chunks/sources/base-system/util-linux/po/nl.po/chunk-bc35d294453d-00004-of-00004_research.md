## `sources/base-system/util-linux/po/nl.po` (chunk `00004/00004`)

### Purpose
Dutch (`nl`) gettext catalog for `util-linux`, mapping English UI/error/help strings (`msgid`) to Dutch (`msgstr`) for many terminal/text utilities.

### Important symbols/configuration in this chunk
- `#: <source>:<line>` links each string to C source call sites (e.g., `term-utils/wall.c`, `text-utils/column.c`, `text-utils/more.c`, `text-utils/pg.c`).
- Flags:
  - `#, c-format` means printf-style placeholders must stay compatible.
  - `#, fuzzy` marks uncertain/outdated translations needing review.
  - `msgid_plural` / `msgstr[0..]` handles plural forms.
- Translation states present here:
  - Normal translated entries.
  - Empty `msgstr ""` entries (untranslated).
  - Obsolete history entries prefixed with `#~` (very large tail in this chunk).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime `gettext` lookup.
- `util-linux` binaries that emit these strings (`wall`, `write`, `bits`, `column`, `hexdump`, `more`, `pg`, `ul`, etc.).

### Integration role
- This file is part of i18n packaging; compiled into Dutch message catalogs and loaded when locale is Dutch.
- It does not change program logic, but directly affects CLI UX, diagnostics clarity, and option/help discoverability.

### Risks observed
- `fuzzy` entries may be semantically stale after upstream option/help text changes.
- Empty `msgstr` entries cause English fallback/inconsistent language experience.
- `c-format` entries risk runtime formatting issues if placeholders diverge.
- Large `#~` obsolete block increases maintenance noise and can hide active drift.
- A few translations look suspicious linguistically (example: “alle invoerbestandsargumenten zijn patat”), worth QA review.

### Study notes
- Prioritize review of active `fuzzy` + empty `msgstr` entries first.
- Run format checks (`msgfmt --check-format`) to catch placeholder mismatches.
- For option-heavy tools (`column`, `more`, `pg`), diff against current source/help output to confirm translation freshness.
- Treat `#~` entries as historical reference only; do not assume they reflect current behavior.
