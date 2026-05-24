# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/sun/not-wf/CVS/Repository

Source group: `group-015955-f8363558e562`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/sun/not-wf/CVS/Entries`

- **Purpose**: CVS manifest for the `sun/not-wf` XML conformance directory; enumerates tracked test artifacts and their CVS revision/timestamp metadata.
- **Important symbols/configuration**:
  - Entry format like `/name/revision/date//` (e.g., many `*.xml`, a few `*.dtd`, `*.ent`).
  - Category-like filename groups (`attlist*`, `content*`, `dtd*`, `encoding*`, `pubid*`, `sgml*`, `uri*`) indicate test-case families.
  - One standalone `D` line is CVS metadata (directory-state marker in Entries format).
- **Dependencies**: Legacy CVS metadata conventions; implicitly tied to the neighboring test files listed here.
- **Integration role**: Provenance/index layer for imported W3C XML Test Suite content used by Qt’s `qxmlstream` tests (especially negative “not-wf” parsing cases).
- **Risks**:
  - Metadata is historical/stale (2002–2003), not authoritative for current Git history.
  - Tooling may misinterpret CVS remnants or assume active CVS workflows.
  - If files are added/removed in Git without metadata cleanup, Entries becomes misleading.
- **Study notes**:
  - `decl01.ent` has revision `1.3` (newer than most `1.2` entries), and `not-sa03.xml` is `1.1`; these outliers can hint at later upstream fixes.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/sun/not-wf/CVS/Repository`

- **Purpose**: Records CVS repository module path for this checked-out directory.
- **Important symbols/configuration**: `2001/XML-Test-Suite/xmlconf/sun/not-wf`.
- **Dependencies**: CVS client/path resolution semantics.
- **Integration role**: Connects local snapshot location to upstream repository layout, useful for traceability of imported test data.
- **Risks**:
  - Path-only provenance; no commit hash/signature integrity.
  - Historical path may no longer exist or match modern hosting.
- **Study notes**: Confirms this subtree originated from a dated XML Test Suite hierarchy (`2001/...`).

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/sun/not-wf/CVS/Root`

- **Purpose**: Stores CVSROOT string used for checkout/update.
- **Important symbols/configuration**: `:pserver:anonymous@dev.w3.org:/sources/public`.
- **Dependencies**: CVS `pserver` protocol and anonymous access model.
- **Integration role**: Final provenance pointer (server + root) complementing `Repository` path and `Entries` manifest.
- **Risks**:
  - `pserver` is legacy/insecure by modern standards.
  - Endpoint availability may be gone; metadata may be archival only.
- **Study notes**: Strong indicator this test corpus was vendored from W3C public CVS rather than authored in Qt directly.

