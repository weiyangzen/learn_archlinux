### `ibm56i01.xml`
- **Purpose:** Negative validity case for `ID` lexical form; value should fail XML `Name` production.
- **Important symbols/configuration:** `<tokenizer UniqueName="@c999">`; invalid leading `@` in an ID-like value.
- **Dependencies:** Requires a DTD/ATTLIST context where `UniqueName` is typed as `ID` (not shown in this output file).
- **Integration role:** Serves as expected-output artifact in Qt’s bundled XML conformance suite (`invalid/P56`).
- **Risks:** If parser is non-validating, this may be accepted and reduce coverage of VC checks.
- **Study notes:** Distinguish well-formed parsing from validity constraints tied to DTD typing.

### `ibm56i02.xml`
- **Purpose:** Negative validity case for duplicate `ID` value in one document.
- **Important symbols/configuration:** Root has `UniqueName="Ac999"` and nested `<b attr="Ac999">`; same ID token appears twice by test intent.
- **Dependencies:** DTD must type both relevant attributes as `ID` for uniqueness VC to apply.
- **Integration role:** Verifies ID uniqueness enforcement in conformance harness.
- **Risks:** Ambiguity if one attribute is not actually typed as `ID` in source DTD.
- **Study notes:** Duplicate lexical string is only an error when both attributes are ID-typed.

### `ibm56i03.xml`
- **Purpose:** Negative validity case for illegal defaulting of an `ID` attribute (`#FIXED` case per description).
- **Important symbols/configuration:** Narrative text indicates “ID Attribute Default” with `#FIXED`.
- **Dependencies:** Error is in DTD declaration semantics, not instance text alone.
- **Integration role:** Ensures validator checks ATTLIST rules for `ID` defaults.
- **Risks:** Output file omits DTD, so this artifact alone cannot reproduce failure.
- **Study notes:** `ID` defaults are constrained (`#IMPLIED`/`#REQUIRED` expectations in XML 1.0 VC).

### `ibm56i05.xml`
- **Purpose:** Negative validity case for giving an `ID` attribute a literal default value.
- **Important symbols/configuration:** Narrative states default is “a const string.”
- **Dependencies:** Requires DTD ATTLIST declaration where tokenized type is `ID`.
- **Integration role:** Complements `ibm56i03` by testing another invalid default pattern.
- **Risks:** Same as above: instance-only output hides declaration-level cause.
- **Study notes:** Declaration-level conformance tests are easy to miss in stream-only parser tests.

### `ibm56i06.xml`
- **Purpose:** Negative validity case where one element has more than one `ID`-typed attribute.
- **Important symbols/configuration:** `<a first="AC1999" second="BC1999">`; text says both are type `ID`.
- **Dependencies:** DTD must declare both `first` and `second` as `ID` on element `a`.
- **Integration role:** Validates “at most one ID attribute per element type” rule.
- **Risks:** Without DTD typing, looks syntactically fine and may pass non-validating paths.
- **Study notes:** This is an element-type declaration constraint, not token syntax.

### `ibm56i07.xml`
- **Purpose:** Negative validity case for `IDREF` lexical failure.
- **Important symbols/configuration:** `<idref reference="@456">`; invalid `Name` for IDREF because of `@`.
- **Dependencies:** `reference` must be declared as `IDREF`; `UniqueName` acts as ID source.
- **Integration role:** Checks IDREF name-shape validation.
- **Risks:** Could be misclassified as generic attribute text if DTD ignored.
- **Study notes:** For IDREF tests, separate lexical validity from referential validity.

### `ibm56i08.xml`
- **Purpose:** Negative validity case for unresolved `IDREF`.
- **Important symbols/configuration:** Existing ID-like value `AC456`; IDREF is `BC456` (name-shaped but unmatched).
- **Dependencies:** DTD typing for `ID`/`IDREF` and document-wide ID table construction.
- **Integration role:** Tests referential integrity across document scope.
- **Risks:** Streaming parsers without post-parse ID resolution may miss this.
- **Study notes:** Requires validator state across elements, not local token check only.

### `ibm56i09.xml`
- **Purpose:** Negative validity case for `IDREFS` lexical form.
- **Important symbols/configuration:** `<idrefs reference="AC456 #567">`; second token `#567` violates `Name`.
- **Dependencies:** `reference` declared as `IDREFS`.
- **Integration role:** Ensures list-typed tokenization checks each member.
- **Risks:** Partial validation might accept first token and ignore invalid trailing token.
- **Study notes:** `IDREFS` demands whitespace-separated list of valid `Name` tokens.

### `ibm56i10.xml`
- **Purpose:** Negative validity case for `IDREFS` unresolved references.
- **Important symbols/configuration:** `<idrefs reference="EF456 DE355">`; both tokens name-shaped, but unmatched to IDs by description.
- **Dependencies:** DTD typing plus cross-document ID symbol table.
- **Integration role:** Validates referential checks for multi-token references.
- **Risks:** Implementations may validate token shape but skip existence checks.
- **Study notes:** Multi-reference resolution should report one-or-more missing targets.

### `ibm56i11.xml`
- **Purpose:** Negative validity case for `ENTITY` lexical failure.
- **Important symbols/configuration:** `<landscape sun="ima ge">`; embedded space violates single `Name`.
- **Dependencies:** `sun` must be declared as `ENTITY`.
- **Integration role:** Covers tokenized entity-name lexical enforcement.
- **Risks:** Might be parsed as plain CDATA if declaration layer not active.
- **Study notes:** `ENTITY` uses `Name`, not arbitrary text.

### `ibm56i12.xml`
- **Purpose:** Negative validity case for unresolved `ENTITY` name.
- **Important symbols/configuration:** `sun="notimage"`; description says no matching DTD entity declaration.
- **Dependencies:** DTD entity declarations (specifically unparsed entity expectations) are required.
- **Integration role:** Tests linkage between attribute value and entity declaration set.
- **Risks:** Easy false-pass when entity declaration map is not built.
- **Study notes:** ENTITY validity is declaration-driven, not just lexical.

### `ibm56i13.xml`
- **Purpose:** Negative validity case where `ENTITY` points to a parsed entity (wrong entity class).
- **Important symbols/configuration:** `sun="parsedentity"` with narrative indicating parsed-entity match.
- **Dependencies:** DTD must contain both entity typing context and parsed entity declaration.
- **Integration role:** Ensures validator distinguishes parsed vs unparsed entities for `ENTITY` attributes.
- **Risks:** Parsers that do not track entity class may incorrectly accept.
- **Study notes:** Important subtlety: name may exist yet still be invalid by entity type.

### `ibm56i14.xml`
- **Purpose:** Negative validity case for `ENTITIES` lexical failure.
- **Important symbols/configuration:** `sun="#image1 @image"`; tokens violate `Names` production.
- **Dependencies:** `sun` declared as `ENTITIES`.
- **Integration role:** Exercises list-token lexical checks for entity-name lists.
- **Risks:** Weak token splitting/validation can under-report malformed entries.
- **Study notes:** `ENTITIES` requires whitespace-separated valid `Name` tokens.

### `ibm56i15.xml`
- **Purpose:** Negative validity case for unresolved `ENTITIES` references.
- **Important symbols/configuration:** `sun="image3 image4"`; names are lexical-valid but not declared as required entities.
- **Dependencies:** DTD declarations of matching unparsed entities.
- **Integration role:** Tests per-token resolution for ENTITIES lists.
- **Risks:** Validator may only check first token or skip declaration-type checks.
- **Study notes:** ENTITIES combines list syntax + declaration lookup + entity-class rule.

### `ibm56i16.xml`
- **Purpose:** Negative validity case where `ENTITIES` names match parsed entities, not required unparsed entities.
- **Important symbols/configuration:** `sun="parsedentity1 parsedentity2"` with narrative indicating parsed-entity mismatch.
- **Dependencies:** DTD must define these as parsed entities to trigger class mismatch.
- **Integration role:** Complements `ibm56i13` at plural/list level.
- **Risks:** Entity-class distinction may be unimplemented in lightweight validators.
- **Study notes:** Same lexical surface, different semantic class; good regression target.

### `ibm56i17.xml`
- **Purpose:** Negative validity case for `NMTOKEN` lexical failure.
- **Important symbols/configuration:** `<nametoken thistoken="x : image">`; spacing creates invalid single Nmtoken form.
- **Dependencies:** `thistoken` declared as `NMTOKEN`.
- **Integration role:** Validates Nmtoken grammar enforcement.
- **Risks:** Some tokenizers may over-normalize whitespace and hide failure mode.
- **Study notes:** `NMTOKEN` is a single token; no internal whitespace separation allowed.

### `ibm56i18.xml`
- **Purpose:** Negative validity case for `NMTOKENS` lexical failure.
- **Important symbols/configuration:** `<nametokens thistoken="@lang y: #country">`; contains illegal tokens (`@lang`, `#country`).
- **Dependencies:** `thistoken` declared as `NMTOKENS`.
- **Integration role:** Tests list-of-Nmtoken validation with mixed valid/invalid members.
- **Risks:** Partial validation may accept `y:` and miss invalid neighbors.
- **Study notes:** Validate each list member independently against `Nmtoken` grammar.
