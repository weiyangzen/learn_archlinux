# Research: sources/desktop/qtbase/examples/widgets/draganddrop/draganddrop.pro

Source group: `group-013615-2e00bef80769`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/widgets/draganddrop/CMakeLists.txt`

- **Purpose**: Registers drag-and-drop widget examples in Qt’s CMake-based example build.
- **Important symbols/configuration**:
  - `qt_internal_add_example(draggableicons)`
  - `qt_internal_add_example(draggabletext)`
  - `qt_internal_add_example(dropsite)`
  - These indicate three child example targets/directories.
- **Dependencies**:
  - Relies on Qt’s internal CMake API (`qt_internal_add_example`), so it must run inside Qt’s own build infrastructure.
- **Integration role**:
  - Acts as the CMake entry point for this example family; ties named subexamples into the global examples build/install flow.
- **Risks**:
  - Uses internal Qt macro (not a generic public CMake pattern), so reuse outside Qt source tree is fragile.
  - If subdirectory names drift from actual folders/targets, configuration will fail.
- **Study notes**:
  - Map each listed example directory to its own `CMakeLists.txt` to trace target definitions and required Qt modules.
  - Compare with other `qtbase/examples/.../CMakeLists.txt` files for common registration patterns.

---

### `sources/desktop/qtbase/examples/widgets/draganddrop/README`

- **Purpose**: High-level conceptual description of what drag-and-drop support these examples demonstrate.
- **Important symbols/configuration**:
  - Emphasizes **native cross-platform drag and drop** and **MIME-based extensibility**.
  - Notes both inter-application and intra-application usage.
- **Dependencies**:
  - Points users to main Qt docs/examples index for detailed walkthroughs (no local procedural details here).
- **Integration role**:
  - Serves as orientation text for the folder; complements build files but does not affect build/runtime directly.
- **Risks**:
  - Minimal actionable detail locally; readers must consult external Qt documentation for implementation specifics.
- **Study notes**:
  - Use this as conceptual framing, then inspect each subexample source for concrete APIs (`QDrag`, `QMimeData`, drop events, etc.).

---

### `sources/desktop/qtbase/examples/widgets/draganddrop/draganddrop.pro`

- **Purpose**: qmake-era subdirs project file for the same example set.
- **Important symbols/configuration**:
  - `TEMPLATE = subdirs`
  - `SUBDIRS = draggableicons \ draggabletext \ dropsite`
- **Dependencies**:
  - Requires qmake tooling; references the same three child example directories as CMake.
- **Integration role**:
  - Legacy/parallel build-system entry point (qmake), likely maintained alongside CMake for compatibility in Qt sources.
- **Risks**:
  - Potential drift between qmake and CMake manifests if one list is updated without the other.
- **Study notes**:
  - Verify parity between `.pro` `SUBDIRS` and CMake registrations during audits; mismatches can hide broken or unbuilt examples in one toolchain.

