## CHUNK Notes — `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/xmlconf-20010315.htm` (chunk `00002/00005`)

**Purpose**
- This chunk is catalog metadata from the XML Conformance Test Suite HTML index, not executable test logic.
- It enumerates test cases, each with:
  - XML spec section/rule references (`Sections [Rules]`)
  - `Test ID`
  - source collection (IBM, Sun, OASIS/NIST, James Clark, Fuji Xerox)
  - short expected-behavior description
- It transitions across major conformance classes: valid docs, invalid docs (VC violations), and not-well-formed docs (WFC/grammar fatal errors).

**Important symbols / structure**
- Repeated table schema: `Sections [Rules]`, `Test ID`, `Collection`, description paragraph.
- Anchor/section transitions seen:
  - `#invalid` → “3.2 Invalid XML Documents”
  - `#not-wf` → “3.3 Documents that are Not Well Formed”
- Frequent rule families covered in this chunk:
  - Encoding and external parsed entities (`4.3.2`, `4.3.3`)
  - Entity/PE expansion and declaration timing (`4.4.8`, `4.5`)
  - Notation declarations (`4.7`)
  - Prolog/XMLDecl/Standalone VC (`2.8`, `2.9`)
  - Element/content model validity (`3`, `3.2.x`)
  - Attribute/tokenized type VCs (`3.3.1`, `3.3.2`)
  - Illegal character handling (`2.2`) with large IBM series (`ibm-not-wf-P02-*`)
- Many entries explicitly say “There is an output test associated with this input file.”

**Dependencies**
- Implicit dependency on external test assets referenced by IDs: `.xml`, `.dtd`, `.ent`, and output expectation files.
- Semantic dependency on XML 1.0 spec + errata references (e.g., E2, E29/E38 remarks shown in descriptions).

**Integration role**
- Acts as a manifest/index that a harness or human can use to map case IDs to expected conformance outcomes.
- In Qt `qxmlstream` test context, this file supports coverage planning and traceability (what spec production/constraint each test targets), while actual pass/fail execution depends on referenced case files.

**Risks / caveats**
- This is descriptive HTML; machine parsing can be brittle due to repeated legacy table markup and inconsistent phrasing/typos.
- Ambiguity risk called out inside content itself (same “Entity Declared” label for VC vs WFC contexts).
- Heavy repetition (e.g., long `o-p02fail*` / `o-p03fail*` ranges) increases chance of duplicate or missed case mapping if tooling deduplicates poorly.
- Chunk is partial and ends mid-table, so complete categorization/counting must be done on full file.

**Study notes**
- Use this chunk primarily as a **spec-to-test index**, not as normative expected output.
- Prioritize clusters that stress parser edge behavior:
  - encoding/endian handling,
  - PE nesting boundaries,
  - standalone declaration VC interactions with external markup,
  - illegal Unicode/control character rejection,
  - tokenized attribute semantics (`ID/IDREF/ENTITY/NMTOKEN/NOTATION`).
- When building analysis matrices, key by `Test ID` + `Sections [Rules]` + conformance class (valid/invalid/not-wf).
