# Research: `sources/arch-packaging/aurweb/po/sk.po`

## Purpose
Slovak (`sk`) gettext catalog for `aurweb`, covering user-facing strings across core web pages, templates, library messages, and helper scripts.

## Important symbols and config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/archlinux/aurweb/-/issues`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `PO-Revision-Date: 2011-04-10 13:21+0000`
  - `Language: sk`
  - `Plural-Forms: nplurals=4; ...`
- `#, php-format` flags: 66 entries.
- `msgid_plural` entries: 5, requiring 4 Slovak plural slots.
- Coverage profile:
  - 526 effective entries
  - 425 translated
  - 101 untranslated
  - 0 fuzzy

## Dependencies
- gettext parser/validator behavior for PO catalogs.
- aurweb localization loading and string-domain mapping from referenced files (`html`, `template`, `lib`, `scripts`).
- Placeholder integrity for printf-style substitutions in translated strings.

## Integration role
Feeds Slovak localization for navigation, authentication, package metadata/actions, notifications, and administrative UI text.

## Risks
- 101 untranslated messages increase mixed-language UI exposure.
- A translated line contains trailing double spaces (`msgstr "...  "`), low severity but noisy for consistency.
- Stale `PO-Revision-Date` vs. later translator attribution may complicate temporal auditing.
- Shared comment reference typo (`templaets/...`) reduces source-reference cleanliness.

## Study notes
- Approximate completion is ~81% by message count.
- Missing strings include long policy/help narratives and some account recovery/package-maintainer texts.
- No fuzzy markers indicate catalog is in a “clean but incomplete” state rather than “pending review” state.
