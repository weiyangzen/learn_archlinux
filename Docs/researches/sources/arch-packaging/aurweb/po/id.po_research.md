# Research: sources/arch-packaging/aurweb/po/id.po

## Purpose
Indonesian (`id`) GNU gettext catalog for aurweb. It provides Indonesian localization coverage for shared aurweb strings across package browsing, account management, and request/maintenance flows.

## Important Symbols And Config
- PO header:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Language: id`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translator metadata is present (`Last-Translator: se7entime ..., 2016`).
- Contains `#, php-format` entries requiring strict placeholder preservation (`%s`, `%d`).
- Uses standard singular/plural gettext forms with one plural bucket for Indonesian grammar rule.

## Dependencies
- Runtime dependency on gettext loaders in aurweb.
- Source linkage spans both older PHP and newer Python/Jinja references embedded as extractor comments.
- Parses successfully with gettext compiler checks (no hard format errors).

## Integration Role
Acts as the generic Indonesian locale file (`id`) likely preferred for Indonesian users where region-specific locale is not required. Provides a base localization layer distinct from `id_ID`.

## Risks
- Very low completion: most catalog entries are empty and will fall back to English.
- Staleness signal: translation activity appears old versus current POT date and newer templates.
- Format-bearing strings are mostly untranslated, which is safe at runtime fallback level but weak for localized UX coverage.
- Locale split risk: coexistence with `id_ID.po` can create maintenance duplication and divergence.

## Study Notes
- Size/shape: 2371 lines, ASCII gettext catalog.
- Catalog scale: 526 messages total (`msgfmt --statistics`: 36 translated, 490 untranslated).
- Structural scan: 5 plural groups, 0 fuzzy entries, no obsolete blocks.
- Compared to `id_ID.po`, this file is the only Indonesian variant with non-trivial completed translations.
