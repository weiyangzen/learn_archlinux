### `ibm02v01.xml`
- **Purpose:** Valid XML 1.1 sample stressing `Char` production coverage with literal characters across key ranges, plus PI-in-DTD usage.
- **Important symbols/config:** `<?xml version="1.1" encoding="UTF-8"?>`; internal DTD with `<!ELEMENT root ANY>`; one PI in the DTD containing range markers and high Unicode samples; body includes literal TAB/LF/CR, `#x85`, `#x2028`, BMP and non-BMP characters.
- **Dependencies:** XML 1.1 character model, UTF-8 decoding, DTD/PI tokenization, Unicode handling beyond BMP.
- **Integration role:** Baseline “must-accept” fixture for Qt `qxmlstream` conformance under `valid/P02` (character legality).
- **Risks:** Editors/toolchains can corrupt control or non-BMP chars; line-ending normalization can mask intent; font/rendering may hide actual code points.
- **Study notes:** Verify parser truly runs in XML 1.1 mode; inspect code-point-level comparisons rather than visual output.

### `ibm02v02.xml`
- **Purpose:** Validates that control ranges `#x1-#x1F` and `#x7F-#x9F` are accepted when encoded as numeric character references.
- **Important symbols/config:** Root text is almost entirely `&#x..;` references (includes allowed whitespace refs too).
- **Dependencies:** Character reference resolution; XML 1.1 restricted-character rules.
- **Integration role:** Confirms parser accepts restricted controls only via references in document content.
- **Risks:** Off-by-one/range bugs in validator; mistaken XML 1.0 behavior; potential confusion from repeated/mixed values.
- **Study notes:** Check post-expansion token stream and whether restricted chars are flagged or accepted per XML 1.1 rules.

### `ibm02v03.xml`
- **Purpose:** Tests restricted control references inside an **entity replacement text** declaration.
- **Important symbols/config:** Internal entity `data` contains many `&#x..;` controls; comment explicitly states this intent; document element is `<root/>` (entity is declared but not referenced in content).
- **Dependencies:** DTD parsing of entity value literals and character reference legality.
- **Integration role:** Ensures declaration-time handling of entity replacement text is XML 1.1-compliant.
- **Risks:** Some parsers may defer or skip deep validation for unused entities; behavior may differ with non-validating modes.
- **Study notes:** Distinguish “entity declared” vs “entity expanded”; this file primarily probes declaration parsing.

### `ibm02v04.xml`
- **Purpose:** Whitespace-focused XML 1.1 validity case with entity-based insertion.
- **Important symbols/config:** `dataBad` contains `&#x9;&#x0A;&#x0D;&#x85;&#x2028;` but is unused; `data` (used) contains `&#x9;&#x0A;&#x0D;`; content model `root (child)` with `<child/>`.
- **Dependencies:** Internal entity expansion, whitespace normalization rules, DTD element declarations.
- **Integration role:** Valid fixture showing acceptable embedded whitespace via entity expansion while carrying an unused “bad-ish” variant for contrast.
- **Risks:** Confusion from unused `dataBad`; parser settings that skip DTD/entity expansion can change observed text.
- **Study notes:** Confirm only `&data;` affects infoset; check resulting character data before `<child/>`.

### `ibm02v05.xml`
- **Purpose:** Broad valid character-reference sweep for XML 1.1 `Char` production (“P66” note in comments).
- **Important symbols/config:** XML 1.1 doc with many numeric refs, including leading-zero forms (`&#x0000000001;`), control refs, BMP endpoints, and non-BMP endpoints (`&#x10FFFF;`).
- **Dependencies:** Hex numeric reference parser, range checks, large code point handling.
- **Integration role:** Regression net for parser acceptance across edge and representative code points.
- **Risks:** Integer parsing/overflow bugs, endpoint misclassification, inconsistent handling of padded hex forms.
- **Study notes:** Validate both lexical acceptance and resolved scalar value correctness.

### `ibm02v06.ent`
- **Purpose:** External parsed entity payload stressing where `&#x...;` is or is not interpreted, across CDATA, PI, and comment contexts.
- **Important symbols/config:** Starts with XML declaration-like header; large `<![CDATA[...]]>` block, PI, and comment containing many `&#x..;` sequences (including `&#x0;` textually).
- **Dependencies:** External entity parsing rules, CDATA/PI/comment lexical rules, encoding handling.
- **Integration role:** Companion fixture for external-entity declaration test (`ibm02v06.xml`).
- **Risks:** Easy misread: references inside CDATA/comment are literal text, not character refs; parser differences for external entity text declaration handling.
- **Study notes:** `&#x0;` here is notable but likely harmless in literal contexts; expansion context determines whether it would ever be interpreted.

### `ibm02v06.xml`
- **Purpose:** Declares an external general entity pointing to `ibm02v06.ent`.
- **Important symbols/config:** Internal subset defines `<!ENTITY e SYSTEM "ibm02v06.ent">`; document body is `<root></root>` and does not reference `&e;`.
- **Dependencies:** External entity declaration parsing; system identifier resolution (if/when entity is used).
- **Integration role:** Valid declaration-side fixture paired with `.ent` content; checks declaration acceptance without requiring expansion.
- **Risks:** If test harness unexpectedly forces external entity loading, behavior can depend on resolver/security settings.
- **Study notes:** Key distinction is declaration vs use: entity is registered but not consumed in element content.
