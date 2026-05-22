# Research: sources/arch-packaging/archinstall/archinstall/locales/it/LC_MESSAGES/base.po

## Purpose
Primary Italian translation source catalog for archinstall’s gettext domain `base`. This file is human-editable and is compiled into `base.mo` for runtime use.

## Important Symbols / Config
- Header metadata:
  - `PO-Revision-Date: 2026-05-16 12:52+0200`
  - `Last-Translator: Van Matten`
  - `Language-Team: Alessio Cuccovillo, Van Matten`
  - `Language: it`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.9`
- Domain/path contract:
  - File location: `locales/it/LC_MESSAGES/base.po`
  - Output target: `locales/it/LC_MESSAGES/base.mo`
- Formatting markers:
  - `python-brace-format` entries present: `55`
  - Placeholder consistency check (`{}` counts in `msgid` vs `msgstr`): `0 mismatches`

## Content/Quality Snapshot
- File size/shape: `2404` lines, `69564` bytes.
- Entry counts:
  - `msgid`: `736`
  - `msgstr`: `736`
  - Plural entries: `0`
  - Fuzzy markers: `0`
  - Obsolete entries (`#~`): `0`
- Validation:
  - `msgfmt --check --statistics`: `735 translated messages` (header excluded by gettext statistics)
  - `msgattrib --untranslated`: `0` untranslated message blocks

## Dependencies
- Upstream template: `locales/base.pot`
- Generation/merge pipeline: `locales/locales_generator.sh`
  - `xgettext` to refresh `base.pot`
  - `msgmerge` to update this `.po`
  - `msgfmt` to compile `.mo`
- Runtime consumer: `archinstall/lib/translationhandler.py`

## Integration Role
- Provides Italian UI text for installer flows: partitioning, bootloader choices, locale selection, network setup, package actions, desktop greeter/graphics prompts, etc.
- Included in available-language discovery through locale folder presence and language mappings (`languages.json` + `TranslationHandler`).
- Directly affects translation coverage percentage shown to users.

## Risks
- No plural forms are defined; currently acceptable only if source strings avoid plural translation rules for Italian.
- Source-string typos in `msgid` propagate into catalog matching behavior; updates in code/base.pot can invalidate translations until merged.
- Manual edits can introduce format regressions; current checks show no brace placeholder drift.

## Study Notes
- Catalog appears fully translated and syntactically healthy.
- Terminology is broadly consistent for installation concepts (bootloader, mirror, partition, locale, encryption).
- Recommended maintenance flow remains `locales_generator.sh` + `check` to prevent `.pot`/`.po`/`.mo` drift.
