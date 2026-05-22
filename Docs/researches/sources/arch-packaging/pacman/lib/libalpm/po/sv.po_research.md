# Research: sources/arch-packaging/pacman/lib/libalpm/po/sv.po

## Purpose
Swedish gettext catalog for `libalpm` operational text and error reporting in pacman backend flows.

## Important Symbols And Config
- Header metadata: `Language: sv`, UTF-8, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Catalog domain/config follows shared `libalpm` gettext settings in `Makevars` and `meson.build`.
- Full-file metrics: `235` entries, `234` `c-format`, `0` untranslated, `0` fuzzy.

## Dependencies
- gettext toolchain and `libalpm.pot` source synchronization.
- Message origins from `po/POTFILES.in` (`error.c`, `util.c`, `hook.c`, `signing.c`, etc.).
- Enabled in `po/LINGUAS`.

## Integration Role
Represents the most complete locale in this manifest slice; Swedish users can receive fully localized libalpm output without English fallback.

## Risks
- No direct coverage risk observed in this file snapshot.
- Process risk remains: header `PO-Revision-Date` is static (`2010-11-29`) and not useful as freshness telemetry.

## Study Notes
- Placeholder checks show zero non-empty `c-format` mismatches.
- Reference distribution matches other locale files, indicating template parity and healthy synchronization.
- Suitable as a benchmark locale for QA comparison against partially translated catalogs.
