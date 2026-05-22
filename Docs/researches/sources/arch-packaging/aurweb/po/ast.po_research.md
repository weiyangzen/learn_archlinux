# Research: sources/arch-packaging/aurweb/po/ast.po

## Purpose
Asturian GNU gettext catalog for AURWeb. Defines Asturian translations for application strings extracted into `aurweb.pot`.

## Important Symbols / Config
- Header metadata:
  - `Language: ast`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - Named translators and Transifex language-team link.
- Standard gettext structures (`msgid`, `msgstr`, references, plural entries, format flags).
- Observed metrics:
  - ~469 `msgid` entries
  - `msgfmt --statistics`: 23 translated, 503 untranslated
  - 5 pluralized entries
  - 66 `php-format` entries.

## Dependencies
- Synchronizes against `aurweb.pot` using merge workflow from Makefile.
- Compiles to `ast.mo` with `msgfmt` during localization build.
- Runtime consumption by gettext in AURWeb locale resolution.

## Integration Role
Provides Asturian localization for the same cross-layer text domains (legacy PHP pages, templates, Python router/messages). Deployed as `/web/locale/ast/LC_MESSAGES/aurweb.mo`.

## Risks
- Very low completion (23 translated) means mostly fallback/default-language behavior.
- Placeholder integrity required for all `php-format` entries to avoid runtime formatting issues.
- Same stale-template timeline risk due to old POT creation baseline.
- Contains the same reference typo anomaly (`templaets/...`) seen in template.

## Study Notes
- Appears maintained historically by named contributors but currently sparse in translated coverage.
- Good candidate for prioritized localization backlog due to near-empty effective translation.
