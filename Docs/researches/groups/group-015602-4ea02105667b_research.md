### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P78/ibm78n01.ent`

- **Purpose:** Negative external-entity fixture for XML well-formedness checks (IBM XML Test Suite, `not-wf`, `P78`).
- **Important symbols/config:**  
  - Raw text `ANY CONTENT` appears **before** `<?xml version="1.0" encoding="UTF8"?>`.  
  - This intentionally violates TextDecl placement rules for external parsed entities.
- **Dependencies:** Loaded via a SYSTEM external entity declaration from `ibm78n01.xml`.
- **Integration role:** Provides the malformed payload that should trigger parser failure when `&aExternal;` is expanded.
- **Risks:** Parser implementations that are too permissive may accept late TextDecl and miss a conformance failure.
- **Study notes:** The embedded comment documents intent: “Wrong ordering in above TextDecl”.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P78/ibm78n01.xml`

- **Purpose:** Driver document that references `ibm78n01.ent` to exercise external entity parsing error handling.
- **Important symbols/config:**  
  - Internal subset declares `<!ENTITY aExternal SYSTEM "ibm78n01.ent">`.  
  - Root content is `<root>&aExternal;</root>`, forcing entity resolution.
- **Dependencies:** Depends on `ibm78n01.ent` and parser behavior for external parsed entities.
- **Integration role:** Entry-point test case consumed by Qt’s XML stream conformance tests; expected result is **not well-formed/error**.
- **Risks:** If external entities are disabled in harness configuration, this may not execute intended failure path.
- **Study notes:** Minimal DOCTYPE setup isolates error source to external entity content.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P78/ibm78n02.ent`

- **Purpose:** Second negative external-entity fixture targeting TextDecl positioning constraints.
- **Important symbols/config:**  
  - File begins with a blank line before `<?xml version="1.0" encoding="UTF8"?>`.  
  - Comment marks this as “Extra space before TextDecl”.
- **Dependencies:** Loaded from `ibm78n02.xml` through SYSTEM external entity.
- **Integration role:** Verifies parser rejects external entity where TextDecl is not at the required start position.
- **Risks:** Some parsers normalize/ignore leading whitespace and may incorrectly pass.
- **Study notes:** Closely related to `ibm78n01.ent`, but tests a different malformed pattern (leading whitespace vs late declaration).

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P78/ibm78n02.xml`

- **Purpose:** Companion driver document for `ibm78n02.ent` malformed external entity case.
- **Important symbols/config:**  
  - Declares `aExternal` as SYSTEM `"ibm78n02.ent"`.  
  - Uses `&aExternal;` in root text content to force parse.
- **Dependencies:** Requires external file `ibm78n02.ent` and enabled external entity resolution.
- **Integration role:** Conformance regression case ensuring qxmlstream surfaces well-formedness errors from external entity TextDecl violations.
- **Risks:** Test fragility if entity loader behavior changes (e.g., security settings that skip external entities).
- **Study notes:** Structure mirrors `ibm78n01.xml`; only the external fixture differs, enabling focused rule coverage.
