# Research: `sources/base-system/bash/y.tab.h`

## Purpose
Generated Bison parser interface header for Bash grammar (`parse.y`). It defines token ids, parser semantic value union, and parser entry-point declarations.

## Important symbols and config
- Include guard and debug hook: `YYDEBUG`, `yydebug`.
- Token enum/constants (`IF`, `THEN`, `FOR`, redirection operators, logical operators, `WORD`, `ASSIGNMENT_WORD`, etc.) mapped to numeric ids.
- `YYSTYPE` union members (from grammar actions): `WORD_DESC*`, `WORD_LIST*`, `COMMAND*`, `REDIRECT*`, `PATTERN_LIST*`, numeric and composite elements.
- Parser externs: `YYSTYPE yylval;` and `int yyparse(void);`.

## Dependencies
- Generated from `parse.y`; semantic types depend on parser/AST declarations available in consumer translation units.
- Bison-generated conventions (`YY*` namespace).

## Integration role
- Contract between lexer/parser implementation and all code feeding or consuming parser symbols.
- Token ids synchronize lexical analyzer outputs with parser tables/actions.

## Risks and sharp edges
- Generated artifact: manual edits are fragile and will be overwritten by parser regeneration.
- Tight coupling to grammar/type definitions means stale header/parser mismatches can break builds subtly.

## Study notes
- Treat as generated interface metadata; for semantic behavior, study `parse.y` and corresponding parser source rather than this header.
