# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P76/CVS/Repository

Source group: `group-015599-bb25ba317de8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P76/CVS/Entries`

- **Purpose**: CVS administrative index listing tracked files under `P76` (IBM “not-well-formed” XML test cases).
- **Important symbols/configuration**:
  - Entries like `/ibm76n01.xml/1.1.1.1/Wed Oct 17 09:52:57 2001//` encode filename, CVS revision, checkout/update timestamp, and empty option/tag fields.
  - Final `D` line is CVS control-format content (non-test payload), indicating metadata structure rather than test semantics.
- **Dependencies**: Depends on CVS metadata conventions (`CVS/Entries` format), not on Qt runtime code.
- **Integration role**: Documents provenance/versioning for the sibling XML files (`ibm76n01.xml` … `ibm76n07.xml`) in the XML conformance corpus used by `qxmlstream` tests.
- **Risks**:
  - Historical/stale metadata may be mistaken for active test config.
  - Tooling that recursively parses text files could accidentally treat this as test data.
- **Study notes**: For parser behavior analysis, prioritize the actual `ibm76n*.xml` files; use this file only to confirm historical source control lineage.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P76/CVS/Repository`

- **Purpose**: Records the original CVS repository path for this directory.
- **Important symbols/configuration**:
  - `2001/XML-Test-Suite/xmlconf/ibm/not-wf/P76` identifies module/subtree location in upstream CVS.
- **Dependencies**: CVS workspace layout; no direct execution dependency.
- **Integration role**: Provenance pointer tying local test assets to their upstream XML-Test-Suite location.
- **Risks**:
  - Path is historical and may not map to modern mirrors.
  - Can create false expectation that live sync is available.
- **Study notes**: Useful when auditing origin of failing conformance cases; not relevant to runtime parser logic.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P76/CVS/Root`

- **Purpose**: Stores the CVS server root used for original checkout.
- **Important symbols/configuration**:
  - `:pserver:anonymous@dev.w3.org:/sources/public` specifies anonymous CVS pserver endpoint and root path.
- **Dependencies**: CVS network protocol (`pserver`) and legacy W3C CVS hosting.
- **Integration role**: Completes provenance chain (`Root` + `Repository` + `Entries`) for the imported XML test suite subtree.
- **Risks**:
  - Endpoint is legacy; likely unavailable or changed.
  - Presence of credentials format (`anonymous@...`) may trigger security scanning noise despite being public/legacy.
- **Study notes**: Treat as archival metadata only; for current research, map these tests to in-repo XML files and Qt test harness usage.

