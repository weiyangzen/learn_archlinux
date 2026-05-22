# Research: sources/arch-packaging/aurweb/po/ca_ES.po

## Purpose
Catalan (Spain) variant catalog (`ca_ES`) for AURweb. Intended as a regional locale split from generic Catalan, but currently unpopulated.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `PO-Revision-Date: 2011-04-10 13:21+0000`
  - `Language: ca_ES`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Language-Team: Catalan (Spain) (...)`
  - `Last-Translator: FULL NAME <EMAIL@ADDRESS>` (placeholder)
- Catalog statistics:
  - 526 entries
  - 0 translated, 526 untranslated
  - 5 plural entries, all empty
  - 0 fuzzy, 0 obsolete
- Top integration reference loci:
  - `lib/pkgbasefuncs.inc.php`, `template/account_edit_form.php`, `lib/acctfuncs.inc.php`, `html/home.php`, `template/pkg_search_form.php`

## Dependencies
- Depends on gettext runtime and AURweb message extraction conventions.
- Depends on locale selection behavior between `ca` and `ca_ES` in deployment/config.

## Integration Role
Locale-specific override file for Spain-specific Catalan; as currently empty, it effectively contributes no regional customization and will force fallback behavior.

## Risks
- If runtime prefers `ca_ES` over `ca`, users may receive mostly untranslated strings despite `ca.po` having significant coverage.
- Placeholder translator metadata indicates no clear maintainer.
- Stale date fields make freshness assessment unreliable.

## Study Notes
- Structurally aligned with other PO files in this directory, likely generated from the same POT snapshot.
- Best practical strategy is either populate from `ca.po` as baseline or map `ca_ES` requests to `ca` until variant translation exists.
