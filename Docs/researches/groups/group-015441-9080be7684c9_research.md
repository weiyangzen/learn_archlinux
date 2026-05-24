### `ibm56i01.xml`
- **Purpose:** Negative validity test for XML 1.0 Production 56 (`ID` attribute type).
- **Important symbols/config:** Internal DTD defines `tokenizer` with `UniqueName ID #REQUIRED`; instance uses `UniqueName="@c999"` (illegal `Name` form).
- **Dependencies:** DTD validity checking enabled; no external entities.
- **Integration role:** Verifies parser rejects `ID` values that fail lexical `Name` constraints.
- **Risks/study notes:** A non-validating parse may miss this; this file targets validation behavior, not mere well-formedness.

### `ibm56i02.xml`
- **Purpose:** Negative test for `ID` uniqueness constraint.
- **Important symbols/config:** `tokenizer@UniqueName` and `b@attr` are both type `ID`; both set to `Ac999`.
- **Dependencies:** Internal DTD with two `ID`-typed attributes on different elements.
- **Integration role:** Confirms document-wide uniqueness of all `ID` values.
- **Risks/study notes:** Good discriminator for implementations that only enforce per-element uniqueness.

### `ibm56i03.xml`
- **Purpose:** Negative test for illegal defaulting of `ID`.
- **Important symbols/config:** `<!ATTLIST tokenizer UniqueName ID #FIXED "AC1999">` (ID defaults must be `#IMPLIED` or `#REQUIRED` in XML validity rules).
- **Dependencies:** DTD attribute declaration validation.
- **Integration role:** Ensures validator rejects invalid DTD declaration semantics, even if instance seems harmless.
- **Risks/study notes:** Failure may appear at DTD-processing stage, before instance-level checks.

### `ibm56i05.xml`
- **Purpose:** Negative test for invalid literal default on `ID`.
- **Important symbols/config:** `UniqueName ID "BOGUS"` uses plain default literal for `ID` type.
- **Dependencies:** Internal DTD declaration checking.
- **Integration role:** Catches validators that accept forbidden default forms for `ID`.
- **Risks/study notes:** Instance sets `UniqueName="AC1999"`; invalidity is in declaration, not runtime value.

### `ibm56i06.xml`
- **Purpose:** Negative test for multiple `ID` attributes in one element type.
- **Important symbols/config:** Element `a` declares `first ID #REQUIRED` and `second ID #REQUIRED`.
- **Dependencies:** DTD structural/attribute declaration validity.
- **Integration role:** Ensures parser rejects element types containing more than one `ID`-typed attribute declaration.
- **Risks/study notes:** Useful for distinguishing declaration-validity enforcement vs instance token checks.

### `ibm56i07.xml`
- **Purpose:** Negative test for `IDREF` lexical validity.
- **Important symbols/config:** `idref@reference` is `IDREF`; value is `"@456"` (not valid `Name`).
- **Dependencies:** DTD with `id@UniqueName ID` and `idref@reference IDREF`.
- **Integration role:** Verifies `IDREF` must match `Name` production before referential resolution.
- **Risks/study notes:** Error should be lexical/type validity, not “missing target ID”.

### `ibm56i08.xml`
- **Purpose:** Negative test for unresolved `IDREF`.
- **Important symbols/config:** `IDREF` value `"BC456"` is a valid `Name` but no matching `ID` exists (`AC456` is declared).
- **Dependencies:** DTD validity checking with ID/IDREF cross-reference.
- **Integration role:** Ensures referential integrity enforcement across the document.
- **Risks/study notes:** Separates syntax-valid tokens from semantic reference validity.

### `ibm56i09.xml`
- **Purpose:** Negative test for `IDREFS` lexical token list validity.
- **Important symbols/config:** `idrefs@reference IDREFS` value `"AC456 #567"` includes invalid token `#567`.
- **Dependencies:** DTD with two IDs plus one `IDREFS`.
- **Integration role:** Confirms each whitespace-separated `IDREFS` token must be valid `Name`.
- **Risks/study notes:** Parser must tokenize list and validate each member, not just whole string shape.

### `ibm56i10.xml`
- **Purpose:** Negative test for unresolved `IDREFS` values.
- **Important symbols/config:** `reference="EF456 DE355"` tokens are lexical `Name`s but neither matches declared IDs (`BC456`, `AC567`).
- **Dependencies:** DTD with ID/IDREFS linkage.
- **Integration role:** Verifies list-based referential integrity for all `IDREFS` tokens.
- **Risks/study notes:** Partial matches should still fail; all referenced IDs must exist.

### `ibm56i11.xml`
- **Purpose:** Negative test for `ENTITY` lexical validity.
- **Important symbols/config:** Unparsed entity `image` declared; `landscape@sun ENTITY` set to `"ima ge"` (contains space, invalid `Name`).
- **Dependencies:** DTD with notation-like unparsed entity (`NDATA gif`).
- **Integration role:** Checks lexical constraints for `ENTITY` attribute values.
- **Risks/study notes:** Also probes entity-handling edge paths where external-system identifiers are present but unused.

### `ibm56i12.xml`
- **Purpose:** Negative test for `ENTITY` name resolution.
- **Important symbols/config:** `sun="notimage"` is valid lexical name but undeclared as entity.
- **Dependencies:** Internal DTD declaring only `image` as unparsed entity.
- **Integration role:** Confirms `ENTITY` value must correspond to a declared unparsed entity name.
- **Risks/study notes:** Important distinction from parsed/general entities and plain name acceptance.

### `ibm56i13.xml`
- **Purpose:** Negative test where `ENTITY` points to a **parsed** entity.
- **Important symbols/config:** `parsedentity` declared without `NDATA`; `sun ENTITY` uses that name.
- **Dependencies:** DTD entity type semantics (parsed vs unparsed).
- **Integration role:** Ensures `ENTITY` attributes only allow unparsed entity names.
- **Risks/study notes:** Implementations that only check declaration presence may incorrectly pass.

### `ibm56i14.xml`
- **Purpose:** Negative lexical test for `ENTITIES` list.
- **Important symbols/config:** `sun ENTITIES` set to `"#image1 @image"`; tokens violate `Name` production.
- **Dependencies:** DTD with unparsed entities `image1`, `image2`.
- **Integration role:** Validates per-token lexical rules in `ENTITIES` lists.
- **Risks/study notes:** Strong case for token-by-token diagnostics.

### `ibm56i15.xml`
- **Purpose:** Negative resolution test for `ENTITIES`.
- **Important symbols/config:** `sun="image3 image4"` tokens are names but undeclared in DTD.
- **Dependencies:** DTD declares different unparsed entities (`image1`, `image2`).
- **Integration role:** Ensures all `ENTITIES` values resolve to declared unparsed entities.
- **Risks/study notes:** Useful for testing multi-reference failure reporting.

### `ibm56i16.xml`
- **Purpose:** Negative test where `ENTITIES` references parsed entities.
- **Important symbols/config:** `parsedentity1/2` declared as parsed entities; used in `ENTITIES`.
- **Dependencies:** DTD entity-kind enforcement.
- **Integration role:** Confirms `ENTITIES` requires unparsed entities, not parsed ones.
- **Risks/study notes:** Similar semantic trap as `ibm56i13.xml`, but list form.

### `ibm56i17.xml`
- **Purpose:** Negative lexical test for `NMTOKEN`.
- **Important symbols/config:** `thistoken NMTOKEN` value `"x : image"` includes spaces/colon-separated pattern inconsistent with single `Nmtoken`.
- **Dependencies:** DTD attribute type checking.
- **Integration role:** Verifies strict `NMTOKEN` lexical validation.
- **Risks/study notes:** Distinguishes single-token rules from `NMTOKENS` list behavior.

### `ibm56i18.xml`
- **Purpose:** Negative lexical test for `NMTOKENS`.
- **Important symbols/config:** `thistoken NMTOKENS` value `"@lang y: #country"` contains invalid tokens (`@lang`, `#country`).
- **Dependencies:** DTD tokenized attribute validation.
- **Integration role:** Ensures each token in `NMTOKENS` list satisfies `Nmtoken` production.
- **Risks/study notes:** Good guard against validators that split list but skip per-token lexical checks.

**Cross-file study note:** This set systematically exercises Production 56 tokenized-attribute validity (`ID`, `IDREF(S)`, `ENTITY(IES)`, `NMTOKEN(S)`), covering both lexical-form failures and semantic cross-reference/declaration failures.
