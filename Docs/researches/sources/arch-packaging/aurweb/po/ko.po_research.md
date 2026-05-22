# Research: sources/arch-packaging/aurweb/po/ko.po

## Purpose
Korean (`ko`) GNU gettext catalog template instance for `aurweb`. In current state it functions effectively as an untranslated skeleton aligned to the project POT.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Language: ko`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `Last-Translator: FULL NAME <EMAIL@ADDRESS>` (placeholder, not finalized)
- Catalog scale: 526 translatable entries (+ 1 header), 5 pluralized messages, 66 `php-format` messages.
- Coverage snapshot: 526/526 untranslated, no `fuzzy`, no obsolete entries.

## Dependencies
- Same extraction/deployment chain as all aurweb locales (gettext over PHP templates/libs and Python routers/scripts).
- Placeholder-bearing strings are currently empty on the target side, so runtime behavior depends on fallback locale handling in aurweb rather than Korean translations.

## Integration Role
Present as locale scaffolding only; does not currently provide user-facing Korean content. Operationally this file supports future localization work and keeps locale registration possible.

## Risks
- Full untranslated state means Korean users will see fallback language throughout application surfaces.
- 71 placeholder mismatches are a direct consequence of empty `msgstr` on format-bearing strings; if partial translations begin, strict format validation becomes critical.
- Placeholder translator metadata (`FULL NAME <EMAIL@ADDRESS>`) indicates onboarding incomplete and weak provenance for ownership/review.

## Study Notes
- File size and structure: 50,396 bytes, 2,369 lines, UTF-8 text.
- Reference density points to the same core modules as other locales (`lib/pkgbasefuncs.inc.php`, account edit/search templates, home/help pages), so initial translation prioritization can mirror high-traffic UX areas.
- Good candidate for phased rollout: start with authentication, package actions, and request workflow strings before long-form help text.
