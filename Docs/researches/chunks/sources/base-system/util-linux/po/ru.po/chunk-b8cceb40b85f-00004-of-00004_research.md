## CHUNK Notes: `sources/base-system/util-linux/po/ru.po` (chunk `00004/00004`)

### Purpose
This chunk is the tail of the Russian gettext catalog for `util-linux`. It localizes CLI help, runtime errors, and status messages for many terminal/text utilities (`agetty`, `script*`, `setterm`, `wall`, `write`, `column`, `more`, `pg`, etc.), plus some `zramctl` messages.

### Important symbols / configuration in this chunk
- `msgid` / `msgstr`: source English string to Russian translation mapping.
- `#, fuzzy`: translation is marked uncertain/outdated and needs review.
- `#: path:line`: source code references to C files (integration traceability).
- `msgid_plural` + `msgstr[0..2]`: Russian plural-form variants are present (e.g., `"%d user"`).
- `#~` obsolete entries: old/removed strings retained for translator history, not active at runtime.
- Many `msgstr ""` entries remain untranslated in this section.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) for extraction/merge/compile.
- Runtime locale loading by libc/gettext (`LANG/LC_MESSAGES=ru_*`).
- Tight coupling to format strings in upstream C sources (e.g., `%s`, `%d`, `%m`, `%ju`, `%<PRIu64>`).

### Integration role
- Provides Russian UX for util-linux commands and errors.
- Covers option/help text heavily, so it affects discoverability and command usability.
- Source references show wide cross-component coverage, especially `term-utils/*` and `text-utils/*`.
- As final chunk, it also includes legacy/removed translations (`#~`) indicating ongoing upstream churn.

### Risks
- `fuzzy` entries may ship as low-quality/stale translations or fall back to English.
- Empty `msgstr` values create mixed-language output in Russian locale.
- Format-string mismatch risk in translated messages (critical for `%` placeholders).
- Obsolete strings can add maintenance noise and hide true translation debt.
- CLI option help drift: if English changed and Russian wasn’t fully updated, flags/descriptions may be misleading.

### Study notes
- Prioritize review of `fuzzy` + empty `msgstr` entries in high-traffic tools (`agetty`, `script`, `setterm`, `column`, `more`).
- Validate with `msgfmt --check --check-format` to catch placeholder/plural issues.
- Compare source line refs against current C files to identify stale mappings after upstream updates.
- If this repo tracks packaging quality, track untranslated ratio and fuzzy ratio as release gates.
