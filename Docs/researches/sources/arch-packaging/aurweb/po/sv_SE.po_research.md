# Research: sources/arch-packaging/aurweb/po/sv_SE.po

## Purpose
Swedish (`sv_SE`) GNU gettext catalog for `aurweb`, providing localized UI and notification strings across AUR web pages, account management, package workflows, and support templates.

## Important Symbols/Config
- Catalog header declares project and locale metadata:
  - `Project-Id-Version: aurweb`
  - `Language: sv_SE`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Report-Msgid-Bugs-To` points to Arch Linux GitLab issue tracker.
- Standard PO structures used throughout: `msgid`, `msgstr`, `msgid_plural`, `msgstr[n]`, references (`#:`), and `#, php-format` flags.
- Coverage metrics from full-file read:
  - `526` translatable entries (excluding header)
  - `5` pluralized entries
  - `66` `php-format` entries
  - `0` untranslated entries
  - `0` fuzzy flags

## Dependencies
- Consumed by gettext/i18n paths in `aurweb` runtime.
- Tightly coupled to source keys emitted by mixed legacy and newer paths, including:
  - `html/*.php`, `lib/*.inc.php`, `template/*.php`
  - `templates/partials/*.html`, `aurweb/routers/*.py`, `scripts/notify.py`

## Integration Role
Acts as Swedish localization backing for both older PHP-rendered and newer Python/template-rendered surfaces. Reference lines show broad integration into package base actions, account forms, TU/Package Maintainer flows, request workflows, and notification subjects.

## Risks
- `POT-Creation-Date` is `2020-01-31`, so source-key drift risk exists if upstream templates/routes changed since extraction.
- High placeholder sensitivity (`php-format` and brace-format strings) means translator edits can break runtime interpolation if placeholders are altered.
- Mixed path references indicate ongoing migration; untranslated additions in future could appear first in newer template/router paths.

## Study Notes
- Appears translation-complete at time of snapshot (no empty `msgstr` entries beyond header stub).
- Most frequently referenced components include `lib/pkgbasefuncs.inc.php`, `template/account_edit_form.php`, and `lib/acctfuncs.inc.php`, indicating heavy package/account domain emphasis.
