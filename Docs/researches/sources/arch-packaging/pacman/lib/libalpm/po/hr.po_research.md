# Research: sources/arch-packaging/pacman/lib/libalpm/po/hr.po

## Purpose
Croatian (`hr`) gettext catalog for `libalpm` backend events and diagnostics in pacman.

## Important symbols/config
- File type: gettext PO text catalog (UTF-8), 32,178 bytes, 1,256 lines.
- Header highlights:
  - `Language: hr`
  - `Plural-Forms: nplurals=3; plural=n%10==1 && n%100!=11 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2;`
- Status (`msgfmt --statistics`): 164 translated, 2 fuzzy, 68 untranslated.
- Parse counts: 235 `msgid`, 0 `msgid_plural`, 0 obsolete.
- Fuzzy entries include download initialization and move-file diagnostics.

## Dependencies
- Runtime gettext/libintl localization path.
- Source references span all key libalpm subsystems (DB, dependency resolution, downloads, hooks, sandboxing, transaction orchestration, utility helpers).

## Integration role
Mid-coverage Croatian localization that supports many common paths but falls back to English in numerous newer and lower-frequency error conditions.

## Risks
- 68 untranslated entries plus 2 fuzzy entries create substantial mixed-language behavior.
- Critical untranslated items include hook parsing errors and download-user temporary-directory ownership/creation failures.
- Formatting anomaly: translation for `could not extract %s (%s)` includes extra blank lines, which may add noisy log spacing.

## Study notes
- Prioritize completion of untranslated `hook.c`, `sandbox_*`, and tail `util.c` entries.
- Remove extra newline artifacts in multiline `msgstr` values.
- Resolve fuzzy flags and run `msgfmt -c` after each translation batch.
