# Research: sources/arch-packaging/aurweb/po/et.po

## Purpose
Estonian (`et`) gettext catalog scaffold for aurweb. It currently behaves as a template-like locale file with untranslated strings.

## Important Symbols/Config
- Header metadata:
  - `Language: et`
  - `Last-Translator: FULL NAME <EMAIL@ADDRESS>` (placeholder metadata not yet curated)
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Catalog shape:
  - `527` `msgid`, `5` plural groups.
  - `66` `php-format` flagged strings.
  - `0` fuzzy and `0` obsolete entries.
- Completion snapshot: `0 translated`, `526 untranslated`.
- File encoding/type: ASCII gettext text (unlike UTF-8 localized siblings), consistent with all-empty `msgstr` content.

## Dependencies
- gettext toolchain and aurweb locale discovery.
- Future translation workflow (likely Transifex-backed, per header links) to become usable in production.

## Integration Role
Defines the Estonian locale key and source string mapping but provides no effective localization. Runtime behavior is effectively English fallback for all user-facing text.

## Risks
- Users selecting Estonian receive no translated UI, which may be mistaken for a localization defect rather than incomplete language support.
- Placeholder-bearing strings are untested in target language because no translations exist.
- Stale translator metadata suggests this locale may be unowned.

## Study Notes
- This is a good candidate for either active onboarding of translators or temporary disablement from exposed language lists if partial locales are undesired.
- Despite zero translations, structural parity with other `.po` files is intact, so bootstrapping work is straightforward.
