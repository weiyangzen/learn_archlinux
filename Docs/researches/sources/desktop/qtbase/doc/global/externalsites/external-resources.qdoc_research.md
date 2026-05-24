# Research: sources/desktop/qtbase/doc/global/externalsites/external-resources.qdoc

Source group: `group-013397-3158c9a9e033`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/doc/global/externalsites/external-resources.qdoc`
- **Purpose:** Global catalog of third-party/reference URLs used by Qt docs (platform docs, standards, tools, libraries, security notes).
- **Important symbols/configuration:** Repeated QDoc blocks with `\externalpage` + `\title`; one explicit `\keyword CUPS` for lookup/indexing.
- **Dependencies:** QDoc external-page support, and long-term availability of many external domains (`developer.android.com`, `apple.com`, `w3.org`, `learn.microsoft.com`, etc.).
- **Integration role:** Acts as a centralized indirection table so documentation can reference stable named external targets instead of hardcoding links everywhere.
- **Risks:** Link rot/redirect churn, mixed legacy links (including archive/previous-version pages), inconsistent title style (`https://...` used as title in a few entries), and potential stale references.
- **Study notes:** Good candidate for periodic automated link validation and normalization pass (title consistency + dead-link detection).

### `sources/desktop/qtbase/doc/global/externalsites/qt-webpages.qdoc`
- **Purpose:** Small curated set of Qt ecosystem/corporate/project links (home, downloads, bug tracker, repos, manuals, marketplace).
- **Important symbols/configuration:** Same `\externalpage` + `\title` pattern; includes both “The Qt Company” and “The Qt Group” pointing to the same URL.
- **Dependencies:** Qt-owned web properties plus Atlassian Jira and wiki host.
- **Integration role:** Canonical external-link hub for Qt-branded pages reused across docs.
- **Risks:** Branding/URL changes, duplicate semantic entries, and one legacy `http` wiki URL.
- **Study notes:** Verify whether duplicate “about-us” aliases are intentional for backward doc compatibility.

### `sources/desktop/qtbase/doc/global/externalsites/qtcreator.qdoc`
- **Purpose:** Large external-link registry for Qt Creator documentation topics (IDE usage, kits, devices, VCS, debugging, analyzers, plugins, etc.).
- **Important symbols/configuration:** `\externalpage` + `\title`; heavy use of doc macros in titles (`\QC`, `\QD`, `\B2Q`, `\QMLLS`); header note says “Up-to-date with Qt Creator 16.0.0”.
- **Dependencies:** `doc.qt.io/qtcreator` URL layout and macro definitions from Qt’s doc system.
- **Integration role:** Centralized alias layer for cross-doc links into Qt Creator manuals, keeping naming/branding consistent.
- **Risks:** Very high maintenance surface; typo/broken-link risk in long lists; version drift between “up-to-date” comment and actual link set; anchor fragments may break.
- **Study notes:** Maintain by topic clusters and run link checks; pay attention to suspicious slugs/typos and legacy-tool pages that may be deprecated.

### `sources/desktop/qtbase/doc/global/externalsites/qtdesignstudio.qdoc`
- **Purpose:** Equivalent registry for Qt Design Studio manuals/tutorials/workflows (2D/3D design, flows, bridges, preview, coding, debug, packaging).
- **Important symbols/configuration:** Same QDoc pattern; header note “Up-to-date with QDS 2.2.1”.
- **Dependencies:** `doc.qt.io/qtdesignstudio` doc structure; some overlap with Creator-style page naming.
- **Integration role:** Shared link map enabling Qt docs to reference Design Studio content via stable titles.
- **Risks:** Version skew likely (2.2.1 is old relative to ongoing product evolution), many integration-tool pages prone to move/rename, and large inventory increases drift chance.
- **Study notes:** Separate maintenance by domain (getting started, UI authoring, 3D, bridge/export, runtime/debug) to simplify audits.

### `sources/desktop/qtbase/doc/global/externalsites/rfc.qdoc`
- **Purpose:** Central RFC citation list for protocol/format/security references.
- **Important symbols/configuration:** `\externalpage` entries to IETF Datatracker, including section-specific anchors (`#section-*`) where fine-grained references are needed.
- **Dependencies:** Datatracker stable URLs and RFC section anchors.
- **Integration role:** Provides consistent, reusable normative references across Qt documentation.
- **Risks:** Some RFCs are old/possibly obsoleted; using older RFCs may be intentional but should be explicit in consuming docs.
- **Study notes:** Map each RFC to consuming modules and mark whether reference is historical, normative-current, or superseded.

