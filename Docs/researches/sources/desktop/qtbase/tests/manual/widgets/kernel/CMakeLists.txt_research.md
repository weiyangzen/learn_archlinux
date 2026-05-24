# Research: sources/desktop/qtbase/tests/manual/widgets/kernel/CMakeLists.txt

Source group: `group-017378-c3432f0a2447`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/widgets/kernel/CMakeLists.txt`

**Purpose**
- CMake entrypoint for manual widget/kernel test subprojects in this directory.
- Currently enables only `layoutreplace` in CMake-based builds.

**Important symbols / configuration**
- `add_subdirectory(layoutreplace)`: active manual test target.
- `# add_subdirectory(qtooltip) # TODO: broken in dev`: explicit temporary exclusion with rationale note.

**Dependencies**
- Relies on CMake subdirectory structure and each child’s own `CMakeLists.txt`.
- Implicitly tied to Qt’s test layout under `tests/manual/widgets/kernel`.

**Integration role**
- Governs which manual tests are actually built when using CMake.
- Acts as migration/control layer during transition or stabilization (one test intentionally disabled).

**Risks**
- Build-system drift vs qmake config: `qtooltip` is disabled here but may be enabled elsewhere.
- “TODO” comment can become stale; broken test may be forgotten without tracking issue linkage.

**Study notes**
- Compare with sibling qmake project file (`kernel.pro`) to detect test coverage mismatch.
- Check whether `qtooltip` has known failing state in CI/dev branch and whether disable is still needed.

---

## `sources/desktop/qtbase/tests/manual/widgets/kernel/kernel.pro`

**Purpose**
- qmake subdirs project file for manual widget/kernel tests.

**Important symbols / configuration**
- `TEMPLATE = subdirs`: declares container project.
- `SUBDIRS = qtooltip layoutreplace`: includes both manual test subprojects for qmake builds.

**Dependencies**
- Requires qmake and child `.pro` projects for `qtooltip` and `layoutreplace`.
- Depends on same folder topology as CMake variant.

**Integration role**
- Defines build inclusion set for legacy/alternative build flow (qmake).
- Serves as parallel build-system definition to CMake during coexistence period.

**Risks**
- Inconsistency with CMake file: `qtooltip` included here but commented out in CMake.
- Potential developer confusion when reproducing issues across build systems (one builds, one skips).

**Study notes**
- Treat this file as authoritative only for qmake path; do not assume parity with CMake.
- If research goal includes test availability matrix, record `qtooltip` as “build-system dependent availability.”

