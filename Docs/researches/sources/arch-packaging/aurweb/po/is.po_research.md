# Research: sources/arch-packaging/aurweb/po/is.po

## Purpose
Icelandic (`is`) gettext catalog for aurweb strings across package UI, account operations, request handling, and system/error templates.

## Important Symbols And Config
- PO header:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Language: is`
  - `Plural-Forms: nplurals=2; plural=(n % 10 != 1 || n % 100 == 11);`
- Header retains template default translator field:
  - `Last-Translator: FULL NAME <EMAIL@ADDRESS>`.
- Contains plural and `php-format` messages requiring format-safe translations when populated.
- References include legacy and current aurweb paths (PHP + Python/Jinja).

## Dependencies
- Loaded by gettext layer in aurweb for Icelandic locale.
- Validated with gettext tooling; warning exists for default `Last-Translator` value but no syntax break.
- Coupled to extraction output from aurweb source tree locations listed in `#:` comments.

## Integration Role
Defines the Icelandic localization slot in the aurweb locale matrix. At present it serves mainly as a placeholder catalog, enabling locale plumbing but not end-user translated content.

## Risks
- No translated entries: full fallback to English for Icelandic users.
- Default translator metadata suggests no active maintainer.
- Complex Icelandic plural rule configured correctly in header, but untested in practice until translations exist.
- Continued source evolution increases untranslated backlog and onboarding cost for future translators.

## Study Notes
- Size/shape: 2374 lines, ASCII gettext catalog.
- Catalog scale: 526 messages total (`msgfmt --statistics`: 0 translated, 526 untranslated).
- Structural scan: 5 plural groups, 0 fuzzy entries, no obsolete entries.
- Similar maturity profile to `id_ID.po` (scaffold-level completeness).
