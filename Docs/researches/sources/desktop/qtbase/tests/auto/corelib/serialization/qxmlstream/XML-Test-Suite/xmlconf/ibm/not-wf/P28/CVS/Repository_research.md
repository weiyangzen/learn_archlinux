# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P28/CVS/Repository

Source group: `group-015519-ad9d48f30a39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P28/CVS/Entries`

**Purpose**
- CVS directory manifest listing versioned files under IBM XML conformance negative tests (`not-wf/P28`), including one DTD and eight XML cases (`ibm28n01..08`).

**Important Symbols / Configuration**
- Entry format: `/name/revision/timestamp//`.
- Revisions are all `1.1.1.1` with identical import timestamp (`Wed Oct 17 09:52:57 2001`), indicating vendor-import style history.
- Trailing `D` marks directory metadata in CVS `Entries`.

**Dependencies**
- Depends on CVS working-copy conventions (`CVS/Entries` semantics).
- Logically tied to sibling test artifacts (`ibm28n01.dtd`, `ibm28n0*.xml`) in the same folder.

**Integration Role**
- Historical/source-control metadata for the embedded W3C XML Test Suite snapshot used by Qt’s `qxmlstream` tests.
- Not consumed by runtime parser logic; relevant to provenance/reproducibility of test corpus origin.

**Risks**
- Easy to misinterpret as active test config; it is not.
- Very old SCM metadata can be stale versus actual filesystem content if files were copied without CVS integrity.

**Study Notes**
- Treat as archival manifest only.
- If validating completeness of P28 tests, cross-check listed filenames against actual directory contents.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P28/CVS/Repository`

**Purpose**
- Records CVS repository path for this working directory: `2001/XML-Test-Suite/xmlconf/ibm/not-wf/P28`.

**Important Symbols / Configuration**
- Single-line path, relative to CVS root, locating the upstream module subtree.

**Dependencies**
- Interpreted only by CVS tools alongside `CVS/Root` and `CVS/Entries`.

**Integration Role**
- Provenance pointer linking local test snapshot location to upstream W3C CVS layout.

**Risks**
- Non-CVS consumers may ignore it; path can become misleading if directory is relocated or mirrored outside CVS context.

**Study Notes**
- Useful when tracing where this test subset came from in the original XML Test Suite structure.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P28/CVS/Root`

**Purpose**
- Defines CVS server root used by this checkout: `:pserver:anonymous@dev.w3.org:/sources/public`.

**Important Symbols / Configuration**
- CVSROOT syntax indicates anonymous `pserver` access to W3C public source repository.

**Dependencies**
- Works with CVS client behavior; complements `CVS/Repository` for full remote location resolution.

**Integration Role**
- Supplies origin metadata for imported conformance tests bundled into Qt source tree.

**Risks**
- Endpoint may be obsolete/unreachable today; not a reliable live fetch mechanism.
- Credentials/method (`pserver`) are legacy and potentially insecure by modern standards.

**Study Notes**
- Keep as historical attribution.
- Do not assume this root is operational for automation; use repository-maintained copies instead.

