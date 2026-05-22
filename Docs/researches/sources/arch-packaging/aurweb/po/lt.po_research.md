# Research: sources/arch-packaging/aurweb/po/lt.po

## Purpose
Lithuanian (`lt`) GNU gettext catalog for `aurweb`, currently serving as a not-yet-translated locale scaffold synchronized with upstream message keys.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Language: lt`
  - `Plural-Forms: nplurals=4; plural=(n % 10 == 1 && (n % 100 > 19 || n % 100 < 11) ? 0 : (n % 10 >= 2 && n % 10 <=9) && (n % 100 > 19 || n % 100 < 11) ? 1 : n % 1 != 0 ? 2: 3);`
  - `Last-Translator: FULL NAME <EMAIL@ADDRESS>` (placeholder)
- Catalog scale: 526 translatable entries (+ 1 header), 5 pluralized entries, 66 `php-format` entries.
- Coverage snapshot: 526 untranslated entries; no `fuzzy` and no obsolete records.

## Dependencies
- Wired into aurweb gettext usage for both legacy and newer code paths (`html/*`, `lib/*`, `template*/*`, `aurweb/routers/*`, `aurweb/scripts/*`).
- Strong dependency on correct plural-index handling due to Lithuanian’s 4-form plural rule.

## Integration Role
Currently an inactive translation target (catalog present, content absent). It preserves structural compatibility with the message catalog and can be activated once translated.

## Risks
- Zero translated content guarantees full fallback language behavior for Lithuanian locale users.
- 71 placeholder mismatches are expected with empty translations but represent high future risk if partially translated strings miss `%` tokens.
- Complex 4-form plural expression raises implementation/test burden once localization begins.

## Study Notes
- File size and structure: 50,733 bytes, 2,384 lines, UTF-8 text.
- Module reference distribution matches mature locales, making it straightforward to prioritize high-impact strings by shared reference hot spots.
- Placeholder translator identity indicates no established maintainer provenance yet.
