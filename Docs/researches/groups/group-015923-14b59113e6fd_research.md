### `ibm77n01.dtd`
- **Purpose:** Negative XML 1.1 conformance fixture for external DTD parsing (not-well-formed path).
- **Important symbols/config:** Declares `root` element and general entity `root_content` containing raw `#x7F` (DEL) in literal text.
- **Dependencies/integration role:** Loaded by `ibm77n01.xml` via `<!DOCTYPE ... SYSTEM>`, then entity expansion exercises parser character checks inside DTD-declared entity values.
- **Risks/study notes:** Raw control chars in literals are easy to normalize away accidentally; keep byte-accurate fixtures.

### `ibm77n01.xml`
- **Purpose:** Driver document that forces parser to read `ibm77n01.dtd` and expand `&root_content;`.
- **Important symbols/config:** XML version `1.1`; DOCTYPE system ID `ibm77n01.dtd`; root content is entity reference.
- **Dependencies/integration role:** Depends on external DTD for both element declaration and entity payload; used by qxmlstream test harness as a fail case.
- **Risks/study notes:** Failure cause comes from external entity text, not document body; diagnostics should point through DTD resolution path.

### `ibm77n02.dtd`
- **Purpose:** Negative fixture for invalid characters inside comment content in external DTD.
- **Important symbols/config:** Declares `root`; comment includes raw `#x80`.
- **Dependencies/integration role:** Referenced by `ibm77n02.xml`; validates lexer behavior in DTD comment tokenization.
- **Risks/study notes:** Parser may treat comment text leniently; this case checks strict WF enforcement for disallowed raw control chars.

### `ibm77n02.xml`
- **Purpose:** Wrapper XML that loads `ibm77n02.dtd`.
- **Important symbols/config:** XML `1.1`; external DOCTYPE; simple `<root>Content</root>`.
- **Dependencies/integration role:** Only meaningful with external DTD parsing enabled.
- **Risks/study notes:** If external subset loading is skipped, expected failure may be missed.

### `ibm77n03.dtd`
- **Purpose:** Negative fixture for invalid character inside PI data in external DTD.
- **Important symbols/config:** PI `<?PITarget ...?>` contains raw `#x9F`; also declares `root`.
- **Dependencies/integration role:** Consumed by `ibm77n03.xml`; exercises PI scanning rules in external markup declarations.
- **Risks/study notes:** PI parsing errors can surface as generic token errors; useful for error-location quality checks.

### `ibm77n03.xml`
- **Purpose:** Loads `ibm77n03.dtd` to trigger PI-related WF error.
- **Important symbols/config:** XML `1.1`; DOCTYPE system link; trivial `root` instance.
- **Dependencies/integration role:** Integration point is DTD parser path, not element content validation.
- **Risks/study notes:** Same skip-external-subset caveat as other DTD-backed negatives.

### `ibm77n04.ent`
- **Purpose:** External parsed entity fixture with raw control character payload.
- **Important symbols/config:** Text declaration + standalone raw char (`#x89` as shown).
- **Dependencies/integration role:** Pulled through `<!ENTITY e SYSTEM ...>` in `ibm77n04.xml`.
- **Risks/study notes:** Encoding/text-decl handling and byte decoding both affect whether failure is detected at right stage.

### `ibm77n04.xml`
- **Purpose:** Injects external general entity `e` into document content.
- **Important symbols/config:** Internal subset defines `doc` and external entity `e` (`ibm77n04.ent`); body is `<doc>&e;</doc>`.
- **Dependencies/integration role:** Tests entity replacement-text WF validation in external entity file.
- **Risks/study notes:** Requires entity expansion enabled; otherwise test may falsely pass.

### `ibm77n05.ent`
- **Purpose:** Same pattern as `n04` with a different raw control character (`#x94`).
- **Important symbols/config:** XML text declaration + single bad control byte/char.
- **Dependencies/integration role:** Used by `ibm77n05.xml` as external entity source.
- **Risks/study notes:** Multiple nearby cases ensure parser doesn’t special-case only one forbidden code point.

### `ibm77n05.xml`
- **Purpose:** Driver for `ibm77n05.ent` entity expansion failure.
- **Important symbols/config:** Internal subset with `<!ENTITY e SYSTEM "ibm77n05.ent">`.
- **Dependencies/integration role:** Exercises external parsed entity reader and replacement integration.
- **Risks/study notes:** Error attribution should map to external entity location.

### `ibm77n06.ent`
- **Purpose:** External entity containing another disallowed raw control char (`#x9F`).
- **Important symbols/config:** XML text declaration + lone bad character content.
- **Dependencies/integration role:** Referenced by `ibm77n06.xml`.
- **Risks/study notes:** Confirms high-end C1 controls are rejected consistently.

### `ibm77n06.xml`
- **Purpose:** Entity-expansion harness for `ibm77n06.ent`.
- **Important symbols/config:** Internal DTD subset defines parsed entity `e`.
- **Dependencies/integration role:** Same integration path as `n04/n05`, broadening character coverage.
- **Risks/study notes:** Useful for regression tests in decoder/validator refactors.

### `ibm77n07.dtd`
- **Purpose:** DTD variant of `n01` without XML declaration.
- **Important symbols/config:** `root_content` includes raw `#x7F`.
- **Dependencies/integration role:** Referenced by `ibm77n07.xml`; checks behavior when external DTD lacks prolog metadata.
- **Risks/study notes:** Parser must still enforce character constraints even without explicit encoding/version decl in DTD file.

### `ibm77n07.xml`
- **Purpose:** Loads `ibm77n07.dtd` and expands bad entity.
- **Important symbols/config:** XML `1.1`; DOCTYPE to `ibm77n07.dtd`.
- **Dependencies/integration role:** DTD loading + entity replacement path.
- **Risks/study notes:** Same as `n01` but useful for prolog-presence edge behavior.

### `ibm77n08.dtd`
- **Purpose:** Negative fixture with malformed/partial XML declaration style plus bad char in entity value.
- **Important symbols/config:** `<?xml encoding="UTF-8"?>` (no version) and `root_content` containing raw `#x9B`.
- **Dependencies/integration role:** Loaded by `ibm77n08.xml`.
- **Risks/study notes:** Can trigger multiple failure reasons (text declaration shape vs bad char); parser error ordering may vary.

### `ibm77n08.xml`
- **Purpose:** Driver for `ibm77n08.dtd` with additional root-type mismatch.
- **Important symbols/config:** DOCTYPE name `root`, actual element `<animal>`, references `&root_content;`.
- **Dependencies/integration role:** Depends on DTD entity; also exercises root element type consistency checking.
- **Risks/study notes:** Contains layered faults; test harness should accept any fatal WF failure, not overfit exact message.

### `ibm77n09.dtd`
- **Purpose:** Comment-based invalid char test (`#x8D`) in external DTD.
- **Important symbols/config:** Declares `root`; comment has bad control char.
- **Dependencies/integration role:** Used by `ibm77n09.xml`.
- **Risks/study notes:** Similar to `n02` but different code point to widen C1 coverage.

### `ibm77n09.xml`
- **Purpose:** Wrapper document with intentional structural inconsistencies.
- **Important symbols/config:** DOCTYPE root name `root`, document element `<animal>`, reference to undeclared `&root_content;`.
- **Dependencies/integration role:** Loads `ibm77n09.dtd` even though DTD does not define referenced entity.
- **Risks/study notes:** Multiple independent WF errors; useful to verify parser fails fast without undefined behavior.

### `ibm77n10.ent`
- **Purpose:** External entity bad-char case with abbreviated text declaration.
- **Important symbols/config:** `<?xml encoding="UTF-8"?>` + raw `#x84`.
- **Dependencies/integration role:** Referenced by `ibm77n10.xml`.
- **Risks/study notes:** Combines declaration-shape edge case and character validity.

### `ibm77n10.xml`
- **Purpose:** Entity expansion harness for `ibm77n10.ent`.
- **Important symbols/config:** Internal subset defines `doc` and external `e`.
- **Dependencies/integration role:** Same external parsed entity integration path.
- **Risks/study notes:** Expected fail depends on reading external entity bytes faithfully.

### `ibm77n11.ent`
- **Purpose:** Minimal external entity containing only raw bad control char (`#x88`).
- **Important symbols/config:** No text declaration, single character payload.
- **Dependencies/integration role:** Consumed by `ibm77n11.xml`.
- **Risks/study notes:** Tests default encoding/prolog assumptions plus control-char rejection.

### `ibm77n11.xml`
- **Purpose:** Drives parsing of `ibm77n11.ent`.
- **Important symbols/config:** Internal subset + external entity `e`.
- **Dependencies/integration role:** Entity expansion path under XML 1.1 document.
- **Risks/study notes:** Error may be reported during entity load rather than at `&e;` expansion site.

### `ibm77n12.ent`
- **Purpose:** Same minimal external-entity bad-char pattern with `#x8E`.
- **Important symbols/config:** Lone control char content, no prolog.
- **Dependencies/integration role:** Referenced by `ibm77n12.xml`.
- **Risks/study notes:** Complements neighboring tests to ensure broad C1 handling.

### `ibm77n12.xml`
- **Purpose:** Parses external entity `ibm77n12.ent` in document content.
- **Important symbols/config:** Internal subset declares `doc` and `e`.
- **Dependencies/integration role:** Standard entity replacement integration in qxmlstream suite.
- **Risks/study notes:** Same external-resolution requirement as other `.ent`-driven cases.

### `ibm77n13.dtd`
- **Purpose:** External DTD with conditional section including external entity declaration.
- **Important symbols/config:** XML `1.0` declaration, `<![INCLUDE[ ... ]]>`, declares `root` and `e`.
- **Dependencies/integration role:** Loaded by `ibm77n13.xml`; pulls in `ibm77n13.ent`.
- **Risks/study notes:** Cross-version interplay (`xml 1.0` doc/DTD vs `xml 1.1` entity) is likely the intended stress point.

### `ibm77n13.ent`
- **Purpose:** External parsed entity with XML `1.1` text declaration and non-ASCII `×` inside comment.
- **Important symbols/config:** Comment text `ELEMENT ×node EMPTY`; no actual markup declarations.
- **Dependencies/integration role:** Referenced as general entity `e` from `ibm77n13.dtd`.
- **Risks/study notes:** Main issue is probably version boundary handling, not comment semantics.

### `ibm77n13.xml`
- **Purpose:** XML `1.0` driver that references DTD/entity chain above.
- **Important symbols/config:** DOCTYPE system `ibm77n13.dtd`; content `&e;`.
- **Dependencies/integration role:** Exercises parser behavior when external general entity advertises XML 1.1.
- **Risks/study notes:** Error category may differ by implementation (version mismatch vs char-class rule).

### `ibm77n14.dtd`
- **Purpose:** DTD negative case with invalid element type name.
- **Important symbols/config:** Inside conditional section declares `<!ELEMENT 0node EMPTY>` (name starts with digit).
- **Dependencies/integration role:** Loaded by `ibm77n14.xml`.
- **Risks/study notes:** Clear lexical/name-production failure; good sentinel for declaration parser strictness.

### `ibm77n14.xml`
- **Purpose:** Simple document to trigger DTD parse.
- **Important symbols/config:** XML `1.1`; external DTD `ibm77n14.dtd`; empty `root` element.
- **Dependencies/integration role:** Depends entirely on DTD validation path for failure.
- **Risks/study notes:** Body content is benign; failures should map to DTD declaration line.

### `ibm77n15.dtd`
- **Purpose:** Conditional-section DTD declaring external entity `e`.
- **Important symbols/config:** `<?xml encoding='UTF-8'?>`; `root` ANY; `e SYSTEM "ibm77n15.ent"`.
- **Dependencies/integration role:** Bridge file between `ibm77n15.xml` and bad PI content in `.ent`.
- **Risks/study notes:** Missing version in declaration plus downstream entity issue can produce layered failures.

### `ibm77n15.ent`
- **Purpose:** External entity containing PI with raw `#x7F` in PI data.
- **Important symbols/config:** XML `1.0` declaration; `<?PITarget  ?>`.
- **Dependencies/integration role:** Expanded via `&e;` in `ibm77n15.xml`.
- **Risks/study notes:** PI data char-checking in external entity is the key parser behavior under test.

### `ibm77n15.xml`
- **Purpose:** Driver document for `ibm77n15.dtd`/`.ent` chain.
- **Important symbols/config:** XML `1.1`; DOCTYPE system; `<root>&e;</root>`.
- **Dependencies/integration role:** Validates full stack: DTD load -> entity resolution -> PI tokenization.
- **Risks/study notes:** If parser suppresses PI events but still parses them, WF error must still be raised.

### `ibm77n16.ent`
- **Purpose:** External entity with multiple empty elements and malformed name containing control char.
- **Important symbols/config:** `<?xml encoding='UTF-8'?>`; fragment `<root/><root/><root/>` (bad char in name).
- **Dependencies/integration role:** Inserted into `doc` content model in `ibm77n16.xml`.
- **Risks/study notes:** Tests name tokenization and fragment parsing for external general entities.

### `ibm77n16.xml`
- **Purpose:** Embeds external fragment entity in element-only content model.
- **Important symbols/config:** XML `1.0`; internal DTD defines `doc (root*)`, `root EMPTY`, and `e`.
- **Dependencies/integration role:** Ensures parser treats external entity replacement as parsed content, not opaque text.
- **Risks/study notes:** Content-model validity is secondary; lexical WF break in entity should dominate.

### `ibm77n17.ent`
- **Purpose:** External entity with invalid character in pseudo-XML declaration.
- **Important symbols/config:** `<?xml version="1.0"  encoding='UTF-8'?>` (bad separator/control).
- **Dependencies/integration role:** Referenced by `ibm77n17.xml`.
- **Risks/study notes:** Specifically stresses text declaration grammar and separator handling.

### `ibm77n17.xml`
- **Purpose:** Document (without XML declaration) that expands `ibm77n17.ent`.
- **Important symbols/config:** Internal subset defines `doc/root/e`; uses `&e;`.
- **Dependencies/integration role:** Error expected during external entity prolog parsing.
- **Risks/study notes:** Useful for parser modes where document prolog is omitted but entity parsing still must be strict.

### `ibm77n18.ent`
- **Purpose:** External entity with illegal separator character inside text declaration.
- **Important symbols/config:** `<?xml version='1.0'   encoding='UTF-8'?>` (contains U+2028-like line separator glyph between attributes), followed by roots.
- **Dependencies/integration role:** Loaded by `ibm77n18.xml`.
- **Risks/study notes:** Distinguishes accepted whitespace set from lookalike Unicode separators.

### `ibm77n18.xml`
- **Purpose:** Driver for `ibm77n18.ent` declaration/whitespace failure.
- **Important symbols/config:** XML `1.0`; internal subset with `doc (root*)`, `root EMPTY`, external `e`.
- **Dependencies/integration role:** External entity declaration grammar path.
- **Risks/study notes:** Error may appear before any replacement content is parsed.

### `ibm77n19.dtd`
- **Purpose:** DTD defining `root`, `node`, and external entity `e` inside conditional include.
- **Important symbols/config:** `<!ENTITY e SYSTEM "ibm77n19.ent">`.
- **Dependencies/integration role:** Consumed by `ibm77n19.xml`; delegates fault source to `.ent`.
- **Risks/study notes:** DTD itself appears structurally valid; failure expected downstream.

### `ibm77n19.ent`
- **Purpose:** External entity comment containing bad control char (`#x94`).
- **Important symbols/config:** `<!--  -->`.
- **Dependencies/integration role:** Expanded as `&e;` in `ibm77n19.xml`.
- **Risks/study notes:** Comment-content scanning in external entities should enforce WF char constraints.

### `ibm77n19.xml`
- **Purpose:** XML `1.1` driver for `ibm77n19.dtd` and entity comment failure.
- **Important symbols/config:** UTF-8 declared; `<root>&e;</root>`.
- **Dependencies/integration role:** Tests external subset + external general entity chain.
- **Risks/study notes:** Encoding declaration consistency matters for reproducing exact byte-level behavior.

### `ibm77n20.dtd`
- **Purpose:** XML `1.1` DTD variant setting up external entity `e`.
- **Important symbols/config:** Prolog includes version/encoding; conditional include with `node`, `root`, `e`.
- **Dependencies/integration role:** Referenced by `ibm77n20.xml`; sources payload from `ibm77n20.ent`.
- **Risks/study notes:** Baseline valid scaffolding isolates failure to entity content.

### `ibm77n20.ent`
- **Purpose:** External entity comment with invalid control char (`#x8F`) in text.
- **Important symbols/config:** `<?xml encoding='UTF-8'?>` and comment `<!-- ELEMENT  EMPTY -->`.
- **Dependencies/integration role:** Loaded through entity `e` from `ibm77n20.dtd`.
- **Risks/study notes:** Combines text-declaration edge (no version) and illegal comment character.

### `ibm77n20.xml`
- **Purpose:** Driver for `ibm77n20` DTD/entity pair.
- **Important symbols/config:** XML `1.1`; UTF-8; `<root>&e;</root>`.
- **Dependencies/integration role:** End-to-end external entity parsing test.
- **Risks/study notes:** Parser may fail at either text declaration or comment char phase; both are acceptable fatal paths.

### `ibm77n21.dtd`
- **Purpose:** DTD case using **parameter entity** indirection to include external content.
- **Important symbols/config:** `<!ENTITY % e SYSTEM "ibm77n21.ent">` and `%e;` inside conditional include.
- **Dependencies/integration role:** Imported by `ibm77n21.xml`; validates PE expansion in external subset.
- **Risks/study notes:** Tests stricter parser path than general entities because PE affects DTD grammar stream.

### `ibm77n21.ent`
- **Purpose:** External parameter-entity payload with invalid control char in comment.
- **Important symbols/config:** `<?xml encoding='UTF-8'?>`; comment contains `#x8F`.
- **Dependencies/integration role:** Injected into DTD via `%e;` from `ibm77n21.dtd`.
- **Risks/study notes:** PE failures can be reported as DTD syntax errors; mapping back to entity source is important for debugging.

### `ibm77n21.xml`
- **Purpose:** Final driver case for parameter-entity-based negative test.
- **Important symbols/config:** XML `1.1` UTF-8; DOCTYPE system `ibm77n21.dtd`; `<root></root>`.
- **Dependencies/integration role:** Forces DTD PE expansion before document body parse completion.
- **Risks/study notes:** Ensures parser enforces WF even when bad chars occur only in PE-expanded comment text.
