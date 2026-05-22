# Research: sources/arch-packaging/aurweb/po/fr.po

## Purpose
French (`fr`) GNU gettext catalog for `aurweb`, providing high-coverage localization for UI text, workflow messaging, moderation/admin actions, and operational notifications.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Language: fr`
  - `Plural-Forms: nplurals=3; plural=(n == 0 || n == 1) ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
  - `Last-Translator: Antoine Lubineau <antoine@lubignon.info>, 2012-2016,2023`
- Catalog structure: 527 entries including header, 526 translatable units.
- Completion snapshot: 494 translated, 32 untranslated (~93.9% complete).
- Format-sensitive strings: 66 `php-format` entries; 5 pluralized entries.

## Dependencies
- Bound to `aurweb` gettext pipeline and extraction comments from:
  - legacy PHP entry points (`html/*`, `lib/*`)
  - template layer (`template/*`, `templates/*`)
  - Python services (`aurweb/routers/*`, `aurweb/scripts/*`, `aurweb/asgi.py`)

## Integration Role
Primary mature non-English locale with broad coverage across both legacy and modernized code paths. It likely functions as a reference quality locale for translators and release validation.

## Risks
- Remaining 32 untranslated strings are concentrated near newer features/errors, creating localized UX gaps in edge/admin flows.
- Complex French plural rule (`nplurals=3`) increases risk for incorrect plural branch usage if app plural calls are inconsistent.
- `php-format` placeholders must stay exact to avoid runtime formatting issues.
- One extractor comment typo (`templaets/...`) is present here as well; low runtime impact but indicates tooling debt.

## Study Notes
- UTF-8 file with active translator history and multi-year contributor set in comments.
- No `fuzzy` or obsolete units detected, suggesting deliberate acceptance state.
- High translation density makes this file suitable for terminology consistency checks when filling gaps in other locales.
