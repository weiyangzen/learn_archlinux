# Research: `sources/arch-packaging/aurweb/po/he.po`

## Purpose
Hebrew (`he`) GNU gettext catalog for `aurweb` UI and operational messages. It localizes end-user and maintainer-facing strings across legacy PHP pages, templates, Python routers, and notification scripts.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Language: he`
  - `Plural-Forms: nplurals=4; ...`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
- Translation units:
  - `msgid` entries: 469
  - `msgid_plural` entries: 5
  - `#, php-format` flagged entries: 66
- Completeness signal:
  - Heuristic untranslated entries: 0 (effectively complete for current template snapshot).

## Dependencies
- Runtime i18n loader in aurweb gettext pipeline.
- Source string producers referenced in `#:` comments, heavily including:
  - `lib/pkgbasefuncs.inc.php`, `lib/acctfuncs.inc.php`
  - `template/account_edit_form.php`, `template/pkg_search_form.php`, `template/pkg_details.php`
  - `html/home.php`, `scripts/notify.py`
- Correct placeholder rendering depends on preserving `%s`, `%d`, and plural index mappings.

## Integration Role
This file is the Hebrew locale input for interface rendering, package workflow actions (flag/disown/merge/delete/request), account operations, and automated notification text. It bridges both old PHP endpoints and newer Python router paths, so localization continuity is maintained during mixed-stack operation.

## Risks
- `php-format` strings are high risk for placeholder-order errors if edited without checks.
- Four-form plural rule is complex; regressions can appear in count-based messages if plural branches drift from code expectations.
- Header `PO-Revision-Date` is old relative to translator activity text, which can obscure freshness during audits.

## Study Notes
- Coverage spans 73 unique source-reference files and reflects broad aurweb surface area.
- Contains modern references (e.g., `aurweb/routers/*.py`) alongside legacy `html/*.php`, useful for migration-state analysis.
- Good baseline locale for consistency comparison because it appears substantially complete.
