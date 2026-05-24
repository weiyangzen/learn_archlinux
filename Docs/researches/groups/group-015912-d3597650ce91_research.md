### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/invalid/P46/ibm46i01.xml`

- **Purpose**: XML 1.1 conformance fixture for an `invalid` case where element-only content is polluted by character data via internal entity expansion.
- **Important symbols/config**:
  - XML declaration: `version="1.1"`.
  - Internal DTD:
    - `<!ENTITY int "&#x85;">` (NEL code point).
    - `<!ELEMENT root (a)>` and `<!ELEMENT a EMPTY>` enforce element-only content model.
  - Instance body: `<root>&int; <a/></root>` inserts `&#x85;` before child element.
- **Dependencies**:
  - Depends on XML processor behavior for internal general entity expansion and content-model validation.
  - Catalog linkage: referenced by `ibm/xml-1.1/ibm_invalid.xml` and `xmlconf/finalCatalog.xml` as `TYPE="invalid"`, `SECTIONS="3.2.1, 2.2"`.
- **Integration role in Qt test harness**:
  - Part of bundled W3C/IBM XML-Test-Suite data consumed by `tst_qxmlstream.cpp` via `finalCatalog.xml`.
  - Current Qt harness skips all `VERSION="1.1"` testcases in `TestSuiteHandler::endElement`, so this file is present as corpus coverage but not currently executed in that suite path.
- **Risks**:
  - Spec-version sensitivity: expected outcome depends on exact XML 1.1 whitespace/content rules used by the test suite revision.
  - Parser behavior differences around `&#x85;` normalization can flip pass/fail for this edge case.
- **Study notes**:
  - Minimal repro for “entity-expanded character data inside element-only content.”
  - Pair this with `ibm46i02.xml` to compare behavior across two specific Unicode line-separator code points.

---

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/invalid/P46/ibm46i02.xml`

- **Purpose**: Same conformance scenario as `ibm46i01.xml`, but uses a different separator character to probe parser handling consistency.
- **Important symbols/config**:
  - XML declaration: `version="1.1"`.
  - Internal DTD:
    - `<!ENTITY int "&#x2028;">` (Unicode line separator).
    - `<!ELEMENT root (a)>`, `<!ELEMENT a EMPTY>`.
  - Instance body: `<root>&int; <a/></root>` injects `&#x2028;` into element-only content.
- **Dependencies**:
  - Same dependency profile: internal entity expansion + DTD content-model checking.
  - Catalog metadata marks it `TYPE="invalid"` with IBM XML 1.1 profile (`ID="ibm-1-1-valid-P46-ibm46i02.xml"` in catalog text).
- **Integration role in Qt test harness**:
  - Included in XML-Test-Suite catalog pipeline used by `tst_qxmlstream`.
  - Also skipped by current Qt suite logic because it is `VERSION="1.1"`.
- **Risks**:
  - Same spec-revision sensitivity as `ibm46i01.xml`.
  - Potential inconsistent handling between `&#x85;` and `&#x2028;` can reveal normalization/whitespace classification bugs.
- **Study notes**:
  - Controlled variant test: only entity code point differs from `ibm46i01.xml`.
  - Useful for pinpointing whether failures are generic element-only validation issues or code point-specific parsing behavior.
