# Research: sources/desktop/qtbase/tests/auto/xml/dom/qdom/testdata/deeply-nested.svg

Source group: `group-016848-4566f4c18ce8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/xml/dom/qdom/testdata/deeply-nested.svg`

- **Purpose**: Stress-test XML/DOM handling of very deep element nesting using an SVG document as input data.
- **Important symbols/configuration**:
  - XML declaration: `encoding="iso-8859-1"`.
  - Root `<svg>` with `xmlns`, `xmlns:xlink`, `xml:space="preserve"`, `viewBox="0 0 300 300"`.
  - Large chain of nested `<g>` elements, each containing a repeated `<rect x="25" y="220" width="50" height="50" />`.
  - Inline marker comment `<!-- 376 -->` strongly suggests intended nesting-depth target/identifier.
- **Dependencies**:
  - Consumed by Qt XML DOM test infrastructure (`qdom` testdata path).
  - Exercises XML parser + DOM tree construction behavior (not SVG rendering semantics).
- **Integration role**:
  - Regression/performance/safety fixture for deeply nested XML in `qtbase/tests/auto/xml/dom/qdom`.
  - Validates behavior under pathological depth (stack usage, recursion limits, correctness of close-tag matching).
- **Risks**:
  - Deep recursion may trigger stack overflow or excessive parse time/memory in recursive parser code.
  - Encoding mismatch edge cases (`iso-8859-1` declaration) if tests assume UTF defaults.
  - If parser has hard nesting limits, this file can expose limit-handling bugs.
- **Study notes**:
  - Treat this as adversarial structure input rather than meaningful graphics content.
  - Compare parser outcomes across builds/platforms for depth-limit consistency and failure-mode quality.

### FILE: `sources/desktop/qtbase/tests/auto/xml/dom/qdom/testdata/testCodecs.txt`

- **Purpose**: Provide a compact list of text encodings for codec-related XML/DOM tests.
- **Important symbols/configuration**:
  - Entries: `utf-8`, `utf-16`, `utf-16be`, `utf-16le`, `utf-32`, `gb18030`.
  - One codec name per line, plain text manifest style.
- **Dependencies**:
  - Consumed by test code that parameterizes runs by encoding name.
  - Depends on codec availability in Qt/text decoding stack on test platform.
- **Integration role**:
  - Drives cross-encoding coverage for parsing/serialization paths in qdom tests.
  - Includes both Unicode UTF variants and a non-UTF multibyte encoding (`gb18030`) to catch broader decoding issues.
- **Risks**:
  - Platform/build differences in codec support can cause environment-dependent test failures.
  - UTF endianness variants (`utf-16be/le`) can expose BOM/endianness handling defects.
- **Study notes**:
  - Useful anchor file when tracing encoding-related test failures: confirms intended supported set for this test suite.


