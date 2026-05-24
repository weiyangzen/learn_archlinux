### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n01.dtd](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n01.dtd)
- Purpose: Negative syntax case for XML Production 62 conditional sections.
- Important symbols/configuration: Uses `<![ include [` (lowercase `include`), then `<!ELEMENT tiger EMPTY>` and `<!ELEMENT animal ANY>`.
- Dependencies: Consumed as external subset by `ibm62n01.xml`.
- Integration role: Verifies parser treats `INCLUDE` as case-sensitive keyword and rejects wrong case.
- Risks: A non-strict parser may accept this incorrectly, weakening conformance.
- Study notes: Good probe for keyword tokenization and case handling in DTD parser state machine.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n01.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n01.xml)
- Purpose: Harness document that triggers parsing of malformed `ibm62n01.dtd`.
- Important symbols/configuration: `<!DOCTYPE animal SYSTEM "ibm62n01.dtd">`, root `<animal>`, child `<tiger/>`.
- Dependencies: Depends on external DTD resolution being enabled.
- Integration role: Should fail during DTD parse, not document body parse.
- Risks: If external DTD loading is disabled, test may not exercise intended failure path.
- Study notes: Separate “entity loading disabled” behavior from true syntax-conformance behavior.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n02.dtd](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n02.dtd)
- Purpose: Negative P62 pattern with malformed opening sequence.
- Important symbols/configuration: `<![[INCLUDE[` has an extra `[` before `INCLUDE`.
- Dependencies: Referenced by `ibm62n02.xml`.
- Integration role: Checks strict recognition of `<![INCLUDE[` structure.
- Risks: Parser error recovery could mask exact tokenization defect.
- Study notes: Useful for validating lookahead around `<![` transitions.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n02.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n02.xml)
- Purpose: Driver XML for `ibm62n02.dtd` failure.
- Important symbols/configuration: External subset system ID points to malformed DTD.
- Dependencies: DTD fetch/parse path in qxmlstream test harness.
- Integration role: Ensures malformed conditional section syntax surfaces as not-well-formed.
- Risks: Network/path resolution differences can misclassify failures as I/O instead of syntax.
- Study notes: Keep fixture path deterministic to isolate grammar failure.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n03.dtd](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n03.dtd)
- Purpose: Negative case with wrong leading delimiter before `INCLUDE`.
- Important symbols/configuration: Starts `<?[INCLUDE[` (processing-instruction opener `<?` instead of `<!`).
- Dependencies: Referenced by `ibm62n03.xml`.
- Integration role: Tests lexer distinction between PI syntax and markup declaration syntax.
- Risks: Parser may emit generic error too early, losing precision in diagnostics.
- Study notes: Good boundary test for markup opener classification.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n03.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n03.xml)
- Purpose: Minimal XML wrapper to invoke malformed DTD 03.
- Important symbols/configuration: `DOCTYPE animal SYSTEM "ibm62n03.dtd"`.
- Dependencies: External subset parse path.
- Integration role: Asserts invalid delimiter handling during DTD parse.
- Risks: If parser skips external subset, document may appear acceptable.
- Study notes: Verify test harness expects failure specifically at DTD location.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n04.dtd](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n04.dtd)
- Purpose: Negative case missing required keyword in conditional section start.
- Important symbols/configuration: Uses `<![[` where `INCLUDE`/`IGNORE` token is absent.
- Dependencies: Referenced by `ibm62n04.xml`.
- Integration role: Validates grammar requirement for explicit conditional-section keyword.
- Risks: Lenient parser may treat it as malformed but recover and continue.
- Study notes: Distinguish “missing token” from “bad delimiter” categories in parser tests.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n04.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n04.xml)
- Purpose: Execution wrapper for malformed DTD 04.
- Important symbols/configuration: External DTD reference via SYSTEM identifier.
- Dependencies: DTD parser enablement in runtime/test flags.
- Integration role: Ensures P62 missing-keyword variant is rejected.
- Risks: Error attribution may be ambiguous if parser reports generic external subset failure.
- Study notes: Keep failure assertions resilient to wording but strict on fail/pass outcome.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n05.dtd](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n05.dtd)
- Purpose: Negative case with missing `[` after `INCLUDE`.
- Important symbols/configuration: `<![INCLUDE` followed directly by element declarations, then `]]>`.
- Dependencies: Referenced by `ibm62n05.xml`.
- Integration role: Confirms parser enforces full `<![INCLUDE[` opening.
- Risks: Some parsers may mis-sync and report downstream misleading errors.
- Study notes: Useful for testing error recovery boundaries after partial keyword match.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n05.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n05.xml)
- Purpose: Loads DTD 05 to trigger syntax rejection.
- Important symbols/configuration: `DOCTYPE` links to `ibm62n05.dtd`; body is simple `<animal><tiger/></animal>`.
- Dependencies: External subset processing.
- Integration role: Keeps XML body stable while isolating DTD opening-sequence defect.
- Risks: If non-validating mode suppresses DTD parse, expected failure can be missed.
- Study notes: Run in mode where external subset is actually parsed.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n06.dtd](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n06.dtd)
- Purpose: Negative ordering test for conditional section components.
- Important symbols/configuration: Starts `<![` then declarations, then `[INCLUDE`, then `]]>`; ordering is intentionally wrong.
- Dependencies: Referenced by `ibm62n06.xml`.
- Integration role: Ensures parser requires keyword placement before subset declarations in conditional section syntax.
- Risks: Recovery may consume declarations unexpectedly and alter subsequent parser state.
- Study notes: Good case for state-machine correctness, not just token-level checks.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n06.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n06.xml)
- Purpose: Host XML for DTD 06 malformed ordering.
- Important symbols/configuration: Standard DOCTYPE + simple content.
- Dependencies: DTD resolution and parse execution.
- Integration role: Confirms ordering violations in external subset are treated as not-well-formed.
- Risks: Parser may stop at first malformed token and not cover deeper state transitions.
- Study notes: Pair with targeted unit tests if detailed diagnostic coverage is needed.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n07.dtd](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n07.dtd)
- Purpose: Negative case for missing conditional-section terminator.
- Important symbols/configuration: Opens with `<![ INCLUDE [` and element declarations but omits closing `]]>`.
- Dependencies: Referenced by `ibm62n07.xml`.
- Integration role: Tests EOF/unterminated-construct handling in DTD parser.
- Risks: Unterminated markup can cascade into broad parse failures, obscuring root cause.
- Study notes: Useful for verifying robust end-of-input checks and error location reporting.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n07.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n07.xml)
- Purpose: Invokes DTD 07 unterminated conditional section.
- Important symbols/configuration: External SYSTEM DTD reference.
- Dependencies: External subset must be loaded to hit intended failure.
- Integration role: Guards against parsers that incorrectly auto-close or tolerate unterminated DTD constructs.
- Risks: If test harness truncates/normalizes input, behavior may differ from raw parser usage.
- Study notes: Check failure remains deterministic across platforms/line-ending styles.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n08.dtd](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n08.dtd)
- Purpose: Negative closing-sequence test for conditional section.
- Important symbols/configuration: Contains `<![INCLUDE[` then closes with `]>` (missing one `]` vs required `]]>`).
- Dependencies: Referenced by `ibm62n08.xml`.
- Integration role: Verifies strict terminator matching for conditional sections.
- Risks: Parser may mis-handle near-match terminators and drift in subsequent tokenization.
- Study notes: Strong regression candidate for off-by-one bracket handling bugs.

### [sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n08.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P62/ibm62n08.xml)
- Purpose: Loads DTD 08 malformed closing sequence.
- Important symbols/configuration: `DOCTYPE animal SYSTEM "ibm62n08.dtd"`; simple test body.
- Dependencies: External subset parsing behavior in qxmlstream test environment.
- Integration role: Ensures malformed conditional-section close is rejected during conformance run.
- Risks: Comment text mentions “external subset declaration” but fixture actually tests closing token mismatch; this can mislead maintainers.
- Study notes: Keep metadata/comments aligned with actual malformed pattern to reduce triage confusion.
