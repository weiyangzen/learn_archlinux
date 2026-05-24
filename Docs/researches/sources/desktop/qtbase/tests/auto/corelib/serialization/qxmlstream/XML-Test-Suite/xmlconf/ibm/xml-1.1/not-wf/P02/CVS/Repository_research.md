# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/not-wf/P02/CVS/Repository

Source group: `group-015916-99e9d4faf38a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/not-wf/P02/CVS/Entries`

**Purpose**
- CVS administrative index listing versioned members of XML 1.1 `not-wf/P02` test corpus (`ibm02n01` … `ibm02n71`, plus `.ent` companions for 64–66).

**Important symbols/configuration**
- Entry format is CVS `/<name>/<revision>/<timestamp>//`.
- Most files are at `1.1.1.1` (initial vendor/import revision).
- A few files were revised to `1.2` on `Mon Nov 10 2003` (`ibm02n09.xml`, `ibm02n10.xml`, `ibm02n13.xml`, `ibm02n58.xml`), indicating post-import fixes.
- `.ent` files (`ibm02n64.ent`, `ibm02n65.ent`, `ibm02n66.ent`) signal external-entity-based negative WF cases.
- Trailing `D` is CVS directory metadata (not a test case).

**Dependencies**
- Depends on CVS client semantics, plus presence of listed XML/ENT payload files in same directory.
- Indirectly consumed by Qt’s XML conformance test harness via filesystem contents, not via CVS logic at runtime.

**Integration role**
- Historical provenance/traceability for W3C/IBM XML Test Suite assets vendored into Qt tests.
- Helps explain why certain test files differ from original import state.

**Risks**
- Easy to misread as active test configuration; it is legacy VCS metadata.
- Revision skew (`1.2` subset) may affect reproducibility against other XML Test Suite snapshots.
- If packaging strips `CVS/`, no runtime issue expected, but provenance auditing is reduced.

**Study notes**
- Treat this as archival metadata only.
- If validating corpus integrity, focus on listed filenames/revisions and cross-check actual test files.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/not-wf/P02/CVS/Repository`

**Purpose**
- Stores CVS repository module path for this working directory.

**Important symbols/configuration**
- Value: `2001/XML-Test-Suite/xmlconf/ibm/xml-1.1/not-wf/P02`.
- Encodes canonical upstream location of this subset inside W3C public CVS.

**Dependencies**
- Meaningful only to CVS tooling and humans auditing source origin.

**Integration role**
- Provenance pointer linking vendored files back to upstream repository structure.

**Risks**
- Mostly inert today; risk is confusion during modern VCS migrations (Git users may assume it is still authoritative).

**Study notes**
- Useful when reconstructing exact upstream source lineage or comparing with historical CVS tags/branches.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/not-wf/P02/CVS/Root`

**Purpose**
- Defines CVS server root used for checkout/update of this directory.

**Important symbols/configuration**
- `:pserver:anonymous@dev.w3.org:/sources/public`
- Indicates anonymous pserver access to W3C public CVS host.

**Dependencies**
- Historical CVS network endpoint; unrelated to Qt runtime/tests execution in current tree.

**Integration role**
- Completes provenance chain (`Root` + `Repository` + `Entries`) for this imported test suite slice.

**Risks**
- Endpoint/protocol is legacy and may be unavailable/insecure by current standards.
- Can mislead maintainers into attempting obsolete sync workflows.

**Study notes**
- Keep as historical artifact unless repository-cleanup policy removes VCS detritus; no functional impact on parser tests.

