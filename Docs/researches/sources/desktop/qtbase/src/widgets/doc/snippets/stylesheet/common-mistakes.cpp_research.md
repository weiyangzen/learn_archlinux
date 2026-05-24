# Research: sources/desktop/qtbase/src/widgets/doc/snippets/stylesheet/common-mistakes.cpp

Source group: `group-014818-bd3f798623fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/widgets/doc/snippets/stylesheet/common-mistakes.cpp`

**Purpose**
- Documentation snippet (not production widget code) showing a Qt Style Sheet example under a “common mistakes” context.
- Uses `//! [1]` markers for qdoc snippet extraction.

**Important symbols / configuration**
- Selector: `QPushButton { ... }`
- Properties shown:
  - `color: grey;`
  - `border-image: url(/home/kamlie/code/button.png) 3 10 3 10;`
  - Per-side border declarations (`border-top`, `border-bottom`, `border-right`, `border-left`) with size + `transparent`.

**Dependencies**
- Qt Widgets style sheet engine (QSS parsing/runtime behavior).
- `QPushButton` type in Qt Widgets.
- External image asset at the given path.

**Integration role**
- Serves as a doc/snippet input for stylesheet documentation examples.
- Intended to teach styling pitfalls rather than define reusable app styling.

**Risks / pitfalls**
- Hard-coded absolute filesystem path in `url(...)` is non-portable and likely broken outside the author’s machine.
- Border side declarations appear incomplete for normal CSS/QSS usage (missing explicit border style token), so they may be ignored or misinterpreted.
- Mixing `border-image` with manual border side setup can be confusing for readers if not explained.

**Study notes**
- Treat this as an instructional anti-pattern sample.
- Compare with valid Qt stylesheet border syntax and resource-based image URLs (e.g., Qt resource system) when documenting correct usage.

