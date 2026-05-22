# Research: sources/arch-packaging/pacman/lib/libalpm/po/sr@latin.po

## Purpose
Serbian Latin-script gettext catalog (`sr@latin`) for `libalpm` diagnostics, parallel to `sr.po` but targeting Latin orthography.

## Important Symbols And Config
- Header: `Language: sr@latin`, UTF-8, `Plural-Forms: nplurals=3` (same rule family as `sr`).
- Domain/build wiring: `libalpm` gettext catalog through GNU/meson i18n.
- Full-file metrics: `235` entries, `234` `c-format`, `45` untranslated, `0` fuzzy.

## Dependencies
- Same gettext and POT dependencies as other locale catalogs in `lib/libalpm/po`.
- Source keys from `po/POTFILES.in` and locale enablement via `LINGUAS` (`sr@latin` present).
- Functional coupling with `sr.po` for script-variant maintenance parity.

## Integration Role
Enables Latin-script Serbian output for libalpm messages, allowing script-specific localization without changing underlying message keys.

## Risks
- `45` untranslated messages create partial fallback to English.
- Script-variant drift risk: `sr` and `sr@latin` must stay synchronized semantically even when coverage differs in future updates.
- Header revision date is stale versus POT creation date.

## Study Notes
- Current coverage and fuzzy count are effectively mirrored with `sr.po`.
- Non-empty `c-format` translations preserve placeholder counts.
- High-impact untranslated examples include unknown-key, download, and sandbox transition diagnostics.
