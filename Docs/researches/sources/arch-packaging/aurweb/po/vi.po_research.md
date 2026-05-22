# Research: sources/arch-packaging/aurweb/po/vi.po

## Purpose
Vietnamese GNU gettext catalog for `aurweb` UI/server strings. It maps `msgid` keys from PHP templates, backend libraries, and notification scripts into Vietnamese locale `vi`.

## Important symbols/config
- Header:
  - `Project-Id-Version: aurweb`
  - `Language: vi`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Last-Translator: FULL NAME <EMAIL@ADDRESS>` (placeholder)
- Catalog structure:
  - ~526 message entries (plus header)
  - `#, php-format` entries: 66 (format placeholders must be preserved)
  - `msgid_plural` entries: 5
  - `msgctxt`: none
  - Obsolete `#~` entries: none

## Dependencies
- Consumed by gettext runtime in `aurweb`.
- Built/validated with gettext tooling (e.g., `msgfmt --check-format`).
- Source references span 73 files across `html/`, `template/`, `lib/`, and `scripts/notify.py`.

## Integration role
Provides locale overlay for user-facing strings in account management, package actions/requests, comments, notifications, and dashboard/home flows.

## Risks
- Translation coverage is effectively missing:
  - `msgfmt --statistics`: `0 translated messages, 526 untranslated messages`.
- Placeholder safety risk if future edits translate format strings incorrectly (`%s`, `%d`, etc.).
- Stale metadata (`PO-Revision-Date` unchanged, placeholder translator identity) suggests inactive maintenance.
- Runtime fallback behavior may expose mostly English UI for `vi` users.

## Study notes
- This file is currently template-like rather than production-localized content.
- High-reference modules include `lib/pkgbasefuncs.inc.php`, `template/account_edit_form.php`, `lib/acctfuncs.inc.php`, `html/home.php`, and `template/pkg_search_form.php`.
- Recommended validation loop when updating: `msgmerge` against POT, then `msgfmt --check-format --statistics`.
