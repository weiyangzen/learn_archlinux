# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/namespaces/errata-1e/testcases.dtd

Source group: `group-015397-c48cbdbc2497`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `NE13a.xml`
- **Purpose:** Negative namespace conformance case: verifies a parser rejects declaring the reserved `xml` namespace URI as the *default* namespace.
- **Important symbols/configuration:** Root `<foo xmlns="http://www.w3.org/XML/1998/namespace"/>`; inline DTD declares `foo` and an `xmlns` attribute.
- **Dependencies:** XML Namespaces errata rule NE13; consumed via suite metadata (`errata1e.xml`).
- **Integration role:** Acts as a `not-wf` input for `qxmlstream`/XML parser behavior checks.
- **Risks:** Parser implementations that only check URI syntactically may miss the reserved-namespace constraint; DTD presence can mask that this is a namespace rule, not validity rule.
- **Study notes:** Distinguish “reserved prefix binding rules” from ordinary namespace declarations; this test targets namespace well-formedness.

### `NE13b.xml`
- **Purpose:** Negative case for declaring the reserved `xmlns` namespace URI as the default namespace.
- **Important symbols/configuration:** `<foo xmlns="http://www.w3.org/2000/xmlns/"/>` with same minimal DTD scaffold as `NE13a.xml`.
- **Dependencies:** NE13 erratum semantics; indexed by `errata1e.xml`.
- **Integration role:** Another `not-wf` namespace enforcement sample, complementary to `NE13a.xml`.
- **Risks:** Parsers that treat `xmlns` URI as ordinary namespace data may incorrectly accept.
- **Study notes:** This complements prefix-level `xmlns` restrictions by testing default namespace misuse.

### `NE13c.xml`
- **Purpose:** Negative case ensuring elements cannot use the reserved prefix `xmlns`.
- **Important symbols/configuration:** DTD declares `<!ELEMENT xmlns:foo EMPTY>` and instance `<xmlns:foo/>`.
- **Dependencies:** Namespace prefix reservation rules under NE13.
- **Integration role:** `not-wf` coverage for QName/prefix validation path (not just URI binding path).
- **Risks:** QName tokenization that defers prefix legality checks could accept too far into parse pipeline.
- **Study notes:** Useful to separate errors triggered by element names vs namespace declaration attributes.

### `errata1e.xml`
- **Purpose:** Test manifest for this errata subset, mapping each NE13 document to metadata.
- **Important symbols/configuration:** Three `<TEST>` entries with `RECOMMENDATION="NS1.0-errata1e"`, `SECTIONS="NE13"`, `TYPE="not-wf"`, IDs `rmt-ns-e1.0-13[a-c]`, and URIs to `NE13[a-c].xml`.
- **Dependencies:** Conforms to `testcases.dtd` structure for `<TESTCASES>/<TEST>`.
- **Integration role:** Discovery/index layer used by harnesses to enumerate expected-failure namespace tests.
- **Risks:** If harness ignores `TYPE` or `URI`, expected rejection semantics can be misreported.
- **Study notes:** IDs are stable anchors for regression tracking in parser test output.

### `testcases.dtd`
- **Purpose:** Defines the schema for XML conformance test catalogs (`TESTSUITE`, `TESTCASES`, `TEST`).
- **Important symbols/configuration:**  
  - `TESTSUITE (TESTCASES+)`, `TESTCASES (TEST|TESTCASES)*`  
  - `TEST` attributes: `ID`, `TYPE(valid|invalid|not-wf|error)`, `URI`, `SECTIONS`, `ENTITIES`, `NAMESPACE`, optional `OUTPUT/OUTPUT3`.
- **Dependencies:** Any manifest like `xmlconf.xml`/`errata1e.xml` depends on this grammar for validation and tooling assumptions.
- **Integration role:** Contract between test content authors and automated harnesses.
- **Risks:** DTD validates manifest shape, not semantic correctness of referenced XML tests; tooling may over-assume optional attributes.
- **Study notes:** `TYPE` semantics are crucial for expected outcomes; `ENTITIES` explains parser-behavior caveats for external entity handling.

### `xmlconf.xml`
- **Purpose:** Top-level suite entry point that assembles this errata test group into a `TESTSUITE`.
- **Important symbols/configuration:**  
  - `<!DOCTYPE TESTSUITE SYSTEM "testcases.dtd" [ <!ENTITY eduni-nse SYSTEM "errata1e.xml"> ]>`  
  - Entity expansion `&eduni-nse;` injects the testcase list.
- **Dependencies:** `testcases.dtd` for structure, `errata1e.xml` for concrete tests, optional stylesheet `xmlconformance.xsl` for presentation.
- **Integration role:** Loader/root manifest harnesses can target to ingest the whole errata-1e subset.
- **Risks:** External entity resolution or path issues can prevent testcase discovery; secure parser configs that disable external entities may need local pre-expansion strategy.
- **Study notes:** This is composition glue; behavioral expectations live in referenced `TEST` entries and source XML files.

