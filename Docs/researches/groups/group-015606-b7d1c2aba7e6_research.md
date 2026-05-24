### [ibm80n01.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P80/ibm80n01.xml)
- Purpose: Negative XML conformance case for `EncodingDecl` syntax (XML declaration), marked `not-wf`.
- Important symbols/configuration: `<?xml version="1.0"encoding="UTF-8"?>` (missing required whitespace before `encoding`), plus minimal `DOCTYPE`, `ELEMENT`, and `ATTLIST` scaffolding.
- Dependencies: XML parser behavior against XML 1.0 declaration grammar; Qt `qxmlstream` test harness likely expects a well-formedness failure.
- Integration role: Guards against permissive tokenization in XML declaration parsing.
- Risks: A lenient parser may accept this and break standards compliance; stricter parser should fail early before document body handling.
- Study notes: Defect is purely lexical/separator-level in prolog; payload structure is intentionally simple.

### [ibm80n02.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P80/ibm80n02.xml)
- Purpose: Negative case for missing `=` in `encoding` pseudo-attribute.
- Important symbols/configuration: `<?xml version="1.0" encoding "UTF-8"?>` (`encoding` present but no `Eq` token).
- Dependencies: XML declaration parser must enforce `Name Eq AttValue` form.
- Integration role: Verifies parser rejects malformed pseudo-attributes rather than recovering.
- Risks: Error-recovery heuristics could accidentally normalize this, causing non-conformant acceptance.
- Study notes: Targets grammar token presence (`Eq`), not encoding value validity.

### [ibm80n03.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P80/ibm80n03.xml)
- Purpose: Negative case for missing encoding name/value.
- Important symbols/configuration: `<?xml version="1.0" encoding= ?>` (`Eq` exists, but no `EncName` / quoted value).
- Dependencies: XML declaration value parsing and quoted attribute-value enforcement.
- Integration role: Ensures parser reports incomplete declaration rather than continuing.
- Risks: If parser tolerates empty/blank encoding assignment, downstream character decoding behavior becomes undefined.
- Study notes: Useful for distinguishing “missing token” vs “empty value” diagnostics.

### [ibm80n04.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P80/ibm80n04.xml)
- Purpose: Negative ordering test for XML declaration components.
- Important symbols/configuration: `<?xml version="1.0" "UTF-8"encoding=?>` places string literal before pseudo-attribute name and malformed assignment order.
- Dependencies: Strict ordering/shape rules for XML declaration pseudo-attributes.
- Integration role: Catches parsers that only scan for familiar tokens (`UTF-8`, `encoding`) without structural validation.
- Risks: Token-based loose parsing may misclassify malformed declarations as valid.
- Study notes: Compound malformed case (wrong order + missing proper value quoting/placement).

### [ibm80n05.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P80/ibm80n05.xml)
- Purpose: Another ordering error variant for declaration parsing robustness.
- Important symbols/configuration: `<?xml version="1.0" "UTF-8"=encoding?>` reverses expected `encoding="UTF-8"` pattern.
- Dependencies: XML declaration grammar validation, especially pseudo-attribute name/value ordering.
- Integration role: Broadens malformed-pattern coverage so parser cannot pass by special-casing only one bad form.
- Risks: Overly tolerant parsers might reinterpret as recoverable assignment.
- Study notes: Good pair with `ibm80n04.xml` to test distinct malformed permutations.

### [ibm80n06.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P80/ibm80n06.xml)
- Purpose: Case-sensitivity negative test for XML declaration keyword.
- Important symbols/configuration: `<?xml version="1.0" Encoding="UTF-8"?>` uses `Encoding` instead of required lowercase `encoding`.
- Dependencies: XML parser must enforce exact keyword spelling/case in declaration pseudo-attributes.
- Integration role: Prevents non-standard case-insensitive handling in declaration parsing.
- Risks: Accepting case variants reduces conformance and can hide producer bugs.
- Study notes: Semantically clear and isolated; useful to confirm identifier matching rules, not value parsing.
