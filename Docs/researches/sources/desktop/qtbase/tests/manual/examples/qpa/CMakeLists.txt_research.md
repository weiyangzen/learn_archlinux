# Research: sources/desktop/qtbase/tests/manual/examples/qpa/CMakeLists.txt

Source group: `group-017103-bc1f989a1009`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/examples/qpa/CMakeLists.txt`

**Purpose**
- Declares manual QPA example subprojects for CMake builds in Qt `qtbase` tests/manual tree.
- Guards inclusion so this directory is skipped when `Qt6::Gui` is unavailable.

**Important symbols/configuration**
- `if(NOT TARGET Qt6::Gui) return() endif()`: hard gate on GUI module presence.
- `qt_internal_add_example(windows)`
- `qt_internal_add_example(qrasterwindow)`

**Dependencies**
- Requires a configured Qt build where `Qt6::Gui` target exists.
- Uses Qt internal CMake API (`qt_internal_add_example`), so it depends on Qt’s internal build infrastructure, not just stock CMake.

**Integration role**
- Registers two manual example targets (`windows`, `qrasterwindow`) into the Qt example/test build graph.
- Acts as the CMake-side counterpart to the qmake subdirs file (`qpa.pro`).

**Risks / caveats**
- Silent skip behavior when `Qt6::Gui` is missing may hide expected examples from CI/local builds unless logs are checked.
- Reliance on internal macro may break if internal build APIs change across Qt revisions.

**Study notes**
- Verify where `qt_internal_add_example` resolves project metadata (install rules, labels, test grouping) to understand full build impact.
- Compare behavior with qmake flow to ensure parity during mixed/transition build systems.

---

## FILE: `sources/desktop/qtbase/tests/manual/examples/qpa/qpa.pro`

**Purpose**
- qmake subdirs project that groups manual QPA examples.
- Ensures examples are only considered when GUI module is available.

**Important symbols/configuration**
- `requires(qtHaveModule(gui))`: conditional inclusion gate for qmake.
- `TEMPLATE = subdirs`: container project, no direct binary.
- `SUBDIRS = windows qrasterwindow`: enumerates child example projects.

**Dependencies**
- qmake feature/function `qtHaveModule(gui)` and Qt GUI module availability.
- Child project directories: `windows`, `qrasterwindow`.

**Integration role**
- Legacy/parallel build-system entry point (qmake) matching the CMake file’s intent.
- Provides source-level organization for manual example builds in qmake-based workflows.

**Risks / caveats**
- Potential drift risk between qmake `SUBDIRS` and CMake example list if one is edited without the other.
- If GUI module detection differs between qmake and CMake environments, example visibility can become inconsistent.

**Study notes**
- Track whether both build definitions are still required in the target branch/toolchain policy.
- Periodically diff child list against CMake to catch divergence early.

