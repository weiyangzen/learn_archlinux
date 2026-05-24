## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P28/ibm28n01.dtd`
- **Purpose:** Minimal external DTD used by negative `DOCTYPE` syntax tests.
- **Important symbols/configuration:** Declares `<!ELEMENT animal EMPTY>`.
- **Dependencies:** Referenced by XML files via `SYSTEM "ibm28n01.dtd"`.
- **Integration role:** Provides a valid external subset so failures in paired XML can be attributed to `doctypedecl` syntax, not DTD content.
- **Risks:** If path resolution fails, tests may fail for I/O/entity-loader reasons instead of grammar reasons.
- **Study notes:** Keep as control fixture; it is intentionally valid and tiny.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P28/ibm28n01.xml`
- **Purpose:** Not-well-formed test for missing name in `DOCTYPE`.
- **Important symbols/configuration:** `<!DOCTYPE SYSTEM "ibm28n01.dtd">` omits required root name before `SYSTEM`.
- **Dependencies:** External DTD file `ibm28n01.dtd`.
- **Integration role:** Verifies parser rejects malformed `doctypedecl` production.
- **Risks:** Some parsers may report generic DTD/doctype error; assertion should not overfit exact wording.
- **Study notes:** This targets ordering/required-token rules in XML `doctypedecl`.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P28/ibm28n02.xml`
- **Purpose:** Not-well-formed test for wrong `DOCTYPE` component order.
- **Important symbols/configuration:** `<!DOCTYPE [ ... ] animal>` places internal subset before name.
- **Dependencies:** None external; inline element declaration only.
- **Integration role:** Checks strict token ordering in doctype grammar.
- **Risks:** Multi-token malformed prefix can yield parser-position differences.
- **Study notes:** Useful for validating no permissive recovery around `[` placement.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P28/ibm28n03.xml`
- **Purpose:** Not-well-formed test for invalid order of `ExternalID`, name, and internal subset.
- **Important symbols/configuration:** `<!DOCTYPE SYSTEM "ibm28n01.dtd" animal [ ... ]>` puts name after `SYSTEM`.
- **Dependencies:** External DTD `ibm28n01.dtd`; inline `ATTLIST`.
- **Integration role:** Confirms parser enforces `DOCTYPE Name (ExternalID)? ('[' ... ']')?`.
- **Risks:** Because both external and internal subsets appear, failure stage may vary by implementation.
- **Study notes:** Good case for checking error location near `animal` token after external ID.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P28/ibm28n04.xml`
- **Purpose:** Not-well-formed test mixing multiple DTD/doctypedecl violations.
- **Important symbols/configuration:**  
  - `<!DOCTYPE aniaml [ ... ] animal>` has malformed trailing name/order.  
  - General entity reference `&generalE;` appears inside DTD markup (invalid context).  
  - Document content uses `&generalE` without semicolon.
- **Dependencies:** Internal declarations only (`ELEMENT`, general/parameter entities).
- **Integration role:** Stress test for rejecting illegal constructs in/around internal subset.
- **Risks:** Multiple independent errors can mask each other; brittle for exact error-position assertions.
- **Study notes:** Treat as “must fail” case, not a precise single-rule diagnostic case.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P28/ibm28n05.xml`
- **Purpose:** Not-well-formed test for incorrect keyword spelling/case.
- **Important symbols/configuration:** Uses `<!DOCtYPE ...>` instead of uppercase `DOCTYPE`.
- **Dependencies:** Internal subset with simple `ELEMENT` declaration.
- **Integration role:** Verifies XML keyword case sensitivity and strict lexical matching.
- **Risks:** Some error reporters may classify as unexpected markup rather than specific doctype error.
- **Study notes:** Clean lexical-negative case with otherwise simple content.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P28/ibm28n06.xml`
- **Purpose:** Not-well-formed test for bracket mismatch in internal subset.
- **Important symbols/configuration:** Opens `[` but closes doctype with `>` before `]`.
- **Dependencies:** Internal `ELEMENT` declaration.
- **Integration role:** Ensures parser tracks delimiter balancing in `doctypedecl`.
- **Risks:** Downstream parse errors may cascade after the first mismatch.
- **Study notes:** Good for validating early-fail behavior on subset closure.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P28/ibm28n07.xml`
- **Purpose:** Not-well-formed test for wrong bracket character.
- **Important symbols/configuration:** Uses `{` instead of `[` in `DOCTYPE`.
- **Dependencies:** Internal declaration exists but should not be parsed as valid subset.
- **Integration role:** Checks strict acceptance of only `[` for internal subset start.
- **Risks:** Parser may surface this as generic “invalid character in markup declaration.”
- **Study notes:** Simple delimiter-token validation case.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P28/ibm28n08.xml`
- **Purpose:** Not-well-formed test for invalid doctype opening sequence.
- **Important symbols/configuration:** `<?DOCTYPE ...>` uses processing-instruction opener `<?` instead of `<!`.
- **Dependencies:** Internal `ELEMENT` declaration text is present but in invalid wrapper.
- **Integration role:** Verifies tokenizer/parser distinction between PI and markup declaration syntax.
- **Risks:** Error classification may differ (PI parse error vs doctype parse error).
- **Study notes:** Useful lexical boundary case near XML declaration/PI grammar.
