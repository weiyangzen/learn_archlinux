# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/xmlconformance.msxsl

Source group: `group-015378-80c71fa1f6ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/REUSE.toml`
- **Purpose:** Declares per-path SPDX copyright/license metadata for mixed-origin XML test assets.
- **Important symbols/config:** `version = 1`; multiple `[[annotations]]` blocks with `path`, `precedence = "closest"`, `SPDX-FileCopyrightText`, `SPDX-License-Identifier`, and review comments (`"double check the license"`).
- **Dependencies:** REUSE tooling/SPDX-aware compliance checks.
- **Integration role:** Makes third-party conformance corpus legally trackable inside Qt test sources.
- **Risks:** Several entries are flagged for manual verification; one entry pairs strong copyright text with `CC0-1.0`, which may indicate unresolved provenance/licensing ambiguity.
- **Study notes:** Audit commented entries first (`weekly-*`, IBM blocks, `sun/valid/out/pe00.xml`) before redistribution decisions.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/changes.html`
- **Purpose:** Human-readable change log for the XML 1.0 Second Edition working draft (dated 15 March 2001).
- **Important symbols/config:** Main table columns: filename, collection, action, rationale, status; many “Closed” resolutions.
- **Dependencies:** Static HTML + linked CSS/images.
- **Integration role:** Explains why tests were added/removed/reclassified; useful for interpreting expected parser outcomes.
- **Risks:** Informational only (not machine-enforced); can drift from actual file state.
- **Study notes:** Many updates are spec-interpretation-driven (notably section 2.12 and canonical output adjustments), so behavior expectations depend on edition-specific XML rules.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/readme.html`
- **Purpose:** Top-level suite introduction and inventory for the OASIS/NIST XML conformance package.
- **Important symbols/config:** Declares version links, contact, and directory-by-directory breakdown (`xmlconf.xml`, stylesheets, `testcases.dtd`, contributor collections).
- **Dependencies:** Static HTML and external links.
- **Integration role:** Onboarding/reference doc describing what each collection contributes (Sun, James Clark, IBM, Fuji Xerox, OASIS/NIST).
- **Risks:** Historical external links may be stale; not authoritative for current filesystem content.
- **Study notes:** Good map for tracing each contributor’s test philosophy (binary parsing vs canonical output-focused tests).

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/testcases.dtd`
- **Purpose:** Core schema defining test suite structure and semantics.
- **Important symbols/config:** Elements `TESTSUITE`, `TESTCASES`, `TEST`, `EM`, `B`; key `TEST` attributes include `TYPE`, `ID`, `URI`, `SECTIONS`, `ENTITIES`, `OUTPUT`, `OUTPUT3`, `RECOMMENDATION`, `VERSION`, `NAMESPACE`.
- **Dependencies:** XML parser with DTD support and external entity resolution for included testcase docs.
- **Integration role:** Contract that all `xmlconf*.xml` manifests and contributor test descriptions follow.
- **Risks:** DTD-era modeling limits expressiveness; behavior depends on entity handling (explicitly called out in comments), which is sensitive in modern secure parser defaults.
- **Study notes:** Canonical output semantics (Second/Third form, plus XML 1.1 control-char rules) are central for output-comparison tests.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/xmlconf-20010315.xml`
- **Purpose:** Snapshot manifest for the 15 March 2001 working draft.
- **Important symbols/config:** DOCTYPE internal subset defines entity includes for Sun, James Clark, Fuji Xerox, OASIS, IBM; stylesheet PI points to `xmlconformance.msxsl`.
- **Dependencies:** `testcases.dtd` + referenced contributor XML files.
- **Integration role:** Historical assembly entry point for that draft’s combined test corpus.
- **Risks:** Profile string looks malformed (trailing parenthesis); relies on external entity loading.
- **Study notes:** Does not include later XML 1.1/Edinburgh additions present in newer manifest.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/xmlconf.xml`
- **Purpose:** Main aggregated test manifest (newer than 2001 snapshot).
- **Important symbols/config:** Adds IBM XML 1.1 entities and Edinburgh (`eduni`) errata/namespaces/XML1.1 collections; stylesheet PI uses `xmlconformance.xsl`.
- **Dependencies:** `testcases.dtd` + all referenced subtree files under `sun/`, `xmltest/`, `japanese/`, `oasis/`, `ibm/`, `eduni/`.
- **Integration role:** Primary machine-readable index likely consumed by conformance runners in this subtree.
- **Risks:** External-entity based inclusion can fail under secure parser settings; path correctness is mandatory.
- **Study notes:** `RECOMMENDATION` coverage broadens beyond XML 1.0 second edition via added collections.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/xmlconformance.msxsl`
- **Purpose:** Legacy IE5-oriented stylesheet that renders `TESTSUITE` XML as HTML report.
- **Important symbols/config:** Uses old WD-XSL namespace (`http://www.w3.org/TR/WD-xsl`), hardcoded explanatory/report text, and templates for `TESTSUITE`/`TEST`.
- **Dependencies:** Historical Microsoft XSL engine behavior; linked static assets.
- **Integration role:** Documentation/report generation for humans, not core parser-test execution.
- **Risks:** Very old XSL dialect; portability is low on modern XSLT processors.
- **Study notes:** Comments include unresolved merge-marker text, indicating archival/legacy maintenance quality.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/xmlconformance.xsl`
- **Purpose:** XSLT 1.0 report generator for the suite (more modern than `msxsl` variant).
- **Important symbols/config:** `xsl:output method="html"`; sorted test listings by `@SECTIONS`; displays `RECOMMENDATION` per test.
- **Dependencies:** XSLT 1.0 processor (e.g., Xalan-style tooling).
- **Integration role:** Produces human-readable conformance report from `xmlconf.xml`.
- **Risks:** Also contains merge-marker remnants in comments; generated report embeds dated/static governance links.
- **Study notes:** Better candidate than `msxsl` for reproducible modern report generation, but still historically frozen content.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/xmltest.zip`
- **Purpose:** Archived `xmltest` corpus payload (James Clark and related categories), including inputs and canonical outputs.
- **Important symbols/config:** Visible archive paths show large sets under `valid/`, `invalid/`, `not-wf/`, plus `ext-sa`, `not-sa`, `.ent` external entities, and `out/` expected output files.
- **Dependencies:** ZIP extraction plus XML parser behavior around external entities/encodings.
- **Integration role:** Bulk test data backing manifest references; drives parser conformance edge cases at scale.
- **Risks:** Provided view is raw archive bytes/listing, so integrity can’t be confirmed here; entity-heavy tests can conflict with hardened XXE defaults and may need controlled test harness settings.
- **Study notes:** Treat this as data fixture, not source logic; use `unzip -l`/checksum validation before relying on specific member files.

