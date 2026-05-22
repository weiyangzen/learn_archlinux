# Research: sources/arch-packaging/aurweb/po/zh_TW.po

## Purpose
Traditional Chinese (`zh_TW`) GNU gettext catalog for `aurweb`. It is a fully translated locale file for the tracked POT snapshot.

## Important symbols/config
- Header:
  - `Language: zh_TW`
  - `Language-Team: Chinese (Taiwan)`
  - `Last-Translator: 黃柏諺 <s8321414@gmail.com>, 2020-2023`
  - `Plural-Forms: nplurals=1; plural=0;`
  - UTF-8 encoded text
- Catalog structure:
  - ~526 entries (plus header)
  - `#, php-format`: 66
  - `msgid_plural`: 5
  - `msgctxt`: none
  - Obsolete `#~`: none
- Coverage:
  - `msgfmt --statistics`: `526 translated messages` (complete for this catalog).

## Dependencies
- Gettext runtime in `aurweb` for locale resolution.
- Validation via gettext tools, especially format-checking on placeholder strings.
- Referenced by same 73-source-key surface as other locale files.

## Integration role
Provides complete Traditional Chinese translation coverage for frontend and server-originated user messages, including package lifecycle workflows and administrative paths.

## Risks
- Even with full coverage, POT drift can quickly create stale or missing keys if not regularly merged.
- `PO-Revision-Date` remains old in header despite active translators, which can reduce provenance clarity for automated auditing.
- Any incorrect placeholder mutation in future edits can break formatted runtime messages.

## Study notes
- This is currently the strongest Chinese locale in the set (complete translation status).
- Use it as a reference baseline when filling `zh_CN` or `zh` gaps, while preserving locale-specific terminology.
- Continue periodic `msgmerge` + `msgfmt --check-format` maintenance.
