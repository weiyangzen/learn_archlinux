# Research: sources/desktop/qtbase/src/tools/qlalr/examples/dummy-xml/xml.g

Source group: `group-014729-aa7adb94b8ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/tools/qlalr/examples/dummy-xml/xml.g`

**Purpose**
- Defines a minimal XML-like grammar and embeds a hand-written lexer + parser driver for Qt’s `qlalr` example.
- Demonstrates how `qlalr` grammar rules connect to generated parse tables and custom semantic actions.

**Important symbols / configuration**
- ` %parser XMLTable`: generated parser table class name.
- ` %impl xmlreader.cpp`: generated implementation target.
- Tokens: `LEFT_ANGLE`, `RIGHT_ANGLE`, `ANY`.
- Start symbol: `XmlStream`.
- Grammar:
  - `XmlStream` is a sequence of `TagOrWord`.
  - `TagOrWord` is either `Tag` or raw `ANY`.
  - `Tag` is `< TagName >`.
  - `TagName` is one or more `ANY`.
- Embedded action on `Tag` rule prints `--* found a tag`.
- Embedded C++ class `XMLReader : protected $table` uses generated parser table APIs (`t_action`, `nt_action`, `lhs`, `rhs`, `action_index`, `TERMINAL_COUNT`, `ACCEPT_STATE`).

**Dependencies**
- Qt Core (`QByteArray`, `QVarLengthArray`, `QFile`), C stdio/stdlib/string headers.
- `"$header"` placeholder for generated parser header.
- Relies on `qlalr`-generated constants/tables and `$rule_number` substitution.

**Integration role**
- Serves as a self-contained teaching/example artifact under `qlalr/examples/dummy-xml`.
- Shows end-to-end flow: file input → tokenization (`nextToken`) → shift/reduce loop (`parse`) → simple CLI result (`OK`/`KO`).

**Risks / limitations**
- Lexer is intentionally naive: every non-`<`/`>` char is `ANY`; no real XML tokenization.
- `in_tag` gate for `>` is simplistic and not robust for real XML content.
- No real error recovery (`// ### ERROR RECOVERY HERE`), parse failure just breaks.
- Semantic value handling is placeholder (`stack[tos].ival = *bufptr`) and likely not meaningful.
- `main` uses `argv[1]` without argument-count check.
- Debug output writes to `stderr` on each matched `Tag`.

**Study notes**
- Useful for understanding `qlalr` file structure with mixed grammar and inline C++ blocks (`/. ... ./`).
- Good reference for manual LR stack management around generated tables.
- Not suitable as production XML parser; it is strictly a parser-generator integration demo.

