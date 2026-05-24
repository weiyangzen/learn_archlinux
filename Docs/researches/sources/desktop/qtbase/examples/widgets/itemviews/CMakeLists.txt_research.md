# Research: sources/desktop/qtbase/examples/widgets/itemviews/CMakeLists.txt

Source group: `group-013636-ed6d4b3a31fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/widgets/itemviews/CMakeLists.txt`

**Purpose**
- Registers Qt Widgets itemviews examples for CMake-based builds using Qt’s internal example macro.

**Important symbols / configuration**
- Repeated `qt_internal_add_example(<name>)` calls define included example subprojects:
  - `addressbook`, `basicsortfiltermodel`, `combowidgetmapper`, `customsortfiltermodel`, `editabletreemodel`, `fetchmore`, `frozencolumn`, `spreadsheet`, `stardelegate`.

**Dependencies**
- Depends on Qt’s build infrastructure providing `qt_internal_add_example` (internal Qt CMake API).
- Assumes matching subdirectories and example-level CMake files exist for each listed example.

**Integration role**
- Acts as the CMake entry-point list for the `itemviews` example set under `qtbase/examples/widgets`.
- Controls which examples appear in CMake-configured example builds.

**Risks / gaps**
- Potential drift with qmake config: `simpletreemodel` appears in `itemviews.pro` but not here.
- Using internal macro (`qt_internal_add_example`) implies coupling to Qt’s own superbuild conventions.

**Study notes**
- Compare with sibling example directories to confirm expected parity between qmake and CMake manifests.
- Verify whether `simpletreemodel` was intentionally excluded, migrated, or removed in CMake flow.

---

## `sources/desktop/qtbase/examples/widgets/itemviews/README`

**Purpose**
- High-level conceptual intro to item views and Qt model/view design.
- Directs readers to official Qt Examples documentation for full walkthroughs.

**Important symbols / configuration**
- No build symbols; descriptive text only.
- Key concept references: model/view separation, large dataset handling, delegates for custom rendering.

**Dependencies**
- Documentation dependency on main Qt docs site (“Examples” link).
- Historical framing references “Qt 4’s model/view framework” language.

**Integration role**
- Orientation file for developers entering this example folder.
- Bridges local source examples to canonical docs.

**Risks / gaps**
- Wording may be dated (“Qt 4”) relative to current Qt branches.
- Does not enumerate local example list; readers must inspect build manifests.

**Study notes**
- Treat as conceptual context, not authoritative build/source inventory.
- Cross-check concepts here against specific example implementations for modern API usage patterns.

---

## `sources/desktop/qtbase/examples/widgets/itemviews/itemviews.pro`

**Purpose**
- qmake subdirs project file defining which itemviews examples are included in qmake-based builds.

**Important symbols / configuration**
- `TEMPLATE = subdirs` sets project aggregation mode.
- `SUBDIRS = ...` lists example subprojects:
  - `addressbook`, `basicsortfiltermodel`, `combowidgetmapper`, `customsortfiltermodel`, `editabletreemodel`, `fetchmore`, `frozencolumn`, `simpletreemodel`, `spreadsheet`, `stardelegate`.

**Dependencies**
- Requires qmake toolchain and each listed subdirectory to be valid subprojects.
- Parallel maintenance burden with CMake-based manifest.

**Integration role**
- Legacy/alternate build-system entry-point for same example family.
- Determines qmake-visible example coverage.

**Risks / gaps**
- Manifest divergence with CMake file (`simpletreemodel` present here only).
- Dual build-system maintenance can cause inconsistent CI/build/test surface across generators.

**Study notes**
- When auditing example availability, always diff `.pro` vs `CMakeLists.txt`.
- If porting/cleanup is in scope, this file is a key source for identifying unported qmake examples.

