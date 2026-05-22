# Research: sources/arch-packaging/aurweb/po/ja.po

## Purpose
Japanese (`ja`) GNU gettext catalog for `aurweb`, covering UI and operational strings across package browsing, package maintenance actions, account/authentication, governance voting, and notifications.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Language: ja`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `Last-Translator: kusakata, 2013-2018,2020-2022`
- Catalog scale: 526 translatable entries (+ 1 header), 5 pluralized messages, 66 `php-format` messages.
- Coverage snapshot: 27 untranslated entries remain; no `fuzzy` and no obsolete entries.

## Dependencies
- Tied to gettext extraction from mixed stacks in `aurweb`:
  - legacy PHP (`html/*`, `lib/*`)
  - templates (`template/*`, `templates/*`)
  - newer Python code paths (`aurweb/routers/*`, `aurweb/scripts/*`, `aurweb/asgi.py`)
- Formatting correctness depends on preserving `%` placeholders and plural variants exactly.

## Integration Role
Provides a mostly complete locale for Japanese users and maintainers, with broad coverage in common package/account flows and partial gaps in some policy/admin text.

## Risks
- 27 untranslated units create localized UX fallback to source language; sampled gaps include maintainer-role wording and multiple home/help informational paragraphs.
- 9 placeholder mismatches were detected; these include untranslated strings carrying `%s`/`%d` tokens and one reference comment typo path (`templaets/partials/...`) attached to `Show %d more`.
- Even with `nplurals=1`, pluralized entries still require placeholder alignment; mismatches can break runtime interpolation.

## Study Notes
- File size and structure: 75,299 bytes, 2,373 lines, UTF-8 text.
- Heaviest integration points mirror other locales: `lib/pkgbasefuncs.inc.php`, `template/account_edit_form.php`, `lib/acctfuncs.inc.php`, `html/home.php`.
- Translator metadata is populated and recent relative to template vintage, indicating maintained but not fully closed localization backlog.
