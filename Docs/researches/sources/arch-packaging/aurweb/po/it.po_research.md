# Research: sources/arch-packaging/aurweb/po/it.po

## Purpose
Italian (`it`) GNU gettext catalog for `aurweb`. It localizes end-user and maintainer workflows (account actions, package requests, moderation, package lifecycle, notifications, stats, auth and policy text).

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Language: it`
  - `Plural-Forms: nplurals=3; plural=n == 1 ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
  - `Last-Translator: Giovanni Scafora <scafora.giovanni@gmail.com>, 2022-2023`
- Catalog scale: 526 translatable entries (+ 1 header entry), 5 pluralized messages, 66 `php-format` messages.
- Completion status observed in file: fully translated (0 empty `msgstr` units), no `fuzzy`, no obsolete entries.

## Dependencies
- Consumes the `aurweb` gettext pipeline and message extraction from:
  - PHP pages/libs (`html/*`, `lib/*`)
  - templates (`template/*`, `templates/*`)
  - Python components (`aurweb/routers/*`, `aurweb/scripts/*`, `aurweb/asgi.py`)
- Runtime formatting relies on placeholder compatibility between `msgid` and `msgstr` for `%` specifiers and plural forms.

## Integration Role
Acts as a mature production locale with broad functional coverage, including package management actions (`adopt`, `disown`, `merge`, `delete`), request/vote flows, and admin/account pages. It is usable as a high-coverage reference during localization QA.

## Risks
- 5 placeholder-set mismatches were detected in pluralized entries (`%d pending request`, `%d package request found.`, `~%d day left`, `~%d hour left`, `%d package found.`), which may indicate parser-sensitive or translator-induced format drift and should be validated with `msgfmt --check-format`.
- Plural rule is non-trivial (`nplurals=3`), so incorrect plural index usage in application calls could still produce wrong grammar despite complete translation coverage.

## Study Notes
- File size and structure: 74,164 bytes, 2,385 lines, UTF-8 text.
- Most-referenced source areas are `lib/pkgbasefuncs.inc.php`, `template/account_edit_form.php`, `lib/acctfuncs.inc.php`, and `html/home.php`, indicating strong emphasis on package-base operations and account UX.
- Translator comment history is active and multi-contributor, suggesting maintained terminology continuity.
