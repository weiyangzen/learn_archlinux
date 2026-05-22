# Research: sources/arch-packaging/pacman/scripts/po/br.po

## Purpose
Breton (`br`) GNU gettext catalog for pacman scripts domain `pacman-scripts`.

## Important symbols/config
- Header metadata:
  - `Language: br`
  - `Plural-Forms: nplurals=5; ...` (complex five-form rule)
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
- Scope metrics (full-file scan):
  - 377 translatable entries (non-header `msgid`)
  - 319 translated, 58 untranslated (`msgfmt --statistics`)
  - 2 plural blocks; both currently untranslated across all 5 forms
  - 202 `sh-printf-format` entries
- Core referenced source files mirror other locales (`makepkg.sh.in`, `pacman-key.sh.in`, `repo-add.sh.in` most frequent).

## Dependencies
- GNU gettext runtime/build stack for catalog compilation and lookup.
- Source string extraction from scripts enumerated in `POTFILES.in`.
- Format validation (`msgfmt -c --check-format`) passes despite missing translations.

## Integration role
Supplies Breton CLI localization for pacman scripts, but with larger fallback-to-English surface than az_AZ/bg.

## Risks
- 58 untranslated messages plus untranslated plural blocks increase mixed-language behavior in output.
- Breton five-form plural logic raises maintenance complexity; plural entries must fill all indices (`msgstr[0..4]`) for complete UX.
- As with other locales, many placeholder-bearing strings require exact token preservation.

## Study notes
- Untranslated examples include safety-critical/user-guidance text and some usage/help lines.
- Prioritizing plural entries would reduce high-visibility localization gaps quickly.
