# Research: `sources/arch-packaging/aurweb/po/ru.po`

## Purpose
Russian (`ru`) gettext catalog for `aurweb`, localizing AUR web UI/server-side messages referenced from `html/`, `template/`, `lib/`, `aurweb/`, and `scripts/` paths.

## Important symbols and config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/archlinux/aurweb/-/issues`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `PO-Revision-Date: 2011-04-10 13:21+0000`
  - `Language: ru`
  - `Plural-Forms: nplurals=4; ...`
- Formatting-sensitive entries: `#, php-format` appears 66 times.
- Pluralized entries: 5 `msgid_plural` blocks, requiring `msgstr[0..3]` compatibility with Russian plural rules.
- Coverage profile:
  - 526 effective message entries
  - 433 translated
  - 93 untranslated
  - 0 fuzzy

## Dependencies
- GNU gettext PO/MO toolchain (`msgfmt` validation semantics).
- `aurweb` i18n lookup paths from PHP/templates/scripts references in `#:` comments.
- Runtime string formatting contract for `%s`/printf-style placeholders.

## Integration role
Provides Russian UI text for account flows, package pages, voting/comments, package requests, and maintenance/admin messaging. This file is part of the locale bundle loaded by aurweb when `ru` is selected.

## Risks
- 93 untranslated strings leave English fallbacks in Russian UI.
- `PO-Revision-Date` is stale versus translator history; metadata freshness is inconsistent.
- Placeholder-bearing strings can break at runtime if `%` token ordering/count changes during updates.
- One source reference typo exists in comments (`templaets/...`), likely harmless but weakens traceability.

## Study notes
- Translation status is comparatively strong but not complete (~82% by messages).
- Untranslated samples cluster around Package Maintainer governance and long guidance/help paragraphs.
- No fuzzy entries means unresolved draft translations are not currently flagged.
