### `ibm28v01.xml`
**Purpose**  
Minimal valid XML + inline DTD case for IBM XML Test Suite `P28`; validates that an empty element declaration and empty-element instance parse cleanly.

**Important symbols/configuration**  
- XML declaration: `version="1.0"`, `encoding='UTF-8'`  
- Internal subset: `<!ELEMENT animal EMPTY>`  
- Document element instance: `<animal/>`

**Dependencies**  
- Self-contained; no external DTD/entities.

**Integration role**  
- Baseline “valid” fixture used by Qt `qxmlstream` XML conformance tests to ensure core DTD handling is correct in the simplest path.

**Risks**  
- Very low complexity; mainly guards regressions in internal subset parsing and EMPTY content-model enforcement.

**Study notes**  
- Good control sample before more complex `P28` fixtures.

---

### `ibm28v02.dtd`
**Purpose**  
External DTD fragment defining the root content model for `animal`.

**Important symbols/configuration**  
- `<!ELEMENT animal (cat|tiger|leopard)+>` requires one-or-more children from the choice set.

**Dependencies**  
- Referenced by `ibm28v02.xml` as system DTD.

**Integration role**  
- Verifies external subset loading and root content-model validation.

**Risks**  
- If external subset resolution is disabled/misconfigured, downstream test semantics change.

**Study notes**  
- Pairs with internal subset declarations in `ibm28v02.xml` to exercise combined DTD processing.

---

### `ibm28v02.txt`
**Purpose**  
System resource target for NOTATION declaration in `ibm28v02.xml`.

**Important symbols/configuration**  
- Plain text payload: `This is an animal!`

**Dependencies**  
- Referenced indirectly via `<!NOTATION animal_class SYSTEM "ibm28v02.txt">`.

**Integration role**  
- Exercises parser acceptance of notation system identifiers pointing to local resources.

**Risks**  
- File path/URI resolution differences across environments may affect behavior if parser tries to resolve aggressively.

**Study notes**  
- Content itself is not structurally parsed as XML; significance is in reference wiring.

---

### `ibm28v02.xml`
**Purpose**  
Comprehensive valid `P28` fixture testing internal+external subset interplay, parameter-entity expansion, declarations ordering, PI/comment acceptance in DTD, and element/attribute validation.

**Important symbols/configuration**  
- External subset: `SYSTEM "ibm28v02.dtd"`  
- Internal subset declarations include:  
  - `<!NOTATION animal_class SYSTEM "ibm28v02.txt">`  
  - General entity: `forcat`  
  - Element declarations: `tiger`, `cat`, plus PE-generated `small`, `leopard`, `big`  
  - Attribute-list declaration via PE: `<!ATTLIST tiger color CDATA #REQUIRED>`  
  - Processing instruction and comment inside DTD subset  
- Instance checks exercised:  
  - `&forcat;` expansion in `<cat>`  
  - Required `tiger@color` present  
  - `leopard` containing `<small/>` and `<big/>` consistent with generated declarations

**Dependencies**  
- Requires `ibm28v02.dtd` and references `ibm28v02.txt` (notation system ID).  
- Depends on correct parameter entity expansion semantics in DTD parser.

**Integration role**  
- High-value conformance case in Qt `qxmlstream` suite for DTD grammar production coverage (`P28` bucket) beyond trivial parsing.

**Risks**  
- Potential parser divergence on:  
  - PE expansion order/timing  
  - Mixed external/internal subset processing  
  - Handling of PI/comments within DTD  
- Security-sensitive parser modes (external resource restrictions) can alter outcomes if test harness settings differ.

**Study notes**  
- Useful for diagnosing regressions where “valid” DTD docs fail only when declarations are PE-generated or split across subsets.
