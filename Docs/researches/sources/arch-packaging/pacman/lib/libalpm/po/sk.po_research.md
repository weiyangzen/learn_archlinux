# Research: sources/arch-packaging/pacman/lib/libalpm/po/sk.po

## Purpose
Slovak gettext catalog for `libalpm` operational and error messaging consumed by pacman's backend library.

## Important Symbols And Config
- Metadata: `Language: sk`, UTF-8, `Plural-Forms: nplurals=4` (Slovak rule expression in header).
- Gettext extraction flags for `_` and `_n` with `c-format` are defined in `po/Makevars` and mirrored in Meson.
- Full-file metrics: `235` entries total, `234` `c-format`, `64` untranslated, `2` fuzzy.
- Fuzzy msgids: `could not move %s into %s (%s)\n`, `failed to initialize download`.

## Dependencies
- `libalpm.pot` template and gettext toolchain.
- `po/POTFILES.in` source coverage (error, util, hook, signing, add/remove/sync/dload modules).
- Language activation from `po/LINGUAS` (`sk` listed).

## Integration Role
Supplies Slovak localized strings for libalpm diagnostics so pacman operations can present native-language messages when locale resolution selects Slovak.

## Risks
- `64` untranslated entries leave significant English fallback, including core download and metadata diagnostics.
- Fuzzy entries require translator confirmation.
- Header `PO-Revision-Date` remains `2010-11-29` while POT date is `2025-11-01`, implying metadata lag.

## Study Notes
- Dominant message sources: `error.c` (56 refs), then `util.c` and `hook.c`.
- Placeholder integrity check passed for non-empty `c-format` translations.
- `cannot allocate disk archive object` is currently untranslated, indicating basic-path coverage gap.
