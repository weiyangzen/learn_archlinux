# Research: sources/base-system/bash/builtins/reserved.def

## Purpose
Defines help metadata blocks for shell reserved words and pseudo-topics (not a direct C production unit). Used by build tooling to populate builtin/help tables.

## Important symbols and config
- Repeated directive blocks: `$BUILTIN`, optional `$DOCNAME`, `$SHORT_DOC`, long documentation lines, `$END`.
- Covers control keywords and special syntaxes: `!`, `for`, `for ((...))`, `select`, `time`, `case`, `if`, `while`, `until`, `coproc`, `function`, `{ ... }`, `%`, `(( ... ))`, `[[ ... ]]`, and `variables` topic.
- Contains embedded preprocessor conditionals inside docs (e.g., `#if defined(HISTORY)`) to conditionally include help text.

## Dependencies
- Consumed by `mkbuiltins` parser and emitted into generated builtin/help artifacts.
- No direct runtime logic here; integration happens through generated tables.

## Integration role
Ensures `help` can describe reserved language constructs with consistent short/long docs alongside normal builtins.

## Risks and edge cases
- Since this is parser input, malformed directives or missing `$END` can break generated outputs.
- Embedded `#if/#endif` lines depend on `mkbuiltins` doc-writer behavior to preserve/skip appropriately by output mode.

## Study notes
- Good reference for shell-language help taxonomy; not authoritative for parser behavior itself.
- If adding new reserved syntax docs, validate `DOCNAME` uniqueness to avoid symbol collisions in generated C arrays.
