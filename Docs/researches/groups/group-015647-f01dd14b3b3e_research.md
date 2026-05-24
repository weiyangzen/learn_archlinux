### `ibm10v01.xml`
**Purpose**: Valid-output fixture for Qt `qxmlstream` XML conformance tests (IBM suite, `valid/P10/out`), exercising empty attribute values and preserved character data spacing.  
**Important symbols/configuration**: `<student>` element; `first=""`, `last=""`; text `My Name is Snow  Man. ` includes double-space before `Man` and trailing space before `</student>`.  
**Dependencies**: Consumed by the XML test harness under `qtbase/tests/auto/corelib/serialization/qxmlstream`.  
**Integration role**: Reference output used to verify parser/normalization behavior against expected valid XML result.  
**Risks**: Whitespace-sensitive comparisons may fail if test code trims or normalizes text; empty attributes can be mishandled by serializers.  
**Study notes**: Check whether comparisons are lexical (exact string) or semantic (DOM/value-based).

### `ibm10v02.xml`
**Purpose**: Same fixture pattern as `ibm10v01.xml`; likely paired with a different input encoding/markup variant producing identical normalized output.  
**Important symbols/configuration**: Identical structure/content to `ibm10v01.xml`.  
**Dependencies**: Same qxmlstream XML conformance harness.  
**Integration role**: Confirms multiple valid inputs converge to the same canonical output.  
**Risks**: Duplicate-expected files can hide differences unless input-side cases are reviewed.  
**Study notes**: Compare corresponding non-`out` test input file to understand what variation this output is validating.

### `ibm10v03.xml`
**Purpose**: Valid-output fixture testing apostrophe handling in attribute/value content.  
**Important symbols/configuration**: `first="Snow'"`, `last="Man"`; text `My Name is Snow Man'. ` with apostrophe near punctuation.  
**Dependencies**: qxmlstream parser/entity handling and output comparator.  
**Integration role**: Verifies literal apostrophe is preserved correctly in both attribute and character data contexts.  
**Risks**: Incorrect escaping logic may over-escape `'` in double-quoted attributes or alter punctuation adjacency.  
**Study notes**: Cross-check against input to see whether apostrophe came from character/entity reference.

### `ibm10v04.xml`
**Purpose**: Valid-output fixture testing `&quot;` entity handling.  
**Important symbols/configuration**: `first="Snow&quot;"`; text `My Name is Snow Man&quot;. ` keeps quote entity in output form.  
**Dependencies**: Entity parsing/serialization path in qxmlstream tests.  
**Integration role**: Ensures quote entities are accepted and represented as expected in output fixture comparisons.  
**Risks**: Mismatch between decoded-character vs entity-literal expectations can cause false failures.  
**Study notes**: Determine whether harness compares parsed value (`"`) or serialized text (`&quot;`) at this stage.

### `ibm10v05.xml`
**Purpose**: Valid-output fixture checking literal semicolon-containing token in attribute text.  
**Important symbols/configuration**: `last="mylast;"` appears as plain text (not an entity reference).  
**Dependencies**: Attribute value scanner and XML validity rules for ordinary characters.  
**Integration role**: Guards against parser incorrectly treating `name;` as an entity without leading `&`.  
**Risks**: Naive entity detection could misparse or reject legal literal content.  
**Study notes**: Useful case for lexer boundary checks around `&...;` recognition.

### `ibm10v06.xml`
**Purpose**: Valid-output fixture confirming multi-word attribute value handling.  
**Important symbols/configuration**: `last="Snow Man"` contains internal space; text content is straightforward sentence with trailing space.  
**Dependencies**: Attribute normalization behavior in parser (space preservation within quoted values).  
**Integration role**: Baseline case for plain space-separated tokens in attribute values.  
**Risks**: Over-normalization or trimming in serializers/comparators could alter attribute value.  
**Study notes**: Compare with XML 1.0 attribute normalization expectations for non-tokenized attributes.

### `ibm10v07.xml`
**Purpose**: Complex valid-output fixture stress-testing long attribute/text strings with repeated tokens, numerals, doubled punctuation, and literal `mymiddle;` substrings.  
**Important symbols/configuration**:  
`first="Full Name Snow 1 and Man Snow and Snow mymiddle;. Man Snow and Snow mymiddle;. c"`  
`last="Man Snow and Snow mymiddle;."`  
Text includes `...mymiddle;.. ` (double period).  
**Dependencies**: Robust text buffering, punctuation preservation, and exact comparison logic.  
**Integration role**: High-noise regression case for parser stability and no unintended normalization.  
**Risks**: Subtle whitespace/punctuation drift; mistaken entity interpretation of `mymiddle;`; truncation in long strings.  
**Study notes**: Good candidate for byte-exact golden comparison rather than human-normalized assertions.

### `ibm10v08.xml`
**Purpose**: Variant of the complex case adding explicit `&quot;` entities inside a long attribute.  
**Important symbols/configuration**:  
`first="Full Name Snow and &quot;Man Snow and Snow mymiddle;.&quot; Man Snow and Snow mymiddle;."`  
`last="Man Snow and Snow mymiddle;."`  
Text mirrors v07-style phrase.  
**Dependencies**: Combined handling of long attributes plus embedded quote entities.  
**Integration role**: Validates entity correctness in complex, punctuation-heavy attribute payloads.  
**Risks**: Mixed literal/entity content increases chance of mis-escape or double-decoding bugs.  
**Study notes**: Compare behavior vs `ibm10v07.xml` to isolate impact of quote-entity insertion in otherwise similar structure.
