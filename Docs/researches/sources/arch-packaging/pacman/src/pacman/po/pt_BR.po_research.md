# Research: sources/arch-packaging/pacman/src/pacman/po/pt_BR.po

## Purpose
Brazilian Portuguese (`pt_BR`) gettext translation catalog for Pacman interface strings.

## Important symbols/config
- Catalog metadata header:
  - `Language: pt_BR`
  - `Plural-Forms: nplurals=3; plural=(n == 0 || n == 1) ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Entry structure:
  - `msgid` count: 360
  - `msgid_plural` count: 8
  - `msgstr`/plural lines: 376
- Formatting markers:
  - 359 `c-format` entries.
- Untranslated coverage snapshot:
  - 34 entries empty.

## Dependencies
- GNU gettext tooling and Pacman i18n packaging pipeline.
- Binds to the same source modules as other locales via reference comments.

## Integration role
- Runtime localization for Brazilian Portuguese users across transaction output, prompts, diagnostics, and help text.
- Maintained in parallel with template (`pacman.pot`) and sibling Portuguese locale (`pt.po`).

## Risks
- Highest untranslated count among the reviewed locales (34), increasing English fallback frequency.
- Gaps cluster in `pacman.c` and `conf.c`, with additional missing server URL diagnostics and some database/sync paths.
- Heavy `c-format` usage means placeholder errors remain a key regression vector when filling missing entries.

## Study notes
- Translator metadata shows active maintenance through 2025, but template convergence remains incomplete.
- Comparison with `pt.po` suggests partial divergence in completion priorities; shared missing categories can be addressed together while preserving locale-specific terminology.
- Prioritize config and network/server diagnostics where clarity is critical during failure handling.
