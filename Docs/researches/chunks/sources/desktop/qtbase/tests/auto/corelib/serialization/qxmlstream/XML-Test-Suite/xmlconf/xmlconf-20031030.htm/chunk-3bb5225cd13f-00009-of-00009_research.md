## Chunk Notes: [`xmlconf-20031030.htm`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/xmlconf-20031030.htm)

- **Purpose**
  - This chunk is the tail of the XML conformance catalog HTML, listing many **negative/edge tests** and ending with the document’s “Optional Errors” section plus contributor list.
  - It acts as metadata for test cases: each entry records rule section, test ID, recommendation level, source collection, and a short intent description.

- **Important symbols/configuration in this chunk**
  - Repeated metadata fields: `Sections [Rules]`, `Test ID`, `RECOMMENDATION`, `Collection` (and occasionally `Entities`).
  - Prominent test families in this chunk:
    - `ibm-not-wf-P87-*`: illegal `CombiningChar` as second char of PI target in DTD PI.
    - `ibm-not-wf-P88-*`: illegal `Digit` in same PI-target position.
    - `ibm-not-wf-P89-*`: illegal `Extender` in same PI-target position.
  - Mixed recommendation tracks: `XML1.0`, `XML1.1`, and `XML1.0-errata2e`.
  - Namespace-focused cases: `rmt-ns10-*` (reserved `xml/xmlns` prefix rules, colon usage, relative namespace URI deprecation).
  - Encoding-focused cases: EUC-JP, ISO-2022-JP, Shift_JIS support/behavior.
  - Anchors/structure markers: `name="error"` (optional errors section) and `name="contrib"` (contributors).

- **Dependencies**
  - Depends on external suite assets referenced by `Test ID` and `Collection` (IBM, Richard Tobin suites, OASIS/NIST, Sun, Fuji Xerox, James Clark).
  - Semantically depends on XML spec rule mappings (WFC/VC and errata IDs like `E27`, `E38`, `E55`, `E57`).

- **Integration role**
  - Serves as a **manifest/descriptor layer** for parser conformance runs: tests are grouped and labeled with expected spec context and severity class (not-well-formed, invalid, optional error behavior).
  - Helps a harness/reporting layer classify expected outcomes without embedding logic in code.

- **Risks / pitfalls**
  - High volume of near-duplicate rows increases risk of misclassification if parsed mechanically.
  - Some tests are explicitly “optional error” behavior; treating them as hard pass/fail can produce false conformance conclusions.
  - Multi-version recommendations (1.0/1.1/errata) require version-aware expectation handling.
  - External-encoding tests can fail due to environment/decoder support, not core XML grammar logic.
  - Contributor list contains a duplicate name entry (“Jonathan Marsh”), signaling possible non-normalized source content.

- **Study notes**
  - Focus first on rule clusters in this chunk: PI target name-char legality (P87/P88/P89), namespace reserved-prefix constraints (`NE05`, `NE08`), entity declaration constraints (`4.1`), and encoding error behavior (`4.3.3`).
  - Treat this file as authoritative metadata text, not executable logic; validate behavior against the referenced per-test XML/DTD/ENT files when deeper analysis is needed.
