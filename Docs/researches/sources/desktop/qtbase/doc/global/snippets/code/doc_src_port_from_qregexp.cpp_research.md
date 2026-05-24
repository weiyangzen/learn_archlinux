# Research: sources/desktop/qtbase/doc/global/snippets/code/doc_src_port_from_qregexp.cpp

Source group: `group-013402-f73b7e68372b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/doc/global/snippets/code/doc_src_port_from_qregexp.cpp`

### Purpose
Demonstration snippet for Qt docs showing how to port regex/wildcard code from deprecated `QRegExp` APIs to `QRegularExpression`, including semantic differences that can break behavior if migrated mechanically.

### Important symbols / configuration
- `QRegularExpression::anchoredPattern(p)`:
  Wraps a pattern so it matches the full subject (replacement for `QRegExp` exact-match style anchoring use cases).
- `QRegExp::indexIn(...)` + `matchedLength()` loop:
  Legacy iterative matching pattern over a string.
- `QRegularExpression::globalMatch(subject)` + `QRegularExpressionMatchIterator`:
  Modern iterative matching equivalent.
- `QRegExp::Wildcard` via `setPatternSyntax(...)`:
  Legacy wildcard mode (`*.txt`, `*/files/*`).
- `QRegularExpression::wildcardToRegularExpression(...)`:
  Converts wildcard patterns to regex, but default conversion is anchored.
- `QRegularExpression::UnanchoredWildcardConversion`:
  Opt-out of anchoring during wildcard conversion to preserve substring-like matching behavior.

### Dependencies
- Qt Core string and regex classes:
  - `QString`
  - `QRegExp` (legacy)
  - `QRegularExpression`
  - `QRegularExpressionMatch`
  - `QRegularExpressionMatchIterator`

### Integration role
- Serves as migration guidance embedded in Qt documentation examples.
- Encodes practical before/after idioms for developers updating codebases from `QRegExp` to `QRegularExpression`.
- Highlights not just API replacement, but behavior alignment decisions (anchored vs unanchored wildcard conversion).

### Risks / migration pitfalls
- `wildcardToRegularExpression()` default anchoring may cause false negatives compared to old wildcard matching expectations.
- Blindly replacing `QRegExp` loops with `QRegularExpression` without checking match semantics can change results.
- Escaping/anchoring assumptions differ; explicit anchoring/unanchoring should be chosen per original intent.

### Study notes
- Treat migration as semantic, not syntactic.
- For full-string matches, use `anchoredPattern()` intentionally.
- For wildcard patterns historically used as “contains-like” checks, evaluate `UnanchoredWildcardConversion`.
- Validate migrated behavior with representative Windows and POSIX-style paths (as shown by `fp1`/`fp2`).

