### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P39/out/ibm39i01.xml`
- Purpose: Baseline canonical output for IBM invalid P39 case where element `a` (declared `EMPTY` in paired input DTD) incorrectly contains text.
- Important symbols/config: Uses `root`, `a`, `b`, `c`; line breaks are normalized as `&#10;`, and empty elements are serialized as explicit start/end tags.
- Dependencies: Consumed via `OUTPUT="invalid/P39/out/ibm39i01.xml"` in `finalCatalog.xml`; compared by `tst_qxmlstream.cpp` `makeCanonical()` baseline flow.
- Integration role: Confirms parser remains well-formed parseable for an `invalid` (validity-violating) document and that canonicalized output matches expected bytes.
- Risks: Sensitive to serializer/canonicalization behavior (newline/entity formatting, empty-tag style), so non-semantic output changes can fail baseline.
- Study notes: This is a validity test (VC: Element Valid), not a not-well-formed test.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P39/out/ibm39i02.xml`
- Purpose: Baseline for case where `root` has illegal character content even though paired input DTD constrains `root` to `(a,b)`.
- Important symbols/config: Text node directly under `root` is preserved; canonical output encodes newlines as `&#10;`.
- Dependencies: Referenced by catalog `ibm-invalid-P39-ibm39i02.xml` entry; validated through Qt test-suite baseline compare path.
- Integration role: Ensures nonvalidating parser accepts parse, but canonical result still reflects invalid structure for conformance regression tracking.
- Risks: Whitespace/text normalization around root-level text is fragile; parser/writer tokenization changes can trigger false diffs.
- Study notes: Good case to distinguish content-model validity errors from XML well-formedness errors.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P39/out/ibm39i03.xml`
- Purpose: Baseline for illegal mixed-content member inside `b` (paired input allows `(#PCDATA|c)*`, but includes `a`).
- Important symbols/config: Shows mixed content in `b` containing `c`, text, and disallowed `a`; canonical newline/entity handling remains central.
- Dependencies: Wired through `finalCatalog.xml` `OUTPUT` for `ibm39i03`; consumed by `makeCanonical()` comparison.
- Integration role: Detects behavior regressions where parser/token stream or canonical writer might alter mixed-content serialization.
- Risks: Mixed-content whitespace and element ordering are high-churn areas; subtle canonicalization changes break exact baseline match.
- Study notes: Demonstrates grammar-level validity violation within otherwise well-formed nesting.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P39/out/ibm39i04.xml`
- Purpose: Baseline for ANY-content edge case: paired input DTD allows `c ANY`, but nested `d` is undeclared (while `f` is declared).
- Important symbols/config: `c` contains `<f></f>` (declared) and `<d>...</d>` (undeclared); canonical form preserves both plus encoded newlines.
- Dependencies: Mapped by catalog `ibm-invalid-P39-ibm39i04.xml` to this `out` file; checked in Qt XML stream suite baseline pass.
- Integration role: Exercises DTD declaration coverage behavior in invalid-but-well-formed documents without requiring validating-parser rejection semantics.
- Risks: If DTD handling policy or canonical output strategy changes, this baseline may fail even when parser correctness is unchanged.
- Study notes: Useful for understanding XML 1.0 validity constraints around undeclared element names versus plain well-formed parsing.
