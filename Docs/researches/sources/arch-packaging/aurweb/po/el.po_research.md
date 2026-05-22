# Research: sources/arch-packaging/aurweb/po/el.po

## Purpose
Greek (`el`) GNU gettext catalog for aurweb UI/API strings. It localizes user-visible text from legacy PHP pages (`html/`, `lib/`, `template/`) and newer Python/FastAPI/Jinja paths (`aurweb/`, `templates/`).

## Important Symbols/Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Language: el`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Catalog shape:
  - `527` `msgid` entries total, with `5` plural blocks (`msgid_plural`).
  - `66` `#, php-format` entries (runtime placeholder-sensitive translations).
  - `0` fuzzy and `0` obsolete entries.
- Completion snapshot (`msgfmt --statistics`): `272 translated`, `254 untranslated`.

## Dependencies
- GNU gettext toolchain (`msgfmt`, `msgmerge`) for compile/validation.
- aurweb i18n loading path that maps locale `el` to this catalog.
- Correct PHP-style placeholder handling (`%s`, `%d`) for `php-format` messages.

## Integration Role
Provides partial Greek localization across account management, package workflows, requests, notifications, and error pages. Untranslated entries fall back to source English at runtime.

## Risks
- Coverage gap is significant (about half untranslated), so Greek UX is mixed-language.
- Placeholder-bearing untranslated strings in newer `aurweb/` and `templates/` sections can remain English in critical paths.
- Reference comments include both `template/` and `templates/` plus one `templaets/...` typo path, indicating source-history drift that can complicate maintenance audits.

## Study Notes
- This file appears maintained but lagging behind current string growth; tail entries from newer Python/Jinja modules are largely untranslated.
- No fuzzy entries means pending work is mostly true missing translations, not unresolved merge conflicts.
