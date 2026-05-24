# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/namespaces/testcases.dtd

Source group: `group-015391-f15ebd40c450`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/namespaces/testcases.dtd`

- **Purpose**
  - Defines the schema for XML conformance test catalogs used by this suite (`TESTSUITE`, nested `TESTCASES`, and individual `TEST` records).
  - Encodes metadata needed for automated parser evaluation, including validity class, required entity behavior, canonical output expectations, and source URI.

- **Important symbols / configuration**
  - `TESTSUITE (TESTCASES+)` with optional `PROFILE`.
  - `TESTCASES (TEST|TESTCASES)*` with optional `PROFILE` for hierarchical grouping.
  - `TEST` mixed content (`#PCDATA|EM|B`) plus required attributes:
    - `ID` (XML `ID`, required/unique by type rules),
    - `SECTIONS`, `TYPE` (`valid|invalid|not-wf|error`), `URI`.
  - Optional/behavioral attributes:
    - `ENTITIES` (`both|none|parameter|general`, default `none`),
    - `OUTPUT`, `OUTPUT3` (canonical-form comparison targets),
    - `NAMESPACE` (`yes|no`, default `yes`).
  - Presentation-only helper elements: `EM`, `B`.

- **Dependencies**
  - Consumed by XML files via `<!DOCTYPE ... SYSTEM "testcases.dtd">`.
  - Assumes referenced test documents and optional canonical output files exist at relative URIs.

- **Integration role in Qt test tree**
  - Acts as contract for the XML test catalog that `qxmlstream`-related tests can parse and classify.
  - Enables test runners to distinguish expected outcomes (well-formedness/validity/error-tolerance) and namespace applicability.

- **Risks / caveats**
  - DTD-era constraints: limited expressiveness; semantic checks (e.g., meaning of `SECTIONS`) are outside schema enforcement.
  - Defaults (`NAMESPACE="yes"`, `ENTITIES="none"`) can silently affect interpretation if omitted.
  - `OUTPUT`/`OUTPUT3` imply strict canonicalization requirements; fragile if output files or canonicalization logic diverge.

- **Study notes**
  - Focus on `TYPE` × `ENTITIES` interaction: it drives nuanced parser pass/fail rules.
  - Track how runner uses `OUTPUT` vs `OUTPUT3`; they represent different canonical forms.
  - `TESTSUITE` vs `TESTCASES` root distinction is intentional for compatibility reasons noted in comments.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/namespaces/xmlconf.xml`

- **Purpose**
  - Top-level aggregator for Richard Tobin’s XML Namespaces conformance tests.
  - Pulls multiple sub-suites into one `TESTSUITE` document.

- **Important symbols / configuration**
  - XML stylesheet PI: `xmlconformance.xsl` (`type="text/xsl"`) for human-readable rendering workflows.
  - DOCTYPE binds to `testcases.dtd` and declares two external general entities:
    - `rmt-ns10` -> `1.0/rmt-ns10.xml`
    - `rmt-ns11` -> `1.1/rmt-ns11.xml`
  - `TESTSUITE PROFILE="Richard Tobin's XML Namespaces test suite 14 Feb 2003"` with body composed by entity expansion (`&rmt-ns10;`, `&rmt-ns11;`).

- **Dependencies**
  - Hard dependency on local `testcases.dtd`.
  - External entity files under `1.0/` and `1.1/`.
  - Optional display dependency on `xmlconformance.xsl`.

- **Integration role in Qt test tree**
  - Single entry point for namespace test catalog ingestion.
  - Lets test infrastructure load both XML 1.0 and 1.1 namespace cases through one document.

- **Risks / caveats**
  - Requires parser settings that allow DTD and external entity resolution; secure-default parsers may block these.
  - Missing entity files or wrong base URI breaks suite assembly.
  - Relative paths make execution sensitive to working directory/base URI handling.

- **Study notes**
  - Verify whether Qt’s test harness resolves external entities from filesystem paths used here.
  - Confirm whether XML 1.1 subset is executed or filtered depending on parser capability/config.

