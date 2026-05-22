# Research: sources/arch-packaging/aurweb/po/az_AZ.po

## Purpose
A GNU gettext PO catalog for AURweb in `az_AZ` (Azerbaijani, Azerbaijan). It localizes UI and workflow strings used across legacy PHP pages, newer Python routers, and Jinja templates.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `PO-Revision-Date: 2011-04-10 13:21+0000`
  - `Language: az_AZ`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Last-Translator: FULL NAME <EMAIL@ADDRESS>` (placeholder)
- Catalog statistics (parsed from file):
  - 526 message entries
  - 0 translated, 526 untranslated
  - 5 pluralizable entries, all plural translations empty
  - 0 fuzzy entries, 0 obsolete entries
- High-reference source symbols/areas (from `#:` occurrences):
  - `lib/pkgbasefuncs.inc.php`, `template/account_edit_form.php`, `lib/acctfuncs.inc.php`, `html/home.php`, `template/pkg_search_form.php`

## Dependencies
- Gettext PO format consumed by AURweb i18n pipeline.
- Message keys are coupled to upstream source locations and msgids in:
  - PHP (`html/*`, `lib/*`, `template/*`)
  - Python (`aurweb/routers/accounts.py`, `scripts/notify.py`)
  - Jinja templates (`templates/*`)

## Integration Role
Acts as a language pack candidate for `az_AZ`; currently functionally a template-like catalog since every `msgstr` is empty. Runtime will fall back to default untranslated msgids.

## Risks
- No effective localization coverage (all entries untranslated).
- Very old revision metadata and placeholder translator can obscure maintenance ownership.
- Divergence risk: source references include both legacy and newer paths; without active updates this locale can lag as strings evolve.

## Study Notes
- File is readable UTF-8 text and structurally valid as PO.
- Coverage pattern mirrors other near-empty locale variants in this repository group.
- Practical next maintenance step would be bootstrapping translations from upstream `aurweb.pot` and adding translator attribution.
