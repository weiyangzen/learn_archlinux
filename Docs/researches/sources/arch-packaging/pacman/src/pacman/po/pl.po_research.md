# Research: sources/arch-packaging/pacman/src/pacman/po/pl.po

## Purpose
Polish (`pl`) gettext translation catalog for Pacman and related utilities. It localizes CLI informational, warning, error, and prompt strings.

## Important symbols/config
- Catalog metadata header:
  - `Language: pl`
  - `Plural-Forms: nplurals=4; ...` (complex Polish plural mapping)
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Entry structure:
  - `msgid` count: 360
  - `msgid_plural` count: 8
  - `msgstr`/indexed plural lines: 384 (higher due to 4 plural forms)
- Formatting markers:
  - 359 `c-format` entries.
- Untranslated coverage snapshot:
  - 27 entries currently empty.

## Dependencies
- GNU gettext toolchain for merge/compile/validation.
- Bound to Pacman source files through `#:` references, primarily `src/pacman/pacman.c`, `conf.c`, `sync.c`, `callback.c`.

## Integration role
- Runtime locale pack used when Polish locale is active.
- Covers transaction lifecycle messages, dependency/conflict resolution, config parser diagnostics, and command/help output.

## Risks
- 27 missing translations leave mixed-language behavior (Polish + English), especially in core CLI control paths.
- Polish plural forms require all indices (`msgstr[0..3]`) to remain semantically aligned; partial edits can create grammatical/runtime output defects.
- `c-format` placeholder mismatch risk is high due to message volume.

## Study notes
- Missing examples include hook execution, conflict prompts, checksum errors, sandbox-user and config validation messages.
- Highest missing concentration appears in `pacman.c` and `conf.c`, so these areas are best for first completion pass.
- Translator metadata and contribution history indicate long-lived file with multiple maintenance eras.
