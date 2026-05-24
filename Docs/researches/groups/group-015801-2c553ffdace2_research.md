### `ibm51v01.xml`
**Purpose**
- Valid XML conformance sample for IBM P51: exercises mixed-content element declarations in an internal DTD subset.

**Important symbols/configuration**
- Internal DTD declares `root` and elements `a`..`i`.
- Mixed-content forms intentionally vary spacing/syntax:
  - `(#PCDATA)*`, `( #PCDATA)*`, `(#PCDATA|c)*`, `(#PCDATA|c| b|a)*`, etc.
- Instance content uses `a`, `b`, `c`, `d`, `e`; `d` and `e` include child elements consistent with mixed models.

**Dependencies**
- Self-contained (no external DTD).

**Integration role**
- Baseline “valid” test input in Qt’s XML conformance corpus for parser handling of mixed-content declarations.

**Risks**
- If test harness/parser ignores DTD validity constraints, this may only verify well-formedness, not VC behavior.

**Study notes**
- Useful for checking tolerance of whitespace/token formatting in content models and acceptance of `#PCDATA`-mixed groups.

---

### `ibm51v02.dtd`
**Purpose**
- External DTD variant of P51 focused on parameter-entity (PE) expansion and proper PE nesting inside content models.

**Important symbols/configuration**
- PE chain:
  - `%mixed0` = `(#PCDATA|c)*`
  - `%mixed1` = `%mixed0;`
  - `%mixed1.5` = `c| b`
  - `%mixed2` = `( #PCDATA )`
- Element declarations consume PEs:
  - `<!ELEMENT d %mixed1; >`
  - `<!ELEMENT e (#PCDATA| %mixed1.5; |a)* >`
  - `<!ELEMENT i %mixed2; >`

**Dependencies**
- Referenced by `ibm51v02.xml`.

**Integration role**
- Supplies external grammar to validate PE substitution/nesting behavior expected by P51 tests.

**Risks**
- Parsers with restricted external subset/entity handling may not exercise intended PE logic.

**Study notes**
- Good target for verifying tokenizer/parser behavior when PE boundaries occur inside mixed-content groups.

---

### `ibm51v02.xml`
**Purpose**
- Valid XML instance that pairs with `ibm51v02.dtd` to test P51 VC: Proper Group/PE Nesting.

**Important symbols/configuration**
- `<!DOCTYPE root SYSTEM "ibm51v02.dtd" [ <!ELEMENT root ANY> ]>` combines external subset with internal `root` declaration.
- Content mirrors `ibm51v01.xml` (`a`..`e` usage, mixed child/text patterns).

**Dependencies**
- Requires local resolution of `ibm51v02.dtd` via relative `SYSTEM` identifier.

**Integration role**
- End-to-end test case for DTD loading + PE-expanded content-model validation in XML conformance runs.

**Risks**
- External DTD resolution/path or secure-processing settings can cause false negatives/skips unrelated to P51 semantics.

**Study notes**
- Compare behavior against `ibm51v01.xml` to isolate effects of external DTD + PE indirection versus inline declarations.
