# Research: sources/arch-packaging/pacman/lib/libalpm/po/sl.po

## Purpose
Slovenian gettext catalog for `libalpm` status/error strings used by pacman's package transaction engine.

## Important Symbols And Config
- Metadata header: `Language: sl`, UTF-8, `Plural-Forms: nplurals=4` with Slovenian `%100`-based rule.
- Internationalization domain is `libalpm`; extraction uses `_`/`_n` with `c-format` flags.
- Full-file metrics: `235` entries, `234` `c-format`, `71` untranslated, `2` fuzzy.
- Fuzzy msgids: `could not move %s into %s (%s)\n`, `failed to initialize download`.

## Dependencies
- GNU gettext build/runtime flow and `libalpm.pot` updates.
- Message origins from `po/POTFILES.in` across libalpm C modules.
- `sl` locale inclusion in `po/LINGUAS`.

## Integration Role
Acts as Slovenian localization data for libalpm-generated terminal output; integrated into gettext catalogs resolved at runtime by locale.

## Risks
- Highest uncovered set in this group (`71` untranslated), especially download/sandbox/internal-key errors.
- Fuzzy entries are not final-quality translations.
- Stale revision metadata (`PO-Revision-Date` 2010) can obscure actual freshness.

## Study Notes
- `error.c` is the primary translation driver (56 refs), followed by util/hook/signing/add/dload/sync paths.
- Non-empty translated strings preserve `c-format` placeholder counts.
- Untranslated set includes both fatal and warning-level operational messages, which can fragment UX language consistency.
