### `ibm32n01.xml`
**Purpose:** Negative XML well-formedness case for XML declaration `SDDecl` syntax.  
**Important symbols/config:** `<?xml version="1.0"standalone="yes" ?>` omits required space before `standalone` (comment says “Missing a S”, but effective issue is malformed declaration tokenization).  
**Dependencies:** Internal DTD subset declares `animal` as `EMPTY`; no external file.  
**Integration role:** Parser should reject this early in XML declaration parsing in Qt’s `qxmlstream` conformance tests (`not-wf/P32`).  
**Risks:** Misleading inline comment vs actual lexical failure can confuse debugging.  
**Study notes:** Compare parser error position handling around declaration attributes immediately after `version`.

---

### `ibm32n02.xml`
**Purpose:** Negative case for malformed `standalone` assignment.  
**Important symbols/config:** `standalone"yes"` is missing `=` in XML declaration (`SDDecl` invalid).  
**Dependencies:** Internal DTD subset only.  
**Integration role:** Ensures strict grammar enforcement for XML declaration pseudo-attributes.  
**Risks:** Parsers with lenient recovery might accept invalid prolog forms incorrectly.  
**Study notes:** Useful to verify exact error classification for “expected `=` after pseudo-attribute name”.

---

### `ibm32n03.xml`
**Purpose:** Negative case for case-sensitive XML declaration keyword.  
**Important symbols/config:** Uses `Standalone` instead of required lowercase `standalone`.  
**Dependencies:** Internal DTD subset only.  
**Integration role:** Confirms parser treats declaration keywords as case-sensitive per XML spec.  
**Risks:** Implementations that normalize names case-insensitively may fail this test.  
**Study notes:** Distinguish keyword case rules in declaration vs element/attribute name handling.

---

### `ibm32n04.xml`
**Purpose:** Negative case for invalid `standalone` value casing.  
**Important symbols/config:** `standalone="Yes"` (capital Y) instead of exact `yes`/`no`.  
**Dependencies:** Internal DTD subset only.  
**Integration role:** Validates literal-value constraints of `SDDecl`.  
**Risks:** Parsers that lowercase values before validation may wrongly accept.  
**Study notes:** Check whether error is reported as invalid token/value, not generic declaration failure.

---

### `ibm32n05.xml`
**Purpose:** Negative case for invalid `standalone` value casing.  
**Important symbols/config:** `standalone="YES"` invalid (must be lowercase).  
**Dependencies:** Internal DTD subset only.  
**Integration role:** Another casing variant to prevent partial-case acceptance bugs.  
**Risks:** Duplicate-like cases can be skipped by overly deduplicated test selection.  
**Study notes:** Keep alongside `Yes`/`No` variants to confirm exhaustive value checks.

---

### `ibm32n06.dtd`
**Purpose:** External DTD used by standalone-related negative tests.  
**Important symbols/config:** Declares `<!ELEMENT animal EMPTY>`.  
**Dependencies:** Referenced by `ibm32n06.xml`/`ibm32n07.xml`.  
**Integration role:** Provides external subset presence while testing `standalone` lexical validity.  
**Risks:** Path/fixture resolution failures can mask intended parser errors.  
**Study notes:** Ensure harness resolves relative SYSTEM identifiers from test file location.

---

### `ibm32n06.xml`
**Purpose:** Negative case for invalid `standalone` value with external subset present.  
**Important symbols/config:** `standalone="No"` (invalid case), DOCTYPE `SYSTEM "ibm32n06.dtd"`.  
**Dependencies:** External file `ibm32n06.dtd`.  
**Integration role:** Confirms parser rejects declaration before/independent of downstream DTD semantics.  
**Risks:** If external loading is disabled, test should still fail for declaration value alone.  
**Study notes:** Good for separating prolog lexical validation from external entity processing settings.

---

### `ibm32n07.xml`
**Purpose:** Negative case for uppercase invalid standalone value.  
**Important symbols/config:** `standalone="NO"` invalid; references `ibm32n06.dtd`.  
**Dependencies:** `ibm32n06.dtd`.  
**Integration role:** Companion to `ibm32n06.xml` for case-variant coverage.  
**Risks:** Same as above; parser recovery could continue unexpectedly.  
**Study notes:** Verify identical failure class across `No` and `NO`.

---

### `ibm32n08.xml`
**Purpose:** Negative case for malformed ordering/syntax in `SDDecl`.  
**Important symbols/config:** `standalone"Yes"= ?>` has broken order and invalid token/value casing.  
**Dependencies:** Internal DTD subset only.  
**Integration role:** Stress case for parser robustness against heavily malformed declaration fragments.  
**Risks:** Error messages may vary widely; brittle assertions if tests expect exact text.  
**Study notes:** Prefer asserting failure type/location bounds rather than message string.

---

### `ibm32n09.dtd`
**Purpose:** External entity declaration fixture for standalone constraint test.  
**Important symbols/config:** `<!ENTITY animal_content "This is a yellow tiger">`.  
**Dependencies:** Referenced by `ibm32n09.xml`.  
**Integration role:** Supplies non-predefined general entity from external subset.  
**Risks:** Missing file can produce wrong failure reason in harness output.  
**Study notes:** Entity name `animal_content` is central to WFC violation in paired XML.

---

### `ibm32n09.xml`
**Purpose:** Negative case for standalone document constraints with external entity usage.  
**Important symbols/config:**  
- XML declaration: `standalone="yes"`  
- External DTD: `SYSTEM "ibm32n09.dtd"`  
- Internal subset element declaration  
- Document content references `&animal_content;` from external subset  
**Dependencies:** `ibm32n09.dtd` (defines `animal_content`).  
**Integration role:** Tests well-formedness/standalone rule interaction: standalone `yes` forbids dependence on external declarations (beyond predefined entities).  
**Risks:** Behavior can differ if parser is configured not to read external entities; harness must enforce configuration consistent with test intent.  
**Study notes:** This is a semantic standalone constraint check, not just lexical XML declaration validation.
