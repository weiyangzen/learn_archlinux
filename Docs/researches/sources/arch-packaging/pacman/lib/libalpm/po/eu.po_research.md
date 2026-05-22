# Research: sources/arch-packaging/pacman/lib/libalpm/po/eu.po

## Purpose
Basque (`eu`) GNU gettext catalog for `libalpm` user-facing messages (transaction logs, errors, warnings, hook/sandbox/download diagnostics) used by pacman’s backend library.

## Important symbols/config
- File type: gettext PO text catalog, 32,214 bytes, 1,242 lines.
- Header fields:
  - `Language: eu`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Message structure markers in active use:
  - `#: ...` source references into `lib/libalpm/*.c`
  - `#, c-format` for printf-style placeholder safety
  - `#, fuzzy` review-needed translations
- Quantitative status (`msgfmt --statistics`): 157 translated, 4 fuzzy, 73 untranslated.
- Parse-level counts: 235 `msgid` entries (includes header), 0 `msgid_plural`, 0 obsolete entries.

## Dependencies
- Consumed by gettext/libintl during runtime localization.
- Coupled to string literals in these modules: `add.c`, `be_local.c`, `be_package.c`, `be_sync.c`, `db.c`, `deps.c`, `diskspace.c`, `dload.c`, `error.c`, `handle.c`, `hook.c`, `package.c`, `remove.c`, `sandbox_fs.c`, `sandbox_syscalls.c`, `signing.c`, `sync.c`, `trans.c`, `util.c`.

## Integration role
Provides Basque translations for the full libalpm surface, including newer security/sandbox and download-user lifecycle messages at the tail of `util.c`. It directly affects localized pacman output when locale resolves to Basque.

## Risks
- Coverage gap: 73 untranslated entries leave frequent fallback to English.
- 4 fuzzy entries include operational errors (unknown install reason, download init/path movement), so phrasing may be semantically stale.
- Newer download-user/sandbox directory ownership messages near file end are untranslated, weakening consistency for security-related troubleshooting.
- `PO-Revision-Date` remains old (`2010-11-29`), suggesting metadata staleness despite later edits.

## Study notes
- Prioritize untranslated diagnostics in `hook.c`, `sandbox_*`, and tail `util.c` paths.
- Clear fuzzy flags after targeted review with placeholder validation.
- Keep `%s/%d/%o/%u` placeholder parity strict for all `c-format` entries.
