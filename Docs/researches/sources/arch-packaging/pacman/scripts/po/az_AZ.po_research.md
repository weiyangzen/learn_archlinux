# Research: sources/arch-packaging/pacman/scripts/po/az_AZ.po

## Purpose
Azerbaijani (`az_AZ`) GNU gettext catalog for pacman scripts domain `pacman-scripts`.

## Important symbols/config
- Header metadata:
  - `Language: az_AZ`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Report-Msgid-Bugs-To`: Arch GitLab issues URL.
- Scope metrics (full-file scan):
  - 377 translatable entries (non-header `msgid`)
  - 349 translated, 28 untranslated (`msgfmt --statistics`)
  - 2 plural blocks; both translated
  - 202 entries flagged `sh-printf-format` (placeholder-sensitive)
- Highest source-reference concentration: `makepkg.sh.in` (119 refs), `pacman-key.sh.in` (77), `repo-add.sh.in` (63).

## Dependencies
- Consumed by gettext runtime/message lookup for shell scripts.
- Built/validated with gettext tooling (`msgfmt -c --check-format` passed with no format errors).
- String keys originate from files listed in `POTFILES.in`.

## Integration role
Delivers localized CLI output across package build, key management, repo maintenance, and libmakepkg internals for Azerbaijani users.

## Risks
- 28 untranslated messages leave partial English fallback, especially visible in CLI help/options text.
- High count of format strings (`%s`, `%i`) means translator edits must preserve placeholders.
- Header revision fields include legacy timestamps (`PO-Revision-Date: 2011-08-08`) that may not reflect real update recency.

## Study notes
- Coverage is relatively strong compared with other sampled catalogs in this group.
- Untranslated samples are mostly advanced option/help text; operational status/error strings are largely translated.
