## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P77/ibm77n01.ent`
- **Purpose**: Negative test entity payload for XML well-formedness (path `not-wf/P77`), targeting malformed `TextDecl`.
- **Important symbols/config**: Starts with `<?xml encoding="UTF8" version="1.0" ?>`; attributes are in wrong order for a `TextDecl` (`encoding` appears before `version`).
- **Dependencies**: Loaded as an external general entity by `ibm77n01.xml`.
- **Integration role**: Supplies the failing content that the parser must reject when entity expansion occurs.
- **Risks**: Parser might incorrectly accept XML declaration ordering in external entity context.
- **Study notes**: `UTF8` spelling (without hyphen) may also exercise encoding-name handling, but the explicit comment indicates ordering is the intended failure.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P77/ibm77n01.xml`
- **Purpose**: Driver document that references malformed external general entity `ibm77n01.ent`.
- **Important symbols/config**: `<!ENTITY aExternal SYSTEM "ibm77n01.ent">` and `<root>&aExternal;</root>`.
- **Dependencies**: Requires external entity resolution and DTD processing.
- **Integration role**: Ensures failure is triggered during general entity replacement in element content.
- **Risks**: If external entities are disabled in harness configuration, this case may not exercise the intended parser path.
- **Study notes**: Minimal root/ATTLIST keeps focus on entity TextDecl parsing, not content model complexity.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P77/ibm77n02.ent`
- **Purpose**: Negative external entity case for malformed declaration keyword.
- **Important symbols/config**: Uses `<?XML encoding="UTF8"?>` (uppercase `XML`) with comment marking wrong keyword.
- **Dependencies**: Referenced by `ibm77n02.xml` as an external general entity.
- **Integration role**: Verifies case sensitivity of declaration target in external parsed entity text declaration context.
- **Risks**: A permissive parser could normalize case and accept invalid declaration forms.
- **Study notes**: Keeps payload simple (`ANY CONTENT`) so failure attribution stays on declaration syntax.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P77/ibm77n02.xml`
- **Purpose**: Harness document for `ibm77n02.ent` malformed keyword scenario.
- **Important symbols/config**: Declares `aExternal` system entity and expands it in `<root>`.
- **Dependencies**: DTD + external entity loader.
- **Integration role**: Same execution path as `ibm77n01.xml`, but isolates a different P77 failure mode.
- **Risks**: Shared structure with other tests means harness bugs could mask per-entity distinctions.
- **Study notes**: Useful pairwise comparison with `ibm77n01.xml` to confirm parser error specificity.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P77/ibm77n03.ent`
- **Purpose**: Negative parameter-entity payload with malformed `TextDecl` termination.
- **Important symbols/config**: `<?xml encoding="UTF-8">` missing `?>`; comment notes wrong closing sequence.
- **Dependencies**: Injected as external **parameter** entity by `ibm77n03.xml`.
- **Integration role**: Tests parser behavior in DTD context (parameter entity expansion), not element content.
- **Risks**: DTD parser and document parser may have different error handling; this catches DTD-side gaps.
- **Study notes**: Empty body after malformed declaration emphasizes immediate declaration parsing failure.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P77/ibm77n03.xml`
- **Purpose**: DTD-focused driver for malformed external parameter entity.
- **Important symbols/config**: `<!ENTITY % pExternal SYSTEM "ibm77n03.ent">` then `%pExternal;` inside internal subset.
- **Dependencies**: Parameter entity expansion in DTD subset processing.
- **Integration role**: Validates that malformed external declaration is caught before normal document parsing.
- **Risks**: If parser skips external parameter entities for security/config reasons, expected failure may not occur.
- **Study notes**: `<root/>` is trivial; test stress is entirely in DTD resolution phase.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P77/ibm77n04.ent`
- **Purpose**: Negative test for unterminated `TextDecl`.
- **Important symbols/config**: Starts `<?xml encoding="UTF-8"` and never closes (`?>` missing).
- **Dependencies**: Consumed as external parameter entity by `ibm77n04.xml`.
- **Integration role**: Complements `ibm77n03.ent` with a related but distinct closing-error shape.
- **Risks**: Some parsers may produce generic EOF errors without precise classification; useful for robustness checks.
- **Study notes**: Whitespace/newlines after the broken declaration can reveal EOF-handling differences.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P77/ibm77n04.xml`
- **Purpose**: Driver for unterminated external parameter entity declaration case.
- **Important symbols/config**: Declares `% pExternal` as system entity `ibm77n04.ent` and expands `%pExternal;`.
- **Dependencies**: External parameter entity resolution during DTD parse.
- **Integration role**: Confirms parser rejects incomplete text declarations in external PE input stream.
- **Risks**: Execution depends on test harness enabling DTD external subset/PE processing.
- **Study notes**: Together with `ibm77n03.xml`, this distinguishes “bad closing token” vs “missing close entirely” failure paths.
