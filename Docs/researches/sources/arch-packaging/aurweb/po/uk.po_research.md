# Research: sources/arch-packaging/aurweb/po/uk.po

## Purpose
Ukrainian (`uk`) GNU gettext catalog for `aurweb`, supplying localized strings across AUR web UI, package lifecycle actions, account/permissions interfaces, and automation notifications.

## Important Symbols/Config
- Header config:
  - `Project-Id-Version: aurweb`
  - `Language: uk`
  - `Plural-Forms: nplurals=4; ...` (complex Slavic plural rule)
  - `Report-Msgid-Bugs-To` points to Arch Linux GitLab issue tracker.
- Uses standard PO constructs: `msgid/msgstr`, plural variants (`msgstr[0..]`), source refs, and format flags.
- Full-file metrics:
  - `526` translatable entries (excluding header)
  - `5` pluralized entries
  - `66` `php-format` entries
  - `27` untranslated entries
  - `0` fuzzy flags

## Dependencies
- Consumed by gettext calls in `aurweb` runtime.
- Source references cover both architecture layers:
  - Legacy PHP pages/libs (`html/`, `lib/`, `template/`)
  - Newer template/router/notification paths (`templates/partials/`, `aurweb/routers/accounts.py`, `scripts/notify.py`)

## Integration Role
Serves Ukrainian localization across major AUR product flows: account editing, package requests, maintainer moderation operations, proposal/voting UI, and notification messaging. Shared reference profile with other locales indicates catalog parity at key level.

## Risks
- `27` untranslated keys create mixed Ukrainian/English UX, especially around Package Maintainer role language and certain newer partial templates.
- Untranslated formatted strings include `php-format` and brace-format keys, which are high-visibility in request explanations and reminder subjects.
- The catalog references both legacy and migrated endpoints; during platform evolution, untranslated additions are likely to accumulate in newer templates first.
- `POT-Creation-Date` from `2020-01-31` indicates potential lag versus current upstream messages.

## Study Notes
- Plural-rule complexity (`nplurals=4`) is correctly declared, reducing grammatical risk for counted strings where translations exist.
- Untranslated set is materially aligned with Turkish file, suggesting synchronized gaps from shared upstream key additions.
