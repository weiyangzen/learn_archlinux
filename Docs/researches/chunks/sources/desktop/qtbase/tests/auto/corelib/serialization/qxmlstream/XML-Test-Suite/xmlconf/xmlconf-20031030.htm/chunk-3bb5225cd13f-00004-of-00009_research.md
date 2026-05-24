### `xmlconf-20031030.htm` (chunk `3bb5225cd13f-00004-of-00009`)

- **Purpose:** This chunk is a metadata catalog of XML conformance cases (mostly `not-wf` failures) for XML character and naming rules, not executable test logic.
- **Primary focus in this slice:** Rule areas around **XML spec §2.2 (Char)** and **§2.3 (Name / literals / attribute value syntax)**, plus some entries tagged with **4.1**.
- **Important fields/symbols:** Repeating table schema with `Sections [Rules]`, `Test ID`, `RECOMMENDATION` (`XML1.0` vs `XML1.1`), `Collection`, optional `Entities` (e.g., `general`), and prose describing the invalid construct.
- **Test-ID families visible:**  
  `ibm-not-wf-P02/P03/P04/P04a/P05/P09/P10/P11/P12/P13...`, `rmt-*` (Richard Tobin XML 1.1), `not-wf-sa-*` (James Clark), `o-p*fail*` (OASIS/NIST), `pubid*` (Sun).
- **Behavioral coverage represented:** Illegal control chars (`#x00`, C0/C1 ranges), surrogate/noncharacter code points (`#xD800`, `#xFFFE`, `#xFFFF`), invalid name start/name chars, malformed entity/attribute/system/public literals, quote mismatches, and illegal `<` / `&` in attribute values.
- **Dependencies:** This HTML depends on external testcase files referenced by `Test ID`; it is a manifest/index layer and does not contain the test inputs themselves.
- **Integration role in repo context:** Serves as a reference map for qxmlstream XML conformance coverage, helping correlate parser outcomes with official suite IDs and XML version applicability.
- **Risks/limitations:**  
  Repetition and near-duplicate IDs/descriptions are common; some IDs appear under different recommendation contexts (XML 1.0 vs 1.1), so consumers must disambiguate by full row metadata, not ID prefix alone.
- **Study notes:**  
  Treat this as authoritative metadata for expected well-formedness class per XML version; when analyzing parser failures, pair `Test ID + RECOMMENDATION + rule section` to avoid incorrect expectations.
