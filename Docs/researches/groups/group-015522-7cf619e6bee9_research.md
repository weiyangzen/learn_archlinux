## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P30/ibm30n01.dtd`

- **Purpose**: External DTD fixture intentionally crafted to be invalid for XML well-formedness rule coverage (`not-wf`, `P30` case).
- **Important symbols/configuration**:
  - `<!ELEMENT animal EMPTY>` defines `animal` as empty.
  - `<?xml version="1.0" encoding="UTF-8" ?>` appears **after** markup in the external subset.
  - Comment explicitly states the defect: wrong ordering of `extSubsetDecl` and `TextDecl`.
- **Dependencies**:
  - Consumed by paired XML document `ibm30n01.xml` via `SYSTEM` identifier.
  - Evaluated by XML parser behavior in Qt `qxmlstream` tests.
- **Integration role**:
  - Negative test input to ensure parser rejects external DTDs where text declaration placement/order is invalid.
- **Risks / edge cases**:
  - A permissive parser might accept this, causing standards-compliance regression to go unnoticed.
  - Encoding declaration location can be mishandled by parser implementations if external entity parsing is lax.
- **Study notes**:
  - This case is about declaration ordering in external subsets, not element-model correctness (the element declaration itself is straightforward).

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P30/ibm30n01.xml`

- **Purpose**: Driver XML document that triggers parsing of the malformed external DTD fixture.
- **Important symbols/configuration**:
  - `<!DOCTYPE animal SYSTEM "ibm30n01.dtd">` binds document to the invalid external subset.
  - `<animal/>` is otherwise minimal and valid instance content.
  - Comment repeats expected failure reason (wrong extSubsetDecl/TextDecl order in external DTD).
- **Dependencies**:
  - Direct runtime dependency on `ibm30n01.dtd`.
  - Used within Qt XML conformance test harness for `qxmlstream`.
- **Integration role**:
  - Entry-point test file for this negative conformance scenario; parser should fail while processing external DTD, not document body.
- **Risks / edge cases**:
  - If external DTD loading is disabled in some test modes, this case could become a false pass (failure path not exercised).
- **Study notes**:
  - Useful as a minimal repro: document body is intentionally trivial so failure attribution stays on DTD parsing order rules.
