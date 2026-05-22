# Research: sources/arch-packaging/aurweb/po/bg.po

## Purpose
Bulgarian (`bg`) gettext catalog for AURweb user-facing strings across web UI, package workflows, account management, and notification paths.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `PO-Revision-Date: 2011-04-10 13:21+0000`
  - `Language: bg`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Last-Translator: FULL NAME <EMAIL@ADDRESS>` (placeholder)
- Catalog statistics:
  - 526 message entries
  - 0 translated, 526 untranslated
  - 5 plural entries with empty plural `msgstr[n]`
  - 0 fuzzy, 0 obsolete
- Dense integration references (`#:`):
  - `lib/pkgbasefuncs.inc.php`, `template/account_edit_form.php`, `lib/acctfuncs.inc.php`, `html/home.php`, `template/pkg_search_form.php`

## Dependencies
- Depends on GNU gettext processing in AURweb build/runtime.
- Depends on stable msgids emitted by mixed codepaths (PHP, Python router, Jinja template files).

## Integration Role
Intended locale resource for Bulgarian users; in current state provides no localized strings and behaves as untranslated fallback mapping.

## Risks
- Zero translation completion means no Bulgarian UX value at runtime.
- Stale revision date and placeholder maintainer metadata hinder provenance tracking.
- Potential mismatch risk if msgids changed after POT creation date.

## Study Notes
- File structure and syntax are consistent with other aurweb PO catalogs.
- Contains modern path references (e.g., `templates/`, `aurweb/routers/`) indicating catalog was regenerated at least once against newer code layout despite old revision timestamp.
