## `ibm02n01.xml`
- **Purpose:** Negative XML 1.1 WF case for forbidden `#x01` in multiple contexts.
- **Important symbols/config:** `<?xml version="1.1" encoding="UTF-8"?>`; invalid char appears in comment, PI data, element text, and CDATA.
- **Dependencies/integration/risks/study notes:** Consumed by qxmlstream XML conformance harness; validates uniform invalid-char rejection across token types; editors may hide/control-strip `#x01`.

## `ibm02n02.xml`
- **Purpose:** Negative WF case for `#x02`.
- **Important symbols/config:** XML 1.1 + UTF-8; `#x02` injected in comment/PI/text/CDATA.
- **Dependencies/integration/risks/study notes:** Ensures parser does not special-case context; control bytes can be mangled by tooling.

## `ibm02n03.xml`
- **Purpose:** Negative WF case for `#x03`.
- **Important symbols/config:** Same structure as prior, with raw `#x03` in comment/PI/content/CDATA.
- **Dependencies/integration/risks/study notes:** Regression guard for low-control rejection; representation of raw controls is fragile in terminals/editors.

## `ibm02n04.xml`
- **Purpose:** Negative WF case for `#x04`.
- **Important symbols/config:** XML 1.1 document with `#x04` in comment, PI, text node, CDATA.
- **Dependencies/integration/risks/study notes:** Verifies tokenizer and text handling share char-validity checks.

## `ibm02n05.xml`
- **Purpose:** Negative WF case for `#x05`.
- **Important symbols/config:** Same pattern; invalid control embedded directly.
- **Dependencies/integration/risks/study notes:** Helps catch parsers that only validate markup, not character data.

## `ibm02n06.xml`
- **Purpose:** Negative WF case nominally for `#x06`.
- **Important symbols/config:** Comment/PI/CDATA mention `0x6`, but element text shows `#x05` (data inconsistency).
- **Dependencies/integration/risks/study notes:** Still invalid either way; useful for robustness to fixture labeling mistakes.

## `ibm02n07.xml`
- **Purpose:** Negative WF case nominally for `#x07`.
- **Important symbols/config:** Markup labels `0x7`; element text appears as `#x05` while CDATA carries `#x07`.
- **Dependencies/integration/risks/study notes:** Tests parser erroring despite mixed bad bytes; fixture inconsistency should be documented in harness notes.

## `ibm02n08.xml`
- **Purpose:** Negative WF case nominally for `#x08`.
- **Important symbols/config:** `0x8` in comment/PI/CDATA; element text appears `#x05`.
- **Dependencies/integration/risks/study notes:** Confirms fail-fast behavior independent of exact first failing byte.

## `ibm02n09.xml`
- **Purpose:** Negative WF case for NUL (`#x00`).
- **Important symbols/config:** Mentions `0x0`; includes NUL around CDATA area (often rendered invisibly).
- **Dependencies/integration/risks/study notes:** Critical because NUL handling differs by C/C++ APIs; file may be corrupted by tools that disallow embedded NUL.

## `ibm02n10.xml`
- **Purpose:** Negative WF case via entity value containing control `#x12`.
- **Important symbols/config:** Internal DTD: `<!ENTITY ent "BAD">`; root element is empty.
- **Dependencies/integration/risks/study notes:** Exercises DTD/entity-literal validation path; even unused entity declarations may trigger WF error depending on parser behavior.

## `ibm02n11.xml`
- **Purpose:** Negative WF case for `#x0B`.
- **Important symbols/config:** Invalid char in comment, PI, CDATA.
- **Dependencies/integration/risks/study notes:** Checks vertical-tab rejection in non-element-text contexts too.

## `ibm02n12.xml`
- **Purpose:** Negative WF case for `#x0C`.
- **Important symbols/config:** Invalid form-feed in comment/PI/CDATA.
- **Dependencies/integration/risks/study notes:** Guards against accepting control chars just because they are printable in some environments.

## `ibm02n13.xml`
- **Purpose:** Negative WF via character reference to disallowed control in entity replacement.
- **Important symbols/config:** DTD `<!ENTITY ent "BAD&#x86;">`; root uses `&ent;`.
- **Dependencies/integration/risks/study notes:** Validates expansion path (char refs in entity value) is checked against XML 1.1 Char constraints.

## `ibm02n14.xml`
- **Purpose:** Negative WF case for `#x0E`.
- **Important symbols/config:** `#x0E` in comment/PI/CDATA and raw text after CDATA.
- **Dependencies/integration/risks/study notes:** Confirms invalid-char detection both inside and outside CDATA boundaries.

## `ibm02n15.xml`
- **Purpose:** Negative WF case nominally for `#x0F`.
- **Important symbols/config:** Labels say `0xF` but displayed payload appears `#x0E` (fixture mismatch).
- **Dependencies/integration/risks/study notes:** Useful as “any invalid control should fail” case; track mismatch for debugging expected diagnostics.

## `ibm02n16.xml`
- **Purpose:** Negative WF case for `#x10`.
- **Important symbols/config:** Invalid char across comment, PI, CDATA, and trailing text.
- **Dependencies/integration/risks/study notes:** Continues control-range coverage in contiguous sequence.

## `ibm02n17.xml`
- **Purpose:** Negative WF case for `#x11`.
- **Important symbols/config:** Same injection pattern with `#x11`.
- **Dependencies/integration/risks/study notes:** Ensures no gaps in range-check logic.

## `ibm02n18.xml`
- **Purpose:** Negative WF case for `#x12`.
- **Important symbols/config:** `#x12` placed in comment/PI/CDATA/text.
- **Dependencies/integration/risks/study notes:** Cross-checks with entity-based `#x12` case (`ibm02n10.xml`).

## `ibm02n19.xml`
- **Purpose:** Negative WF case for `#x13`.
- **Important symbols/config:** Same structure; raw control in multiple syntactic zones.
- **Dependencies/integration/risks/study notes:** Helps verify consistent error location reporting.

## `ibm02n20.xml`
- **Purpose:** Negative WF case nominally for `#x14`.
- **Important symbols/config:** Comment/PI/CDATA label `0x14`; final text byte appears `#x13`.
- **Dependencies/integration/risks/study notes:** Fixture inconsistency; still valid negative test for forbidden control.

## `ibm02n21.xml`
- **Purpose:** Negative WF case for `#x15`.
- **Important symbols/config:** Raw `#x15` in text + CDATA and in comment/PI.
- **Dependencies/integration/risks/study notes:** Extends contiguous control-char test set.

## `ibm02n22.xml`
- **Purpose:** Negative WF case for `#x16`.
- **Important symbols/config:** Same template with `#x16`.
- **Dependencies/integration/risks/study notes:** Verifies parser rejects in both markup data and character data.

## `ibm02n23.xml`
- **Purpose:** Negative WF case for `#x17`.
- **Important symbols/config:** Control char repeated in comment, PI, element text, CDATA.
- **Dependencies/integration/risks/study notes:** Detects any tokenizer branch that skips comment/PI validation.

## `ibm02n24.xml`
- **Purpose:** Negative WF case for `#x18`.
- **Important symbols/config:** Same pattern with `#x18`.
- **Dependencies/integration/risks/study notes:** Range coverage for C0 controls.

## `ibm02n25.xml`
- **Purpose:** Negative WF case for `#x19`.
- **Important symbols/config:** `#x19` appears directly in all main constructs.
- **Dependencies/integration/risks/study notes:** Conformance check for XML 1.1 disallowed controls.

## `ibm02n26.xml`
- **Purpose:** Negative WF case for `#x1A`.
- **Important symbols/config:** Same structure.
- **Dependencies/integration/risks/study notes:** Reinforces contiguous control test ladder.

## `ibm02n27.xml`
- **Purpose:** Negative WF case for `#x1B`.
- **Important symbols/config:** ESC control injected in comment/PI/text/CDATA.
- **Dependencies/integration/risks/study notes:** ESC can interact with terminals; careful when viewing/logging failures.

## `ibm02n28.xml`
- **Purpose:** Negative WF case for `#x1C`.
- **Important symbols/config:** Same template.
- **Dependencies/integration/risks/study notes:** Tests control separator handling.

## `ibm02n29.xml`
- **Purpose:** Negative WF case for `#x1D`.
- **Important symbols/config:** Same pattern with `#x1D`.
- **Dependencies/integration/risks/study notes:** Additional C0 validation coverage.

## `ibm02n30.xml`
- **Purpose:** Negative WF case for `#x1E`.
- **Important symbols/config:** Same pattern with `#x1E`.
- **Dependencies/integration/risks/study notes:** Ensures parser rejects near upper C0 boundary.

## `ibm02n31.xml`
- **Purpose:** Negative WF case for `#x1F`.
- **Important symbols/config:** Same pattern with `#x1F`.
- **Dependencies/integration/risks/study notes:** Completes C0 (`#x01..#x1F`) direct-byte sweep (excluding allowed whitespace handling nuances).

## `ibm02n32.xml`
- **Purpose:** Negative WF case for `#x7F` (DEL).
- **Important symbols/config:** DEL byte in comment/PI/text/CDATA.
- **Dependencies/integration/risks/study notes:** Moves coverage beyond C0 to additional forbidden controls.

## `ibm02n33.xml`
- **Purpose:** Negative WF case for `#x80`.
- **Important symbols/config:** Direct `#x80` in markup data and content.
- **Dependencies/integration/risks/study notes:** Checks C1 control rejection behavior in UTF-8 decoded stream.

## `ibm02n34.xml`
- **Purpose:** Negative WF case for `#x81`.
- **Important symbols/config:** Same pattern for `#x81`.
- **Dependencies/integration/risks/study notes:** Continues C1 coverage.

## `ibm02n35.xml`
- **Purpose:** Negative WF case for `#x82`.
- **Important symbols/config:** `#x82` across comment/PI/text/CDATA.
- **Dependencies/integration/risks/study notes:** Guards against permissive decoders accepting C1 as regular text.

## `ibm02n36.xml`
- **Purpose:** Negative WF case for `#x83`.
- **Important symbols/config:** `#x83` in comment/PI/CDATA plus trailing text.
- **Dependencies/integration/risks/study notes:** Validates error detection after CDATA termination too.

## `ibm02n37.xml`
- **Purpose:** Negative WF case for `#x84`.
- **Important symbols/config:** Same style with `#x84`.
- **Dependencies/integration/risks/study notes:** Adds single-point C1 check with text+CDATA duplication.

## `ibm02n38.xml`
- **Purpose:** Negative WF mixed-label fixture in C1 range.
- **Important symbols/config:** Comment says `0x82`, PI says `0x83`, CDATA says `0x84`.
- **Dependencies/integration/risks/study notes:** Good “inconsistent metadata” robustness case; parser should still fail on actual invalid bytes.

## `ibm02n39.xml`
- **Purpose:** Negative WF case for `#x86`.
- **Important symbols/config:** Control in comment/PI/CDATA (no obvious raw pre-CDATA text).
- **Dependencies/integration/risks/study notes:** Complements entity-ref-based `#x86` case in `ibm02n13.xml`.

## `ibm02n40.xml`
- **Purpose:** Negative WF case for `#x87`.
- **Important symbols/config:** `#x87` in comment/PI/text/CDATA.
- **Dependencies/integration/risks/study notes:** Reinforces C1 rejection in multiple parser states.

## `ibm02n41.xml`
- **Purpose:** Negative WF case for `#x88`.
- **Important symbols/config:** Same pattern with CDATA emphasis.
- **Dependencies/integration/risks/study notes:** Confirms char validity checks inside CDATA sections.

## `ibm02n42.xml`
- **Purpose:** Negative WF case for `#x89`.
- **Important symbols/config:** `#x89` in comment/PI/text/CDATA.
- **Dependencies/integration/risks/study notes:** Additional C1 coverage.

## `ibm02n43.xml`
- **Purpose:** Negative WF case for `#x8A`.
- **Important symbols/config:** Same template.
- **Dependencies/integration/risks/study notes:** Continuation of C1 range sweep.

## `ibm02n44.xml`
- **Purpose:** Negative WF case for `#x8B`.
- **Important symbols/config:** Same pattern with direct byte usage.
- **Dependencies/integration/risks/study notes:** Ensures parser does not silently normalize forbidden C1 controls.

## `ibm02n45.xml`
- **Purpose:** Negative WF case for `#x8C`.
- **Important symbols/config:** `#x8C` in comment/PI/text/CDATA.
- **Dependencies/integration/risks/study notes:** Same integration role in conformance matrix.

## `ibm02n46.xml`
- **Purpose:** Negative WF case for `#x8D`.
- **Important symbols/config:** Direct forbidden C1 control repeated.
- **Dependencies/integration/risks/study notes:** Useful for detecting off-by-one range bugs.

## `ibm02n47.xml`
- **Purpose:** Negative WF case for `#x8E`.
- **Important symbols/config:** Same template.
- **Dependencies/integration/risks/study notes:** Maintains contiguous control coverage.

## `ibm02n48.xml`
- **Purpose:** Negative WF case for `#x8F`.
- **Important symbols/config:** Same pattern.
- **Dependencies/integration/risks/study notes:** Ensures parser errors before building partial DOM/token stream.

## `ibm02n49.xml`
- **Purpose:** Negative WF case for `#x90`.
- **Important symbols/config:** C1 control in all major textual locations.
- **Dependencies/integration/risks/study notes:** Start of higher C1 block checks.

## `ibm02n50.xml`
- **Purpose:** Negative WF case for `#x91`.
- **Important symbols/config:** Same pattern.
- **Dependencies/integration/risks/study notes:** Reinforces C1-char ban logic.

## `ibm02n51.xml`
- **Purpose:** Negative WF case for `#x92`.
- **Important symbols/config:** Same pattern.
- **Dependencies/integration/risks/study notes:** Adds resilience against platform-dependent byte interpretation.

## `ibm02n52.xml`
- **Purpose:** Negative WF case for `#x93`.
- **Important symbols/config:** Same pattern.
- **Dependencies/integration/risks/study notes:** Conformance coverage continuation.

## `ibm02n53.xml`
- **Purpose:** Negative WF case for `#x94`.
- **Important symbols/config:** Same pattern.
- **Dependencies/integration/risks/study notes:** Range-check regression guard.

## `ibm02n54.xml`
- **Purpose:** Negative WF case for `#x95`.
- **Important symbols/config:** Same pattern.
- **Dependencies/integration/risks/study notes:** Continues C1 sweep.

## `ibm02n55.xml`
- **Purpose:** Negative WF case for `#x96`.
- **Important symbols/config:** Same pattern.
- **Dependencies/integration/risks/study notes:** Ensures uniform handling across neighboring code points.

## `ibm02n56.xml`
- **Purpose:** Negative WF case for `#x97`.
- **Important symbols/config:** Same pattern.
- **Dependencies/integration/risks/study notes:** Additional contiguous-range validator case.

## `ibm02n57.xml`
- **Purpose:** Negative WF case for `#x98`.
- **Important symbols/config:** Same pattern.
- **Dependencies/integration/risks/study notes:** End of near-complete C1 subset before `0x99` anomaly.

## `ibm02n58.xml`
- **Purpose:** Negative WF case for `#x99` with encoding corruption artifacts.
- **Important symbols/config:** PI spacing differs; element text shows replacement chars (`��`) plus `#x99` in CDATA text.
- **Dependencies/integration/risks/study notes:** High risk of fixture encoding damage; still valuable for parser behavior under malformed/ill-decoded bytes.

## `ibm02n59.xml`
- **Purpose:** Negative WF case for `#x9A`.
- **Important symbols/config:** Standard pattern resumes with direct `#x9A`.
- **Dependencies/integration/risks/study notes:** Continues upper-C1 range testing.

## `ibm02n60.xml`
- **Purpose:** Negative WF case for `#x9B`.
- **Important symbols/config:** Same pattern.
- **Dependencies/integration/risks/study notes:** Detects late-range boundary errors.

## `ibm02n61.xml`
- **Purpose:** Negative WF case for `#x9C`.
- **Important symbols/config:** Same pattern.
- **Dependencies/integration/risks/study notes:** Contributes to broad forbidden-char matrix.

## `ibm02n62.xml`
- **Purpose:** Negative WF case for `#x9D`.
- **Important symbols/config:** Same pattern.
- **Dependencies/integration/risks/study notes:** Coverage of high C1 controls.

## `ibm02n63.xml`
- **Purpose:** Negative WF case for `#x9E`.
- **Important symbols/config:** Same pattern.
- **Dependencies/integration/risks/study notes:** Final direct C1 case in this contiguous set.

## `ibm02n64.ent`
- **Purpose:** External entity fixture containing many forbidden controls inside a comment.
- **Important symbols/config:** Declares XML `1.0`/UTF-8; comment lists control/noncharacter code points with raw bytes.
- **Dependencies/integration/risks/study notes:** Loaded by `ibm02n64.xml`; tests external entity parsing and comment-char validation; extremely vulnerable to editor normalization.

## `ibm02n64.xml`
- **Purpose:** Harness file to import `ibm02n64.ent` and trigger failure via external entity content.
- **Important symbols/config:** XML 1.1; DTD with `<!ENTITY e SYSTEM "ibm02n64.ent">`; root expands `&e;`.
- **Dependencies/integration/risks/study notes:** Depends on relative entity resolution; verifies parser validates external replacement text, not just main document.

## `ibm02n65.ent`
- **Purpose:** External entity fixture with forbidden controls inside PI data.
- **Important symbols/config:** XML 1.0; `<?BADPI ... ?>` contains wide set of bad code points.
- **Dependencies/integration/risks/study notes:** Used by `ibm02n65.xml`; tests PI-token validation path in external entity context.

## `ibm02n65.xml`
- **Purpose:** Wrapper to include `ibm02n65.ent`.
- **Important symbols/config:** DTD external entity `e` then `<root>&e;</root>`.
- **Dependencies/integration/risks/study notes:** Ensures entity expansion pipeline surfaces WF error originating from external PI payload.

## `ibm02n66.ent`
- **Purpose:** External entity fixture with malformed CDATA-like construct plus forbidden chars.
- **Important symbols/config:** Starts with `![CDATA[` (missing `<`), XML 1.0 declaration, then broad control-char list and closes `]]>`.
- **Dependencies/integration/risks/study notes:** Used by `ibm02n66.xml`; tests parser resilience to malformed markup in external entities plus illegal chars.

## `ibm02n66.xml`
- **Purpose:** Wrapper to include malformed/invalid external entity `ibm02n66.ent`.
- **Important symbols/config:** DTD `SYSTEM` entity `e`; root expands `&e;`.
- **Dependencies/integration/risks/study notes:** Validates combined entity resolution + markup WF error propagation.

## `ibm02n67.xml`
- **Purpose:** Negative WF case for isolated surrogate `#xD800`.
- **Important symbols/config:** XML 1.1; surrogate shown as replacement glyphs in comment/PI/text/CDATA.
- **Dependencies/integration/risks/study notes:** Critical Unicode-scalar test; display corruption expected, but semantic target is “invalid scalar value”.

## `ibm02n68.xml`
- **Purpose:** Negative WF case for noncharacter `#xFFFE` literal.
- **Important symbols/config:** `#xFFFE` inserted directly in comment/PI/text/CDATA.
- **Dependencies/integration/risks/study notes:** Verifies parser rejects forbidden noncharacters in literal form.

## `ibm02n69.xml`
- **Purpose:** Negative WF case for noncharacter `#xFFFF` literal.
- **Important symbols/config:** Direct `#xFFFF` in comment/PI/text/CDATA.
- **Dependencies/integration/risks/study notes:** Companion to `ibm02n68`; checks adjacent noncharacter handling.

## `ibm02n70.xml`
- **Purpose:** Negative WF case for noncharacter `#xFFFE` via character reference.
- **Important symbols/config:** Uses `&#xFFFE;` in comment text, PI data, element content, and CDATA text.
- **Dependencies/integration/risks/study notes:** Ensures char-ref resolution still enforces XML 1.1 forbidden scalar rules.

## `ibm02n71.xml`
- **Purpose:** Negative WF case for noncharacter `#xFFFF` via character reference.
- **Important symbols/config:** Uses `&#xFFFF;` analogously to previous file.
- **Dependencies/integration/risks/study notes:** Completes literal vs char-ref noncharacter matrix; good final guard for reference-expansion validation.
