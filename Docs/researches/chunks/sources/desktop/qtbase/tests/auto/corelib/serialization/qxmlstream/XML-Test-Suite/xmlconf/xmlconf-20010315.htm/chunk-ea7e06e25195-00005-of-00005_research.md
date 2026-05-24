## CHUNK Notes: `xmlconf-20010315.htm` (chunk `ea7e06e25195-00005-of-00005`)

- **Purpose**
  - This tail chunk is a catalog-style conformance manifest for XML 1.0 tests, mostly listing `not-wf` cases for invalid XML Names in PI targets (`PITarget`) inside DTD PIs, then finishing with “optional errors” cases and document contributors.

- **Important symbols/configuration in this chunk**
  - Repeating metadata fields per test: **Sections [Rules]**, **Test ID**, **Collection**, plus a short prose expectation.
  - Key rule area is `B.` (Appendix B name character classes), with categories:
    - `P85`: illegal **BaseChar** as first PITarget character.
    - `P86`: illegal **Ideographic** as first PITarget character.
    - `P87`: illegal **CombiningChar** as second PITarget character.
    - `P88`: illegal **Digit** as second PITarget character.
    - `P89`: illegal **Extender** as second PITarget character.
  - Named anchors: `error` (section 3.4 optional errors), `contrib` (contributors list).

- **Dependencies**
  - Depends on external test case files referenced by `Test ID` (e.g., `ibm-not-wf-P87-ibm87nXX.xml`, `pr-xml-shift_jis`), not embedded here.
  - Depends on XML 1.0 (Second Edition) conformance semantics, especially name-production constraints and encoding handling requirements.

- **Integration role in Qt `qxmlstream` test context**
  - Serves as a human-readable index/ground-truth mapping from test IDs to expected failure rationale and spec references.
  - Likely used as reference documentation alongside machine-consumed test inputs under `xmlconf/`, helping maintain expected parser behavior and diagnose failures.

- **Risks / gotchas**
  - High repetition and HTML-table formatting make automated scraping brittle.
  - At least one description appears malformed/incomplete (`ibm85n75` shows `#x` with missing codepoint), so consumers should trust raw testcase files over this prose when conflicts appear.
  - “Optional errors” section explicitly allows processor discretion for some cases; strict pass/fail interpretation can be environment/policy dependent.
  - Encoding-focused optional tests (`EUC-JP`, `ISO-2022-JP`, `Shift_JIS`) can fail due to platform codec availability rather than parser core logic.

- **Study notes**
  - ID prefixes are meaningful: `not-wf` = must be rejected as not well-formed; `o-`/`pe`/`uri`/`pr-xml-*`/`weekly-*` indicate optional/error-policy or encoding-focused suites.
  - This chunk is the file end: includes section `3.4 XML Documents with Optional Errors` and contributor list, then closes HTML.
