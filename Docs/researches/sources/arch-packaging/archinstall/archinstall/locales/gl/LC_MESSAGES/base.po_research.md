# Research: sources/arch-packaging/archinstall/archinstall/locales/gl/LC_MESSAGES/base.po

## Purpose
Galician gettext source catalog for Archinstall’s `base` message domain. It defines translatable UI/CLI strings used across installer prompts, validation, and workflow narration.

## Important Symbols / Config
- Header fields observed:
  - `Language: gl`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.8`
  - `Last-Translator: gaelgnz <gaelgnz06@gmail.comm>`
- Structural stats from file scan:
  - 2,251 lines; 64,871 bytes.
  - `msgid=668`, `msgstr=668`.
  - `fuzzy=54`.
  - `empty msgstr=70` (includes untranslated entries).
  - `obsolete msgid entries=6` (`#~`).
- `msgfmt --statistics` result: `571 translated`, `54 fuzzy`, `42 untranslated`.
- Uses Python brace-format placeholders in multiple entries (for example `{}`, `{max_downloads}`), requiring placeholder parity with source strings.

## Dependencies
- Upstream source strings from Archinstall Python code paths (interactive installer menus, partitioning, mirror/package configuration, auth/security prompts).
- Build toolchain: gettext utilities (`msgfmt`) to compile into `base.mo`.
- Runtime dependency on gettext domain loading via locale path.

## Integration Role
Primary localization source for Galician user experience in Archinstall. It covers broad installer surfaces: bootloader selection, filesystem/partitioning, LUKS/LVM settings, networking, mirrors/repositories, profile/desktop selection, credential handling, Wi-Fi, and post-install actions.

## Risks
- Translation quality consistency risk: many strings mix Galician/Spanish forms and contain orthographic inconsistencies; may reduce UX clarity.
- Functional risk from fuzzy/untranslated entries: English fallbacks likely appear in some paths.
- Placeholder integrity risk: mistranslated or missing format placeholders can break formatting at runtime.
- Data hygiene risk: translator email appears malformed (`.comm`), suggesting metadata curation issues.
- Potential regression surface: duplicate/near-duplicate messages and evolving prompt variants (legacy + new UI wording) increase maintenance burden.

## Study Notes
- Catalog includes modernized installer features (HSM/FIDO2, UKI, custom repositories/servers, removable bootloader install, U2F setup), indicating active upstream evolution.
- Presence of many `#, fuzzy` tags and empty `msgstr` entries suggests this locale is partially complete and should be prioritized for review before release-quality localization claims.
- Obsolete entries are retained for history/context but should be pruned periodically to reduce translator noise.
