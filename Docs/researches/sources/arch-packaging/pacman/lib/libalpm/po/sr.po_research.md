# Research: sources/arch-packaging/pacman/lib/libalpm/po/sr.po

## Purpose
Serbian (Cyrillic locale code `sr`) gettext catalog for `libalpm` messages emitted during package database, transaction, hook, signature, and download workflows.

## Important Symbols And Config
- Header config: `Language: sr`, UTF-8, `Plural-Forms: nplurals=3` (South Slavic rule expression).
- Build domain is `libalpm`; gettext extraction marks nearly all entries as `c-format`.
- Full-file metrics: `235` entries, `234` `c-format`, `45` untranslated, `0` fuzzy.

## Dependencies
- Gettext infrastructure (`po/Makevars`, Meson `i18n.gettext`) and `libalpm.pot` sync.
- Upstream translatable strings from `po/POTFILES.in` modules (especially `error.c`, `util.c`, `hook.c`, `signing.c`).
- Locale registration in `po/LINGUAS` (`sr`).

## Integration Role
Provides Serbian-script localization payload used at runtime when libalpm resolves messages through gettext under Serbian locale settings.

## Risks
- Medium untranslated backlog (`45`) concentrated around download/bootstrap and low-level key/metadata errors.
- No fuzzy markers, but untranslated entries still produce mixed Serbian/English output.
- Header revision timestamp is old relative to current POT generation date, indicating process metadata is not maintained.

## Study Notes
- Coverage is materially better than `ru/sk/sl`, worse than `sv`.
- No non-empty `c-format` placeholder mismatches detected.
- Same source-reference distribution as sibling locales, implying consistent template alignment.
