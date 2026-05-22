# Research: sources/arch-packaging/archinstall/archinstall/locales/languages.json

## Purpose
Language registry for Archinstall locale selection. Maps language abbreviations to display names and optional per-language metadata used by locale UX and compatibility handling.

## Important Symbols / Config
- JSON array with 186 language objects (`"abbr"` count).
- Core keys:
  - `abbr`: language code / locale folder key.
  - `lang`: English display name.
- Optional keys:
  - `translated_lang` (26 entries): native-script label for menus.
  - `external_dep` (1 entry, Korean): indicates extra dependency considerations.
  - `console_font` (1 entry, Ukrainian): explicit font hint (`UniCyr_8x16`).
- Includes both base ISO-like codes (`de`, `fr`) and region/script variants (`pt_BR`, `zh-CN`, `zh-TW`).

## Dependencies
- Referenced by locale setup logic and by contributor documentation (`locales/README.md`) to choose valid abbreviations.
- Should align with existing translation directory names under `locales/`.

## Integration Role
Acts as the authoritative metadata source for presenting and selecting languages, including user-facing native names and environment-specific rendering/workaround hints.

## Risks
- Drift risk between JSON entries and actual `locales/<abbr>/LC_MESSAGES` directories.
- Incomplete optional metadata for non-Latin scripts can degrade console experience.
- Mixed naming conventions (`pt_BR` with underscore vs hyphenated variants like `zh-CN`) require careful normalization in consuming code.

## Study Notes
- The list is broader than currently translated locales; availability in selector and translation completeness are separate concerns.
- `external_dep`/`console_font` flags suggest locale UX integrates environment capability checks, not just string mapping.
