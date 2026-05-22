# Research: sources/base-system/bash/po/sk.gmo

## Purpose
Compiled GNU gettext message catalog (`.gmo`) for Bash Slovak localization (`sk`). It provides localized runtime text for Bash diagnostics and user-facing shell messages.

## File Metadata / Provenance
- Path: `sources/base-system/bash/po/sk.gmo`
- Size: `69047` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Message count: `429` (from `file` signature)
- SHA-256: `9cb0e7ffa345484cfd79c025724f0d22b74f446ac9eb890c4726bb3ab30c8156`

## Important Symbols / Config
Extracted catalog header (via local `msgunfmt`) indicates:
- `Project-Id-Version: bash 4.2`
- `Language: sk`
- `PO-Revision-Date: 2011-03-16 21:22+0100`
- `Last-Translator: Ivan Masár`
- `Plural-Forms: nplurals=3; ...`

Representative translated symbol domains:
- Auto-logout/input-timeout notifications
- Option/help fragments and builtin classification strings
- Parser/substitution/network-path errors
- Memory allocation and trace-descriptor diagnostics
- Job/process argument validation messages

## Dependencies
- Runtime: gettext/libintl catalog resolution based on process locale.
- Build/update chain: source `sk.po` compiled by gettext (`msgfmt`) within Bash `po/`.
- Coupling: Bash msgid inventory for the specific upstream release family.

## Integration Role
`sk.gmo` is the Slovak runtime translation artifact colocated with other Bash locales. It is loaded when Slovak locale is active and replaces English msgids with localized msgstr entries where coverage exists.

## Risks
- Staleness risk: header indicates `bash 4.2`; likely older than nearby catalogs, so newer Bash strings may be untranslated.
- Binary artifact review risk: difficult to inspect without decompilation tools.
- Potential inconsistency with current POT if not periodically regenerated from updated `sk.po`.

## Study Notes
- Prioritize `sk.po` and `bash.pot` comparison to measure drift.
- Message count (429) is notably lower than `ru.gmo` (498), reinforcing potential version lag.
- Keep plural-form logic intact during localization updates to avoid grammatical/runtime issues.
