# Research: sources/desktop/qtbase/src/tools/qlalr/examples/dummy-xml/ll/dummy-xml-ll.cpp

Source group: `group-014730-108da11365f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/tools/qlalr/examples/dummy-xml/ll/dummy-xml-ll.cpp`

### Purpose
Minimal LL-style XML-like stream parser example for `qlalr` tooling docs/examples. It tokenizes stdin character-by-character and accepts a loose grammar of either plain text (`ANY`) or `<tagname>` blocks.

### Important symbols / configuration
- `enum Token { EOF_SYMBOL, LEFT_ANGLE, RIGHT_ANGLE, ANY }`
  - Very small token model; no attributes, no closing-tag token, no slash handling.
- Global parser/lexer state:
  - `static int current_char;`
  - `static int yytoken;`
  - `static bool in_tag = false;`
- `nextToken()`
  - Lexer step; reads from `stdin` via `fgetc`.
  - Sets `in_tag=true` on `<`, and only treats `>` as `RIGHT_ANGLE` when `in_tag` is true.
- Parse functions:
  - `parse()` initializes first token then calls `parseXmlStream()`.
  - `parseXmlStream()` loops `while (parseTagOrWord())`.
  - `parseTagOrWord()` handles either tag form `< ... >` or one `ANY` token.
  - `parseTagName()` consumes `ANY*` until non-`ANY`.
- Output behavior:
  - Prints `*** found a tag` to `stderr` per recognized tag.
  - Prints `OK` / `KO` to `stdout` from `main()`.

### Dependencies
- Standard C headers only: `<cstdlib>`, `<cstdio>`.
- Runtime input source is hardcoded to `stdin`.
- No Qt API usage in this file despite being in Qt source tree examples.

### Integration role
- Self-contained demonstration executable under `qlalr/examples`.
- Shows structure of a tiny hand-written LL parser pipeline (token step + recursive-descent style functions), likely pedagogical rather than production parser logic.

### Risks / limitations
- Accepts malformed/overbroad “XML”:
  - No matching open/close tags, no nesting checks, no attributes, no quote handling, no entity handling.
- `parseTagName()` allows empty names (`<>` accepted).
- `>` outside tag context is treated as `ANY`, not syntax error.
- Global mutable state (`yytoken`, `in_tag`) makes parser non-reentrant and harder to reuse/test.
- EOF/error handling is simplistic; no diagnostics beyond `OK/KO`.

### Study notes
- Good for understanding token-driven control flow and how lexer state (`in_tag`) affects token classification.
- Useful contrast point when comparing LL example behavior vs stricter grammars/parsers (e.g., validating XML parser).

