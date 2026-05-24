## `E18.xml` — `.../errata-2e/out/E18.xml`
- **Purpose**: Golden output sample containing a resolved text node: `<foo>entity from main dir, right!</foo>`.
- **Important symbols/configuration**: Single `foo` element; text strongly suggests external/entity resolution behavior was exercised upstream.
- **Dependencies**: Depends on the paired XML-Test-Suite input case (not shown here) and the test harness comparing parser output to this expected file.
- **Integration role**: Acts as an expected-result fixture for `qxmlstream` conformance regression checks in Qt’s XML serialization tests.
- **Risks**: If entity/path resolution rules change, this fixture may fail even when parser behavior is intentionally updated; wording is exact-match sensitive.
- **Study notes**: Compare with corresponding `in/` or source test vector to confirm which entity (internal vs external) is being validated.

## `E19.xml` — `.../errata-2e/out/E19.xml`
- **Purpose**: Expected output fixture with normalized/resolved mixed text: `<foo>hello ! goodbye</foo>`.
- **Important symbols/configuration**: `foo` wrapper and exact spacing around `!` are likely significant for tokenization/entity-substitution expectations.
- **Dependencies**: Upstream test case definition and byte-for-byte output comparison in Qt auto tests.
- **Integration role**: Verifies text-content correctness in `qxmlstream` when handling edge-case content composition.
- **Risks**: Whitespace normalization differences across parser logic can cause fragile failures; punctuation adjacency is a common regression point.
- **Study notes**: Validate whether `!` originates from literal text vs entity expansion by reading the paired source case.

## `E24.xml` — `.../errata-2e/out/E24.xml`
- **Purpose**: Expected output for escaping-sensitive content: `<foo>You can use ]]&gt; or ]]&gt;</foo>`.
- **Important symbols/configuration**: The `]]&gt;` sequence is central; it represents escaped `]]>` text in element content.
- **Dependencies**: Relies on parser/serializer rules for handling the CDATA terminator-like sequence safely as character data.
- **Integration role**: Conformance guard for XML escaping correctness in Qt stream parsing/serialization behavior.
- **Risks**: Incorrect unescaping/escaping around `]]>` can produce invalid XML or semantic text changes; highly regression-prone edge case.
- **Study notes**: Check related errata test descriptions for exact rule being exercised (likely CDATA boundary/escaped terminator handling).
