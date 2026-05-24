# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P09/student.dtd

Source group: `group-015641-ceb16edc8b78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `ibm09v01.xml` (`.../P09/ibm09v01.xml`)
- **Purpose:** Valid-case test for a general entity with an empty replacement text.
- **Important symbols/config:** Internal DTD defines `<!ENTITY FullName "">`; content uses `&FullName;` inside `<student>`.
- **Dependencies:** Self-contained; no external DTD.
- **Integration role:** Confirms parser accepts empty entity value and expands it without error.
- **Risks:** Incorrect parser implementations may treat empty entity declarations as missing/invalid.
- **Study notes:** Expected expanded text is effectively `My Name is .` (with surrounding literal spaces/punctuation preserved).

## `ibm09v02.xml` (`.../P09/ibm09v02.xml`)
- **Purpose:** Baseline valid entity expansion with non-empty literal value.
- **Important symbols/config:** `<!ENTITY FullName "SnowMan">`, used as `&FullName;`.
- **Dependencies:** Self-contained internal subset.
- **Integration role:** Basic control case for general entity substitution in element character data.
- **Risks:** Minimal; mostly checks standard replacement and tokenization in text nodes.
- **Study notes:** Useful comparator against `ibm09v01.xml` (empty vs non-empty replacement behavior).

## `ibm09v03.dtd` (`.../P09/ibm09v03.dtd`)
- **Purpose:** External DTD testing parameter-entity indirection inside entity value declarations.
- **Important symbols/config:** `%FullName` parameter entity (`"first , last"`) and general entity `Name` defined as `"%FullName;"`.
- **Dependencies:** Intended to be loaded by `ibm09v03.xml`.
- **Integration role:** Verifies PEReference expansion during DTD processing, then general-entity use in document content.
- **Risks:** PE expansion phase/order bugs can cause unresolved `Name` or wrong literal output.
- **Study notes:** Distinguishes parameter entities (`%...;`, DTD-level) from general entities (`&...;`, content-level).

## `ibm09v03.xml` (`.../P09/ibm09v03.xml`)
- **Purpose:** Document exercising external DTD-defined `&Name;`.
- **Important symbols/config:** `<!DOCTYPE student SYSTEM "ibm09v03.dtd">`; content includes `&Name;`.
- **Dependencies:** Requires resolving `ibm09v03.dtd`.
- **Integration role:** End-to-end test for external subset loading + entity replacement chain.
- **Risks:** If external entity loading is disabled in harness/runtime, this case can fail despite valid source.
- **Study notes:** Expected replacement from DTD chain is `first , last`.

## `ibm09v04.xml` (`.../P09/ibm09v04.xml`)
- **Purpose:** Valid test for general entity referencing another general entity in internal subset.
- **Important symbols/config:** `RealName="SnowMan"` and `FullName="&RealName;"`, then `&FullName;` in content.
- **Dependencies:** Self-contained.
- **Integration role:** Checks recursive/indirect entity expansion across internal general entities.
- **Risks:** Parsers with incomplete multi-step expansion may leave intermediate reference unresolved.
- **Study notes:** Useful for verifying expansion depth handling without involving external DTDs.

## `ibm09v05.xml` (`.../P09/ibm09v05.xml`)
- **Purpose:** Mixed internal+external subset test for combined references in an externally defined entity.
- **Important symbols/config:** External DTD `student.dtd`; internal subset declares `Age`, `Status`, and parameter entity `%FullName`; content uses `&combine;`.
- **Dependencies:** Requires `student.dtd`; also relies on interaction between internal declarations and external entity value.
- **Integration role:** Stress case for entity replacement across declaration boundaries and multiple reference types.
- **Risks:** High parser-compatibility risk around PE/general-entity scope and when internal subset declarations become visible to external subset processing.
- **Study notes:** This is the most integration-heavy file in the group; good candidate when debugging subset precedence/order issues.

## `student.dtd` (`.../P09/student.dtd`)
- **Purpose:** Defines composite general entity `combine` with many repeated references.
- **Important symbols/config:** `<!ENTITY combine "... %FullName; ... &Age; ... &Status; ...">` mixes parameter-entity and general-entity references repeatedly.
- **Dependencies:** Expects `%FullName`, `&Age;`, `&Status;` to be declared by the including document (`ibm09v05.xml`).
- **Integration role:** External declaration used to validate complex expansion sequence and repeated substitutions.
- **Risks:** Reference-resolution order is critical; if parser enforces stricter visibility/timing differently, expansion may break.
- **Study notes:** Good for testing buffer/concatenation correctness due to long replacement text and repeated tokens.

