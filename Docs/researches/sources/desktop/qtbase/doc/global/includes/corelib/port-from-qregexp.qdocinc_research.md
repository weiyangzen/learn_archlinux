# Research: sources/desktop/qtbase/doc/global/includes/corelib/port-from-qregexp.qdocinc

Source group: `group-013400-7eef4cff57a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/doc/global/includes/corelib/port-from-qregexp.qdocinc`

**Purpose**
- Documentation include (`.qdocinc`) for Qt Core porting guidance from `QRegExp` to `QRegularExpression`.
- Explains behavioral and API differences, with migration patterns and caveats.

**Important symbols / configuration**
- Core classes: `QRegularExpression`, `QRegularExpressionMatch`, `QRegularExpressionMatchIterator`.
- Validation/migration checks: `QRegularExpression::isValid()`, `QRegularExpression::anchoredPattern()`.
- Match behavior/options:
  - `QRegularExpression::globalMatch()`
  - `QRegularExpression::MatchType` (partial matching)
  - `QRegularExpression::AnchorAtOffsetMatchOption`
- Pattern options:
  - `DotMatchesEverythingOption`
  - `UseUnicodePropertiesOption`
  - `InvertedGreedinessOption`
- Wildcard conversion:
  - `QRegularExpression::wildcardToRegularExpression()`
  - `UnanchoredWildcardConversion`

**Dependencies**
- Depends on Qt documentation toolchain (`qdoc`) and referenced snippet file `code/doc_src_port_from_qregexp.cpp` for examples.
- Semantics reference points to PCRE pattern syntax (`pcrepattern(3)`), reflecting backend regex behavior expectations.

**Integration role**
- Shared include block (`//! [porting-to-qregularexpression]`) intended for reuse in broader Qt docs/pages.
- Acts as canonical migration note for developers updating legacy regex code in Qt codebases.

**Risks / migration pitfalls highlighted**
- Silent semantic changes:
  - Hex escapes require braces for >2 digits (`\x{...}`).
  - `{,n}` must become `{0,n}`.
  - `.` no longer matches newline unless option enabled.
  - Unicode character class behavior differs by default.
- API behavior mismatch:
  - `exactMatch()` semantics are not directly mirrored; requires anchoring strategy.
  - Global matching in old API was flawed for zero-length matches; behavior changes when ported.
- Wildcard conversion may unexpectedly anchor patterns unless unanchored option is used.
- Note explicitly warns duplicated capture group names are unsupported and may cause undefined behavior.

**Study notes**
- Treat this as a migration checklist: syntax, anchoring, Unicode mode, dot/newline mode, wildcard anchoring, greediness.
- For code audits, prioritize old usages of `exactMatch()`, `matchedLength()`, `setMinimal()`, and wildcard matching.
- Verify ported patterns with `isValid()` and targeted tests for edge cases (zero-length matches, Unicode digits/word chars, multiline input).

