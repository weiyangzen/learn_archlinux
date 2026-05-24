### CHUNK Notes: `xmlconf-20031030.htm` (chunk-3bb5225cd13f-00008-of-00009)

**Purpose**
- This chunk is a catalog slice of XML conformance test metadata, formatted as repeated HTML tables.
- It documents many **negative (not-wf)** test cases, mostly from IBM XML Conformance Test Suite productions 85–87, plus a few other suites.

**Important symbols / configuration in this chunk**
- Repeated fields per test entry:
  - `Sections [Rules]` (often `B.` here; some earlier entries show `41.[68]`, `5`, `5.3`).
  - `Test ID` (e.g., `ibm-not-wf-P85-ibm85n###.xml`, `rmt-ns10-036`, `not-wf-sa-077`).
  - `RECOMMENDATION` (`XML1.0`, `NS1.1` in visible entries).
  - `Collection` (IBM suite, James Clark XMLTEST, Richard Tobin NS suites).
  - Free-text description of the violation.
- Dominant case pattern:
  - “Tests BaseChar/Ideographic/CombiningChar with an illegal character … in the `PITarget` in PI in the DTD.”
- Test-ID namespaces imply organization by production (`P85`, `P86`, `P87`) and case number.

**Dependencies**
- Depends on external test files referenced by `Test ID` (XML files not present in this chunk).
- Depends on XML spec rule mapping (Appendix `B.` character classes, and other listed rules).
- Depends on XML parser/test harness logic elsewhere that interprets this manifest-like HTML.

**Integration role**
- Acts as a metadata index used to map test files to:
  - expected validity class (mostly “not well-formed”),
  - applicable spec section/rule,
  - human-readable failure intent.
- Supports coverage of parser behavior around identifier character legality and namespace/entity constraints.

**Risks / quality concerns observed in this chunk**
- Extremely repetitive HTML table structure increases parser fragility if consumers scrape by layout instead of semantics.
- Entries are partially truncated at chunk boundaries (start and end), so this view is incomplete.
- At least one visible suspicious/possibly malformed description (`ibm85n75`: `#x` without digits), which may indicate source-data inconsistency.
- Uses legacy HTML with presentational attributes (`bgcolor`, widths), not robust for strict machine parsing.

**Study notes**
- For parser-behavior study, group these cases by character class (`BaseChar`, `Ideographic`, `CombiningChar`) and by position (“first/second character in PITarget”).
- Cross-check `B.` rule cases against the XML 1.0 character production to confirm each code point is intentionally illegal.
- Verify harness expectation handling for mixed recommendations (`XML1.0` vs `NS1.1`) and mixed suites in one manifest.
