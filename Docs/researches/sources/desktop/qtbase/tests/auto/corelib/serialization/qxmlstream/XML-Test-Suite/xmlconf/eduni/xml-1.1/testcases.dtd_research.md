# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/testcases.dtd

Source group: `group-015399-35630a53b123`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `001.dtd`
- **Purpose:** External DTD for `001.xml`, intentionally marked `version="1.1"` to test version-mismatch handling.
- **Key symbols/config:** `<!ELEMENT foo ANY>`.
- **Dependencies/integration:** Loaded as external subset by `001.xml`.
- **Risks/study notes:** Core case for “external subset has later version than document” (`1.1` subset vs `1.0` document).

### `001.xml`
- **Purpose:** XML 1.0 document that references a 1.1 external subset.
- **Key symbols/config:** `<!DOCTYPE foo SYSTEM "001.dtd">`.
- **Dependencies/integration:** Depends on `001.dtd`; mapped in `xml11.xml` as `rmt-001` (`not-wf`).
- **Risks/study notes:** Verifies parser rejects later-version external subset relative to document.

### `002.pe`
- **Purpose:** External parameter-entity file in XML 1.1.
- **Key symbols/config:** `<!ELEMENT foo ANY>`.
- **Dependencies/integration:** Referenced via `%pe;` in `002.xml`.
- **Risks/study notes:** Exercises PE-level version boundary, not full external subset.

### `002.xml`
- **Purpose:** XML 1.0 document pulling a 1.1 external parameter entity.
- **Key symbols/config:** `<!ENTITY % pe SYSTEM "002.pe">` then `%pe;`.
- **Dependencies/integration:** Depends on `002.pe`; `rmt-002` (`not-wf`).
- **Risks/study notes:** Confirms version check also applies to external PEs.

### `003.ent`
- **Purpose:** External general entity with XML 1.1 declaration.
- **Key symbols/config:** Plain replacement text `some text`.
- **Dependencies/integration:** Referenced by `003.xml` as `ent`.
- **Risks/study notes:** Used to test general-entity version mismatch.

### `003.xml`
- **Purpose:** XML 1.0 with external general entity at version 1.1.
- **Key symbols/config:** `<!ENTITY ent SYSTEM "003.ent">`, usage `&ent;`.
- **Dependencies/integration:** Depends on `003.ent`; `rmt-003` (`not-wf`).
- **Risks/study notes:** Ensures parser checks version on external general entities.

### `004.ent`
- **Purpose:** Same pattern as `003.ent` (1.1 external general entity text).
- **Key symbols/config:** XML declaration present (`1.1`).
- **Dependencies/integration:** Used by `004.xml`.
- **Risks/study notes:** Paired with a document lacking XML decl to test default-version behavior.

### `004.xml`
- **Purpose:** Document without XML declaration (implicitly XML 1.0) using 1.1 external entity.
- **Key symbols/config:** DOCTYPE defines `ent` from `004.ent`.
- **Dependencies/integration:** Depends on `004.ent`; `rmt-004` (`not-wf`).
- **Risks/study notes:** Checks “no decl means 1.0” handling.

### `005.xml`
- **Purpose:** Indirect external entity chain where second entity is XML 1.1.
- **Key symbols/config:** `ent1` -> `005_1.ent`; `ent2` -> `005_2.ent`; content uses `&ent1;`.
- **Dependencies/integration:** Depends on both `.ent` files; `rmt-005` (`not-wf`).
- **Risks/study notes:** Ensures version checks propagate through indirection.

### `005_1.ent`
- **Purpose:** First-level external entity (`1.0`) that expands to `&ent2;`.
- **Key symbols/config:** Replacement text is entity reference only.
- **Dependencies/integration:** Intermediate hop in `005.xml`.
- **Risks/study notes:** Demonstrates second-level resolution path.

### `005_2.ent`
- **Purpose:** Second-level external entity with `version="1.1"`.
- **Key symbols/config:** `some text`.
- **Dependencies/integration:** Reached via `005_1.ent` in `005.xml`.
- **Risks/study notes:** Trigger for indirect version mismatch error.

### `006.xml`
- **Purpose:** Control case where document is XML 1.1, second-level entity is 1.1, first-level is 1.0.
- **Key symbols/config:** Same structure as 005 but document version is `1.1`.
- **Dependencies/integration:** Uses `006_1.ent` and `006_2.ent`; `rmt-006` (`valid`, has `OUTPUT`).
- **Risks/study notes:** Confirms later second-level version is acceptable when not later than document.

### `006_1.ent`
- **Purpose:** First-level XML 1.0 external entity forwarding to `&ent2;`.
- **Dependencies/integration:** Used by `006.xml`.
- **Risks/study notes:** Supports mixed-version chain acceptance test.

### `006_2.ent`
- **Purpose:** XML 1.1 second-level external entity text.
- **Dependencies/integration:** Target of indirection from `006_1.ent`.
- **Risks/study notes:** Valid because top document is also 1.1.

### `007.xml`
- **Purpose:** Baseline valid XML 1.1 document.
- **Key symbols/config:** Minimal DOCTYPE with `<!ELEMENT foo ANY>`.
- **Dependencies/integration:** `rmt-007` (`valid`, output-checked).
- **Risks/study notes:** Sanity anchor for parser’s XML 1.1 support.

### `008.xml`
- **Purpose:** Document with implausible version number.
- **Key symbols/config:** `<?xml version="42.88"?>`.
- **Dependencies/integration:** `rmt-008` (`error`).
- **Risks/study notes:** Distinguishes recoverable error classification vs strict not-wf.

### `009.ent`
- **Purpose:** External general entity with implausible version.
- **Key symbols/config:** `version="42.88"`.
- **Dependencies/integration:** Loaded by `009.xml`.
- **Risks/study notes:** Tests version parsing in external entity contexts.

### `009.xml`
- **Purpose:** XML 1.0 doc referencing entity with implausible version.
- **Dependencies/integration:** Uses `009.ent`; `rmt-009` (`error`).
- **Risks/study notes:** Ensures errors can originate in external entity declarations.

### `010.xml`
- **Purpose:** XML 1.0 case containing C1 control (comment states legal in 1.0, illegal in 1.1).
- **Key symbols/config:** `encoding="iso-8859-1"` plus literal control byte in content.
- **Dependencies/integration:** `rmt-010` (`valid`, output-checked).
- **Risks/study notes:** Encoding-sensitive; easy to corrupt if file recoded.

### `011.xml`
- **Purpose:** Same payload class as 010 but XML 1.1.
- **Dependencies/integration:** `rmt-011` (`not-wf`).
- **Risks/study notes:** Paired A/B proving rule difference by XML version.

### `012.xml`
- **Purpose:** XML 1.0 with literal DEL (0x7F), comment says legal in 1.0 / illegal in 1.1.
- **Dependencies/integration:** `rmt-012` (`valid`).
- **Risks/study notes:** Literal control-char preservation is critical.

### `013.xml`
- **Purpose:** XML 1.1 counterpart of 012.
- **Dependencies/integration:** `rmt-013` (`not-wf`).
- **Risks/study notes:** Another version-split control-character rule test.

### `014.xml`
- **Purpose:** XML 1.0 using `LONG S` (`ſ`) in element name.
- **Dependencies/integration:** `rmt-014` (`not-wf`).
- **Risks/study notes:** Namechar repertoire boundary between 1.0 and 1.1.

### `015.xml`
- **Purpose:** XML 1.1 counterpart with `ſ` in name.
- **Dependencies/integration:** `rmt-015` (`invalid`, with output).
- **Risks/study notes:** File is well-formed under 1.1 but classified `invalid` per suite metadata.

### `016.xml`
- **Purpose:** XML 1.0 with non-BMP name char (`𝀲`).
- **Dependencies/integration:** `rmt-016` (`not-wf`).
- **Risks/study notes:** Tests supplementary-plane name acceptance differences.

### `017.xml`
- **Purpose:** XML 1.1 counterpart of 016.
- **Dependencies/integration:** `rmt-017` (`invalid`, output-checked).
- **Risks/study notes:** Like 015, expected parser behavior depends on validating vs nonvalidating context.

### `018.xml`
- **Purpose:** XML 1.1 using “last legal XML 1.1 namechar” in element name.
- **Dependencies/integration:** `rmt-018` (`invalid`, output).
- **Risks/study notes:** Boundary-value test; character integrity can break in editors/tools.

### `019.xml`
- **Purpose:** XML 1.0 counterpart of 018.
- **Dependencies/integration:** `rmt-019` (`not-wf`).
- **Risks/study notes:** Confirms same character disallowed in 1.0.

### `020.xml`
- **Purpose:** XML 1.0 with first char beyond XML 1.1 legal namechar range.
- **Dependencies/integration:** `rmt-020` (`not-wf`).
- **Risks/study notes:** Illegal in both versions; tests absolute upper bound.

### `021.xml`
- **Purpose:** XML 1.1 counterpart of 020.
- **Dependencies/integration:** `rmt-021` (`not-wf`).
- **Risks/study notes:** Same invalidity in both 1.0 and 1.1.

### `022.xml`
- **Purpose:** XML 1.0 with NEL in content; normalization-difference test.
- **Key symbols/config:** Latin-1 encoding; literal NEL byte.
- **Dependencies/integration:** `rmt-022` (`valid`, canonical output checked).
- **Risks/study notes:** Canonicalization expectations differ by XML version.

### `023.xml`
- **Purpose:** XML 1.1 counterpart of 022.
- **Dependencies/integration:** `rmt-023` (`valid`, output).
- **Risks/study notes:** Paired to compare normalization behavior.

### `024.xml`
- **Purpose:** XML 1.0 with LSEP in content.
- **Dependencies/integration:** `rmt-024` (`valid`, output).
- **Risks/study notes:** Another line-end normalization edge.

### `025.xml`
- **Purpose:** XML 1.1 counterpart of 024.
- **Dependencies/integration:** `rmt-025` (`valid`, output).
- **Risks/study notes:** Confirms normalization differences but legal parsing in both.

### `026.xml`
- **Purpose:** XML 1.0 case with CR+NEL sequence in content.
- **Dependencies/integration:** `rmt-026` (`valid`, output).
- **Risks/study notes:** Tests multi-char line-end transformation details.

### `027.xml`
- **Purpose:** XML 1.1 counterpart of 026.
- **Dependencies/integration:** `rmt-027` (`valid`, output).
- **Risks/study notes:** Paired canonicalization check.

### `028.xml`
- **Purpose:** XML 1.0 with CR+LSEP in content.
- **Dependencies/integration:** `rmt-028` (`valid`, output).
- **Risks/study notes:** Comment highlights CR and LSEP not merged to one LF.

### `029.xml`
- **Purpose:** XML 1.1 counterpart of 028.
- **Dependencies/integration:** `rmt-029` (`valid`, output).
- **Risks/study notes:** Validates parser’s 1.1 newline normalization semantics.

### `030.xml`
- **Purpose:** XML 1.0 with NEL inside `NMTOKENS` attribute.
- **Key symbols/config:** `<!ATTLIST foo bar NMTOKENS #IMPLIED>`.
- **Dependencies/integration:** `rmt-030` (`invalid`, output).
- **Risks/study notes:** Well-formedness vs validity split.

### `031.xml`
- **Purpose:** XML 1.1 counterpart of 030.
- **Dependencies/integration:** `rmt-031` (`valid`, output).
- **Risks/study notes:** Same syntax becomes valid under 1.1 rules.

### `032.xml`
- **Purpose:** XML 1.0 with LSEP inside `NMTOKENS`.
- **Dependencies/integration:** `rmt-032` (`invalid`, output).
- **Risks/study notes:** Validity boundary for tokenized attribute values.

### `033.xml`
- **Purpose:** XML 1.1 counterpart of 032.
- **Dependencies/integration:** `rmt-033` (`valid`, output).
- **Risks/study notes:** Confirms 1.1 token-space expansion.

### `034.xml`
- **Purpose:** XML 1.0 where `NMTOKENS` value comes via internal entity containing `&#x0d;`.
- **Key symbols/config:** `<!ENTITY val "abc&#x0d;def">`.
- **Dependencies/integration:** `rmt-034` (`valid`, output).
- **Risks/study notes:** Tests entity-expansion plus whitespace-production (`S` production) interaction.

### `035.xml`
- **Purpose:** XML 1.1 counterpart of 034.
- **Dependencies/integration:** `rmt-035` (`valid`, output).
- **Risks/study notes:** Confirms same validity in both versions for CR case.

### `036.xml`
- **Purpose:** XML 1.0 with internal entity containing `&#x85;` (NEL) used in `NMTOKENS`.
- **Dependencies/integration:** `rmt-036` (`invalid`, output).
- **Risks/study notes:** Distinguishes char-ref expansion from raw input normalization.

### `037.xml`
- **Purpose:** XML 1.1 counterpart of 036.
- **Dependencies/integration:** `rmt-037` (`invalid`, output).
- **Risks/study notes:** Invalid in both versions per suite intent.

### `038.xml`
- **Purpose:** XML 1.0 literal C0 control (form feed) in content.
- **Dependencies/integration:** `rmt-038` (`not-wf`).
- **Risks/study notes:** Absolute forbidden-literal control char test.

### `039.xml`
- **Purpose:** XML 1.1 counterpart of 038.
- **Dependencies/integration:** `rmt-039` (`not-wf`).
- **Risks/study notes:** Ensures still forbidden in 1.1 as literal char.

### `040.xml`
- **Purpose:** XML 1.0 literal C1 control (partial line up) in content.
- **Dependencies/integration:** `rmt-040` (`valid`, output).
- **Risks/study notes:** Contrasts with 041 where same char is not-wf in 1.1.

### `041.xml`
- **Purpose:** XML 1.1 counterpart of 040.
- **Dependencies/integration:** `rmt-041` (`not-wf`).
- **Risks/study notes:** Version-sensitive literal C1 handling.

### `042.xml`
- **Purpose:** XML 1.0 using char-ref `&#x0c;` (C0 control).
- **Dependencies/integration:** `rmt-042` (`not-wf`).
- **Risks/study notes:** Char references have different legality than literal chars and vary by version.

### `043.xml`
- **Purpose:** XML 1.1 counterpart of 042.
- **Dependencies/integration:** `rmt-043` (`valid`, output).
- **Risks/study notes:** Important 1.1 rule: some controls legal only via references.

### `044.xml`
- **Purpose:** XML 1.0 char-ref to C1 (`&#x8c;`).
- **Dependencies/integration:** `rmt-044` (`valid`, output).
- **Risks/study notes:** Legal in both versions but reasoning differs (per comment).

### `045.xml`
- **Purpose:** XML 1.1 counterpart of 044.
- **Dependencies/integration:** `rmt-045` (`valid`, output).
- **Risks/study notes:** Companion case for cross-version semantic rationale.

### `046.xml`
- **Purpose:** XML 1.0 element-content whitespace containing NEL.
- **Key symbols/config:** Content model `<!ELEMENT foo (foo*)>`.
- **Dependencies/integration:** `rmt-046` (`invalid`, output).
- **Risks/study notes:** Well-formed in both, validity differs by version.

### `047.xml`
- **Purpose:** XML 1.1 counterpart of 046.
- **Dependencies/integration:** `rmt-047` (`valid`, output).
- **Risks/study notes:** Validity flip under 1.1 whitespace rules.

### `048.xml`
- **Purpose:** XML 1.0 element-content whitespace containing LSEP.
- **Dependencies/integration:** `rmt-048` (`invalid`, output).
- **Risks/study notes:** Similar to NEL case but with Unicode line separator.

### `049.xml`
- **Purpose:** XML 1.1 counterpart of 048.
- **Dependencies/integration:** `rmt-049` (`valid`, output).
- **Risks/study notes:** Confirms LSEP acceptance in 1.1 validation context.

### `050.xml`
- **Purpose:** XML 1.0 entity-derived element whitespace from `&#x0d;`.
- **Key symbols/config:** Internal entity `e` equals CR char-ref.
- **Dependencies/integration:** `rmt-050` (`valid`, output).
- **Risks/study notes:** Entity replacement plus content-model whitespace conformance.

### `051.xml`
- **Purpose:** XML 1.1 counterpart of 050.
- **Dependencies/integration:** `rmt-051` (`valid`, output).
- **Risks/study notes:** Expected valid in both.

### `052.xml`
- **Purpose:** XML 1.0 entity text includes `&#x85;` (NEL), used in element content.
- **Dependencies/integration:** `rmt-052` (`invalid`, output).
- **Risks/study notes:** Tests that NEL via char-ref in entity is not `S` whitespace.

### `053.xml`
- **Purpose:** XML 1.1 counterpart of 052.
- **Dependencies/integration:** `rmt-053` (`invalid`, output).
- **Risks/study notes:** Invalid in both despite input normalization behavior.

### `054.xml`
- **Purpose:** XML 1.1 with entity value containing char-ref to C0 control.
- **Key symbols/config:** `<!ENTITY e "&#x0c;">`, used as `&e;`.
- **Dependencies/integration:** `rmt-054` (`valid`, output).
- **Risks/study notes:** Explicitly documents spec ambiguity around replacement text vs `content` grammar.

### `055.xml`
- **Purpose:** XML declaration contains Latin-1 NEL between pseudo-attributes.
- **Dependencies/integration:** `rmt-055` (`error`).
- **Risks/study notes:** Fragile byte-level testcase; declaration-tokenization edge.

### `056.xml`
- **Purpose:** XML declaration contains UTF-8 NEL between pseudo-attributes.
- **Dependencies/integration:** `rmt-056` (`error`).
- **Risks/study notes:** UTF-8 encoded counterpart of 055.

### `057.xml`
- **Purpose:** XML declaration contains UTF-8 LSEP between pseudo-attributes.
- **Dependencies/integration:** `rmt-057` (`error`).
- **Risks/study notes:** Another declaration lexical-boundary case; sensitive to normalization before decl parse.

### `testcases.dtd`
- **Purpose:** DTD schema for XML conformance test catalogs (`TESTSUITE`/`TESTCASES`/`TEST`).
- **Important symbols/config:**  
  - `TEST` attrs: `ID`, `URI`, `TYPE(valid|invalid|not-wf|error)`, `ENTITIES`, `OUTPUT`, `OUTPUT3`, `SECTIONS`, `NAMESPACE`.  
  - Hierarchy: `TESTSUITE -> TESTCASES+`; `TESTCASES -> (TEST|TESTCASES)*`.
- **Dependencies/integration:** Governs structure for `xmlconf.xml` and included `xml11.xml`.
- **Risks/study notes:** Comments define expected parser obligations; suite semantics depend on correct interpretation of `TYPE` and `ENTITIES`.

### `xml11.xml`
- **Purpose:** Main manifest listing XML 1.1-focused tests (`rmt-001`…`rmt-057`) with expected outcomes.
- **Important symbols/config:** Per-test metadata: `VERSION`, `RECOMMENDATION`, `SECTIONS`, `URI`, `TYPE`, `ENTITIES`, optional `OUTPUT`.
- **Dependencies/integration:** References all per-case files (`001.xml` etc.) and expected canonical outputs under `out/`.
- **Risks/study notes:** This is the authoritative oracle for pass/fail classification; mismatches against comments or parser mode (validating/nonvalidating) can cause confusion.

### `xmlconf.xml`
- **Purpose:** Top-level suite aggregator for this sub-suite.
- **Important symbols/config:**  
  - XML stylesheet PI for presentation.  
  - DOCTYPE binds `testcases.dtd`.  
  - Internal entity `eduni-xml11` includes `xml11.xml`.
- **Dependencies/integration:** Entry point consumed by harnesses expecting a `TESTSUITE` document.
- **Risks/study notes:** Relies on entity expansion and DTD availability; failures in external entity loading can hide all child tests.

