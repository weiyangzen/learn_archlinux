# Research: sources/desktop/qtbase/examples/corelib/CMakeLists.txt

Source group: `group-013428-c6afbda7f491`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/corelib/CMakeLists.txt`

### Purpose
Top-level CMake entry for Qt `corelib` examples. It composes the example set by adding child directories and conditionally enabling feature-specific examples.

### Important symbols / configuration
- `add_subdirectory(...)`: includes example groups:
  - `ipc`, `mimetypes`, `serialization`, `tools`, `platform`, `time`
- `if(QT_FEATURE_thread) ... add_subdirectory(threads)`: gates thread examples on Qt thread feature availability.
- `if(QT_FEATURE_widgets) ... qt_internal_add_example(bindableproperties)`: adds a widgets-dependent example via Qt internal helper.

### Dependencies
- Depends on Qt feature variables exposed to CMake:
  - `QT_FEATURE_thread`
  - `QT_FEATURE_widgets`
- Uses Qt’s internal CMake function `qt_internal_add_example`, implying integration with Qt’s own build infrastructure rather than plain CMake-only conventions.

### Integration role
Acts as the CMake aggregation point for all `corelib` example modules and feature gating. This is the build-system entry path used in CMake-based Qt builds for this example tree.

### Risks / gotchas
- Feature-gated examples may silently disappear from build targets if features are off, which can be mistaken for missing files.
- `qt_internal_add_example` suggests internal API usage; behavior may differ from public example macros.
- Includes `bindableproperties` only under widgets feature, which may create parity differences vs other build systems.

### Study notes
- Cross-check child directories for their own feature gates and target naming.
- Verify whether `bindableproperties` is intentionally CMake-only in this level (compare with qmake file below).

---

## FILE: `sources/desktop/qtbase/examples/corelib/corelib.pro`

### Purpose
Top-level qmake project (`subdirs` template) for the same `corelib` example set, defining which subprojects are built under qmake.

### Important symbols / configuration
- `TEMPLATE = subdirs`: declares aggregator project.
- `CONFIG += no_docs_target`: disables doc target generation for this project.
- `SUBDIRS = ...`: static list:
  - `ipc`, `mimetypes`, `serialization`, `tools`, `platform`, `time`
- `qtConfig(thread): SUBDIRS += threads`: conditional add when thread support is enabled in Qt config.

### Dependencies
- Depends on qmake/Qt config test `qtConfig(thread)`.
- No explicit widgets-gated addition in this file.

### Integration role
qmake counterpart to the CMake aggregator; controls example inclusion in qmake-based builds.

### Risks / gotchas
- Potential build-system divergence: CMake includes widgets-gated `bindableproperties`, while this qmake file does not list it.
- Conditional `threads` inclusion can cause mismatch across environments depending on Qt configuration.

### Study notes
- Compare with sibling `.pro` files or higher-level example aggregators to confirm whether `bindableproperties` is intentionally omitted in qmake or handled elsewhere.
- When auditing example availability, always compare CMake and qmake manifests side-by-side for parity.

