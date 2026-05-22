# Research: sources/base-system/bash/lib/readline/chardefs.h

## Purpose
Central character and classification macro header for Readline, including control/meta transformations and safe ctype-domain checks.

## Important Symbols / Config
- Core bit/threshold constants:
  - `control_character_threshold`, `control_character_mask`
  - `meta_character_threshold`, `meta_character_bit`, `largest_char`
- Transform macros:
  - `CTRL(c)`, `META(c)`, `UNMETA(c)`, `UNCTRL(c)`
  - predicates `CTRL_CHAR(c)`, `META_CHAR(c)`
- Safety macros around ctype use:
  - `IN_CTYPE_DOMAIN(c)`, `NON_NEGATIVE(c)`
  - wrappers `ISALNUM`, `ISALPHA`, `ISDIGIT`, etc.
- Readline helpers:
  - `_rl_to_upper`, `_rl_to_lower`, `_rl_digit_value`, `_rl_isident`
- Standard control character aliases:
  - `RETURN`, `RUBOUT`, `TAB`, `ABORT_CHAR`, `PAGE`, `SPACE`, `ESC`

## Dependencies
- `<ctype.h>` plus optional `string.h`/`strings.h` depending on config.
- Consumed broadly across Readline sources (`bind.c`, key dispatch, parsing, search, etc.).

## Integration Role
Defines canonical byte-oriented character semantics so different modules interpret key sequences consistently.

## Risks
- Header warns these macros are single-byte ASCII-centric; multibyte usage must be handled elsewhere.
- Incorrect assumptions about signed char can cause undefined behavior without `IN_CTYPE_DOMAIN` discipline.

## Study Notes
- Uses proxy check for old C89 environments to relax/strengthen ctype bounds.
- Essential for understanding control/meta behavior across parsing and keymap lookup paths.
