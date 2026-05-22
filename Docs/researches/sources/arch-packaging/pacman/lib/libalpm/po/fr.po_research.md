# Research: sources/arch-packaging/pacman/lib/libalpm/po/fr.po

## Purpose
French (`fr`) gettext catalog for `libalpm`, delivering localized pacman backend status and error messages.

## Important symbols/config
- File type: gettext PO text catalog (UTF-8), 36,235 bytes, 1,263 lines.
- Header highlights:
  - `Language: fr`
  - `Plural-Forms: nplurals=3; plural=(n == 0 || n == 1) ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
- Status (`msgfmt --statistics`): 204 translated, 0 fuzzy, 30 untranslated.
- Parse counts: 235 `msgid`, 0 `msgid_plural`, 0 obsolete.
- Highest completion among this group, with no fuzzy debt.

## Dependencies
- gettext/libintl runtime translation resolution.
- Full linkage to `libalpm` emitters across add/sync/db/deps/dload/hook/sandbox/util and related modules.

## Integration role
Primary high-coverage localization for French users; generally mature and stable. Handles most transactional and filesystem diagnostics with localized text.

## Risks
- Remaining untranslated entries cluster in newer security and sandbox areas (Landlock/seccomp messages) plus tail download-user temporary-directory diagnostics.
- One entry (`unable to write to pipe (%s)`) includes an extra blank line in `msgstr`; valid but may produce unintended output spacing.
- `Last-Translator`/`PO-Revision-Date` metadata is historically stale relative to translator comment history.

## Study notes
- Finish untranslated modern sandbox/download messages to remove mixed-language output in critical failure paths.
- Normalize formatting for entries with accidental blank lines.
- Preserve complex French plural rule exactly if future pluralized msgids are introduced.
