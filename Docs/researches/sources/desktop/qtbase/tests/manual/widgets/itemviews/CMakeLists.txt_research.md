# Research: sources/desktop/qtbase/tests/manual/widgets/itemviews/CMakeLists.txt

Source group: `group-017369-2512866e79c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/widgets/itemviews/CMakeLists.txt`

### Purpose
Defines the CMake-level test aggregation for manual Qt Widgets itemview test apps in this directory.

### Important symbols / configuration
- `add_subdirectory(...)` entries:
  - `qheaderview`
  - `qtreeview`
  - `qtreewidget`
  - `tableview-span-navigation`
  - `qtablewidget-sort-indicator`
- Build metadata header:
  - Copyright + `SPDX-License-Identifier: BSD-3-Clause`

### Dependencies
- CMake project context (parent CMake setup in Qt test tree).
- Each listed subdirectory must contain its own valid CMake config and sources.

### Integration role
- Acts as the entry point for building/running this manual test suite when using the CMake build system.
- Pulls in multiple manual widget/itemview test targets under one directory.

### Risks / observations
- If any listed subdir is missing or broken, configure/generate can fail.
- Potential cross-build-system drift exists versus `itemviews.pro` (CMake includes `qtablewidget-sort-indicator`, qmake file does not).

### Study notes
- Compare each subdir’s local CMake targets to understand specific manual test behaviors.
- Verify whether `qtablewidget-sort-indicator` is intentionally CMake-only or a qmake omission.

---

## FILE: `sources/desktop/qtbase/tests/manual/widgets/itemviews/itemviews.pro`

### Purpose
Legacy qmake subdirs project file for the same manual itemviews test area.

### Important symbols / configuration
- `TEMPLATE = subdirs`
- `SUBDIRS = ...` includes:
  - `qheaderview`
  - `qtreeview`
  - `qtreewidget`
  - `tableview-span-navigation`
- Uses line continuation (`\`) formatting.

### Dependencies
- qmake-based Qt build flow.
- Each listed subdir must provide expected qmake project structure.

### Integration role
- qmake counterpart to the CMake aggregator for manual widget/itemview tests.
- Organizes which manual test subprojects are visible in qmake builds.

### Risks / observations
- Missing `qtablewidget-sort-indicator` compared with CMake list suggests maintenance divergence.
- Trailing continuation style in `SUBDIRS` block should be checked for parser tolerance and cleanliness, though this pattern is often accepted in qmake files.

### Study notes
- Audit historical commits to determine whether qmake support is intentionally partial/deprecated.
- If dual build-system parity is required, reconcile subdir lists between `.pro` and `CMakeLists.txt`.

