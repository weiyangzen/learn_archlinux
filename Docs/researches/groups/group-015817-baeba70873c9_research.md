### `ibm56v01.xml`
**Purpose:** Baseline valid-case matrix for XML Production 56 tokenized attribute types (`ID`, `IDREF`, `IDREFS`, `ENTITY`, `ENTITIES`, `NMTOKEN`, `NMTOKENS`) with all attrs optional on distinct elements.

- **Important symbols/configuration:** Internal DTD defines `root` content model `(a|b|c|d|e|f|g)*`; one attribute type per element via `attr`.
- **Dependencies:** Requires DTD-aware validation logic; no external entities/files.
- **Integration role:** Acts as a compact grammar/declaration sanity test before value-level constraints are tested in later files.
- **Risks:** Only declarations are tested (`<root/>` has no actual attr values), so runtime token/value validation paths are not exercised.
- **Study notes:** Good reference for mapping each tokenized type to declaration syntax in one document.

### `ibm56v02.xml`
**Purpose:** Positive validity test for required `ID` attribute.

- **Important symbols/configuration:** `<!ATTLIST tokenizer UniqueName ID #REQUIRED>` and instance `UniqueName="AC1999"`.
- **Dependencies:** DTD validation and `ID` lexical/name checks.
- **Integration role:** Verifies parser accepts required `ID` when present and well-formed.
- **Risks:** Does not test missing-required failure path.
- **Study notes:** Minimal canonical `ID + #REQUIRED` example.

### `ibm56v03.xml`
**Purpose:** Positive validity test for optional `ID` attribute (`#IMPLIED`) with value present.

- **Important symbols/configuration:** `UniqueName ID #IMPLIED`, instance still supplies `UniqueName="AC1999"`.
- **Dependencies:** Same as above, but optional-default handling included.
- **Integration role:** Confirms optionality does not weaken `ID` type validation when provided.
- **Risks:** Does not test omitted-attribute branch explicitly.
- **Study notes:** Pairs with `v02` to isolate default-decl difference only.

### `ibm56v04.xml`
**Purpose:** Positive uniqueness test for `ID` values across document.

- **Important symbols/configuration:** Two `ID` attrs on different elements: `tokenizer@UniqueName="Ac999"` and `b@attr="BC999"`.
- **Dependencies:** Global ID table/uniqueness enforcement in validating parser.
- **Integration role:** Confirms multiple `ID` attributes are allowed if values are distinct.
- **Risks:** Case-sensitivity behavior is implicit; near-similar values are not tested.
- **Study notes:** Focuses on uniqueness constraint, not declaration legality.

### `ibm56v05.xml`
**Purpose:** Positive test that different element types can each define one `ID` attribute and coexist.

- **Important symbols/configuration:** `a@first ID #REQUIRED`, `b@second ID #REQUIRED`; values `AC1999` and `CD345`.
- **Dependencies:** DTD attribute typing and global uniqueness tracking.
- **Integration role:** Validates cross-element use of `ID`-typed attrs with distinct names.
- **Risks:** Does not test illegal “more than one ID attribute on same element type” case (that would be invalid suite).
- **Study notes:** Complements `v04` with element-type dimension.

### `ibm56v06.xml`
**Purpose:** Positive `IDREF` resolution test.

- **Important symbols/configuration:** Declares `id@UniqueName ID #REQUIRED` and `idref@reference IDREF #IMPLIED`; instance uses `reference="AC456"` matching declared ID.
- **Dependencies:** Requires post-parse ID/IDREF cross-reference validation.
- **Integration role:** Ensures resolver/linking stage validates single reference target existence.
- **Risks:** No forward-reference stress or unresolved-reference negative path here.
- **Study notes:** Clean single-target referential-integrity example.

### `ibm56v07.xml`
**Purpose:** Positive `IDREFS` multi-reference resolution test.

- **Important symbols/configuration:** IDs `AC456` and `Q123`; `idref@reference="AC456 Q123"` typed as `IDREFS`.
- **Dependencies:** Tokenization of whitespace-separated names plus per-token ID existence checks.
- **Integration role:** Exercises list-valued reference validation rather than scalar `IDREF`.
- **Risks:** No duplicate token or mixed valid/invalid token scenario.
- **Study notes:** Useful for confirming parser splits and validates each token in a list.

### `ibm56v08.xml`
**Purpose:** Positive `ENTITY` attribute test against unparsed entity declaration.

- **Important symbols/configuration:** Declares notation `gif`, unparsed entity `image ... NDATA gif`, and attr `landscape@sun ENTITY`; instance uses `sun="image"`.
- **Dependencies:** DTD notation/entity handling and unparsed-entity table lookup; references external system identifier path.
- **Integration role:** Covers less-common DTD branch (`NOTATION` + unparsed entity + `ENTITY` attr binding).
- **Risks:** External file may be absent but should not matter for name-based validity; parser behavior may vary if it eagerly accesses system IDs.
- **Study notes:** Key example for legacy SGML-style unparsed entity workflows.

### `ibm56v09.xml`
**Purpose:** Positive `NMTOKEN` lexical validation test.

- **Important symbols/configuration:** `nametoken@thistoken NMTOKEN #IMPLIED` with value `x:image`.
- **Dependencies:** Correct implementation of `Nmtoken` production (token chars, not full Name constraints).
- **Integration role:** Verifies tokenized attr acceptance for single lexical token.
- **Risks:** Edge-character coverage is narrow (single sample only).
- **Study notes:** Demonstrates that colon-containing token is accepted as NMTOKEN.

### `ibm56v10.xml`
**Purpose:** Positive `NMTOKENS` lexical validation for list values.

- **Important symbols/configuration:** `nametokens@thistoken NMTOKENS #IMPLIED` with two tokens: `x:lang y:country`.
- **Dependencies:** Whitespace list splitting plus per-token `Nmtoken` validation.
- **Integration role:** Extends `v09` from scalar to list-valued tokenized attribute validation.
- **Risks:** No tests for extra whitespace normalization or invalid token among valids.
- **Study notes:** Pair with `v09` to isolate scalar-vs-list behavior in parser validation.
