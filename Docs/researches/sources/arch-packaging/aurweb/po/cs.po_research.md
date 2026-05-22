# Research: sources/arch-packaging/aurweb/po/cs.po

## Purpose
Czech (`Language: cs`) GNU gettext catalog for `aurweb` UI/server strings. It localizes AUR web pages, templates, backend/router validation messages, and notification script outputs.

## Important Symbols / Config
- Catalog metadata:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Plural-Forms: nplurals=4; ...` (Czech 4-form plural rule)
  - `Content-Type: text/plain; charset=UTF-8`
- Formatting-sensitive entries:
  - `66` entries flagged `#, php-format` (placeholder integrity required)
  - Placeholder styles seen in source strings: `%s`, `%d`, `{id}`
- Structural counts:
  - `msgid_total=527`, `msgid_plural=5`, `msgctxt=0`, `obsolete=0`
  - `499 translated`, `27 untranslated` (`msgfmt --statistics`)
  - `fuzzy=0`

## Dependencies
- GNU gettext toolchain (`msgfmt` validates and compiles this catalog).
- Upstream extraction references from mixed code paths:
  - PHP paths (`html/`, `lib/`, `template/`)
  - Python/ASGI/Jinja paths (`aurweb/`, `templates/`, `scripts/notify.py`)

## Integration Role
- Runtime localization source for Czech users across account/package/request flows, errors (`404/503/500`), package actions, and notifications.
- Bridges older PHP template tree (`template/...`) and newer Python/Jinja paths (`templates/...`), indicating this file participates in a transitional mixed-stack i18n surface.

## Risks
- Coverage gap remains (`27` untranslated), including recent strings near file tail (e.g., account deletion confirmation, comment form cancel, package metadata labels).
- High placeholder density (`php-format` entries) means translator edits can introduce runtime formatting failures if specifiers diverge.
- Reference anomaly present: one occurrence of `templaets/partials/packages/package_metadata.html` (typo in source reference path). This does not break translation lookup directly but can mislead maintainers during trace/debug.
- Header `PO-Revision-Date` is legacy (`2011-04-10`) and not aligned with newer translator activity comments; provenance freshness should be inferred from commit history, not this field.

## Study Notes
- Plural handling is complete for all 5 pluralized message blocks with 4 indexed Czech forms (`msgstr[0..3]`).
- Top reference concentration: `lib/pkgbasefuncs.inc.php`, `template/account_edit_form.php`, `lib/acctfuncs.inc.php`, `html/home.php`, `template/pkg_search_form.php`.
- Catalog passes strict syntax check: `msgfmt -c` produced no errors.
