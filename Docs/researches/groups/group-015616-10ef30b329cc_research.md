### FILE: `ibm86n01.xml`
- **Purpose:** Negative XML conformance case (`not-wf`) verifying that a processing-instruction target (PI target) using `#x4CFF` is rejected.
- **Important symbols/config:**
  - `<!DOCTYPE animal [...]>` with internal subset.
  - `<!ELEMENT animal ANY>` keeps document structure minimal.
  - PI: `<?䳿 ... ?>` where target starts with U+4CFF (comment says illegal for this production set).
- **Dependencies:** Parsed by Qt `qxmlstream` XML-Test-Suite harness under `P86`; depends on XML Name/PI target character-class validation.
- **Integration role:** Guards boundary behavior for ideographic name-start ranges in PI targets; should produce a well-formedness error.
- **Risks:** Parser using different XML edition/Unicode range tables could misclassify this as valid.
- **Study notes:** U+4CFF is just below classic ideographic lower bound U+4E00, so this is a lower-bound exclusion test.

### FILE: `ibm86n02.xml`
- **Purpose:** Negative conformance case for PI target with `#x9FA6`, expected invalid.
- **Important symbols/config:**
  - Same minimal DOCTYPE/element scaffold.
  - PI target begins with `龦` (U+9FA6), annotated as illegal.
- **Dependencies:** Same `qxmlstream` conformance path; relies on strict PI target name checks.
- **Integration role:** Upper-bound boundary test for ideographic PI-target validity.
- **Risks:** Off-by-one bugs in character-range checks may wrongly accept U+9FA6.
- **Study notes:** U+9FA6 is immediately above the historical upper bound U+9FA5, making it a precise boundary probe.

### FILE: `ibm86n03.xml`
- **Purpose:** Negative case ensuring PI target with `#x3008` is rejected.
- **Important symbols/config:**
  - Minimal DTD + root element.
  - PI target `〈` (U+3008), marked illegal.
- **Dependencies:** XML parser’s Name/PITarget character classification in conformance mode.
- **Integration role:** Tests exclusion around singleton-allowed CJK marker values in PI target rules.
- **Risks:** Broad “CJK punctuation allowed” assumptions may incorrectly permit this code point.
- **Study notes:** U+3008 is near U+3007 (historically special-cased), so this checks that nearby punctuation is not over-accepted.

### FILE: `ibm86n04.xml`
- **Purpose:** Negative case for PI target with `#x302A`, expected invalid.
- **Important symbols/config:**
  - Same compact DOCTYPE + `animal` element.
  - PI target `〪` (U+302A), annotated illegal.
- **Dependencies:** Conformance harness + parser’s PI target lexical validation.
- **Integration role:** Boundary test for the end of the `#x3021-#x3029` ideographic numeric range.
- **Risks:** Range-end handling bugs (inclusive/exclusive mistakes) could accept U+302A.
- **Study notes:** U+302A is just above allowed U+3029 in older XML name rules; strong off-by-one detector.
