# Research: sources/base-system/bash/lib/glob/collsyms.h

## Purpose
`collsyms.h` provides a POSIX-style collating symbol lookup table (symbol name -> character code), used when parsing bracket expressions like `[.ch.]` or named symbolic entries in pattern matching.

## Important symbols/config
- `_COLLSYM` / `__COLLSYM` struct aliases define table entry type.
- `POSIXCOLL[]` is the static mapping table.
- Entries include control names (`NUL`, `LF`), punctuation names (`slash`, `hyphen-minus`), aliases, and a terminating `{0,0}` sentinel.
- Table intentionally omits alphabetic characters from explicit listing (handled elsewhere) but includes digit names.

## Dependencies
- Relies on includer-provided macros/types: `XCHAR`, `CHAR`, `L(...)`.
- Included multiple times by `smatch.c` with different macro bindings (single-byte and wide-char contexts).

## Integration role
- Acts as a header-embedded data template rather than a normal declaration header.
- Supplies locale/collation parsing support for both narrow and wide matcher engines via macro renaming (`POSIXCOLL` -> context-specific symbol).

## Risks
- Because it is macro-parameterized and included as code, incorrect macro context can produce type mismatches.
- POSIX extension aliases (e.g., `minus`, `dash`) may create expectations differing from stricter implementations.
- ASCII-centric codes may not align with locale-specific collation expectations beyond symbol-name mapping.

## Study notes
- The `#undef` block at file end is deliberate hygiene to prevent macro/type leakage into includers.
- Best read together with `smatch.c` `COLLSYM` helpers where lookup results are folded into class/range matching semantics.
