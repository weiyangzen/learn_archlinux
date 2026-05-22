# Research: sources/arch-packaging/pacman/lib/libalpm/po/gl.po

## Purpose
Galician (`gl`) translation catalog for `libalpm` backend messaging, covering package operations and system-level diagnostics.

## Important symbols/config
- File type: gettext PO text catalog (UTF-8), 35,078 bytes, 1,260 lines.
- Header highlights:
  - `Language: gl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Status (`msgfmt --statistics`): 204 translated, 0 fuzzy, 30 untranslated.
- Parse counts: 235 `msgid`, 0 `msgid_plural`, 0 obsolete.
- Uses stylistic punctuation/quoting in many translated diagnostics (readability-oriented localization style).

## Dependencies
- Runtime gettext resolution via locale and translation domain.
- Message key dependency across core `libalpm` modules (`add/be_*/db/deps/dload/error/hook/remove/sandbox/signing/sync/trans/util`).

## Integration role
High-completeness locale pack for Galician output in pacman/libalpm workflows; likely one of the better-maintained non-English catalogs in this subset.

## Risks
- Same modern gap pattern as `fr.po`: untranslated entries include Landlock/seccomp and download-user temporary-directory management strings.
- 30 untranslated messages still create mixed-language logs during edge-case failures.
- Metadata recency fields are old and not a reliable maintenance signal.

## Study notes
- Use `fr`/`gl` parity checks for maintaining high coverage consistency.
- Prioritize completion of sandbox and constrained-download diagnostics to keep security-related output fully localized.
- Continue strict placeholder checks for all `c-format` entries.
