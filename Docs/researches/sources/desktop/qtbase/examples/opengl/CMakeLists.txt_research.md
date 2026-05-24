# Research: sources/desktop/qtbase/examples/opengl/CMakeLists.txt

Source group: `group-013540-328f3ea2601b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/opengl/CMakeLists.txt`

**Purpose**
- Defines which OpenGL example subprojects are added to the Qt build when using CMake.

**Important symbols/configuration**
- `qt_internal_add_example(<name>)`: Qt internal macro to register/build an example target.
- Unconditional examples:
  - `openglwindow`
  - `hellogles3`
- Conditional block:
  - `if(TARGET Qt6::Widgets)` gates widget-based examples.
  - Adds `2dpainting`, `hellogl2`, `cube`, `textures`, `stereoqopenglwidget` only when `Qt6::Widgets` target exists.

**Dependencies**
- Core dependency on Qt’s internal CMake API (`qt_internal_add_example`).
- Optional dependency on Qt Widgets module (`Qt6::Widgets` target).

**Integration role**
- Acts as the CMake-side aggregator for the `examples/opengl` directory.
- Prevents build failures by excluding examples requiring Widgets when that module is unavailable.

**Risks**
- Uses internal Qt build macros; less portable outside Qt’s own superbuild context.
- If module/target naming changes, conditional logic could silently skip intended examples.

**Study notes**
- Compare with `opengl.pro` for parity between CMake and qmake example selection logic.
- The condition reflects a clean feature-gating pattern: target existence rather than platform checks.

---

## `sources/desktop/qtbase/examples/opengl/README`

**Purpose**
- High-level description of Qt OpenGL integration and what this example set demonstrates.

**Important symbols/configuration**
- No build symbols; documentation-only file.
- States examples show “basic techniques” for integrating hardware-accelerated 3D graphics with Qt UI.

**Dependencies**
- Conceptual dependency on Qt OpenGL support across platforms.
- Points users to main Qt documentation for detailed example docs.

**Integration role**
- Entry-point orientation for developers browsing the example folder.
- Connects local examples to canonical upstream documentation.

**Risks**
- Minimal technical detail; can become stale if example set changes but README text remains generic.
- No per-example mapping, so discovery depends on external docs.

**Study notes**
- Treat as context framing, not implementation reference.
- Use alongside build files (`CMakeLists.txt`, `opengl.pro`) to understand actual included examples.

---

## `sources/desktop/qtbase/examples/opengl/opengl.pro`

**Purpose**
- qmake subdirs project file that defines OpenGL example subprojects for legacy/parallel qmake builds.

**Important symbols/configuration**
- `TEMPLATE = subdirs`: container project that builds listed child projects.
- Base `SUBDIRS`:
  - `openglwindow`
  - `hellogles3`
- Conditional inclusion:
  - `qtHaveModule(widgets) { ... }`
  - Adds `2dpainting`, `hellogl2`, `cube`, `textures`, `stereoqopenglwidget` when Widgets module is present.

**Dependencies**
- qmake function `qtHaveModule(widgets)` for feature/module detection.
- Depends on each listed subdirectory containing valid qmake project files.

**Integration role**
- qmake counterpart to CMake example registration.
- Maintains feature-gated inclusion to keep builds valid across Qt configurations.

**Risks**
- Dual build-system maintenance risk: drift between `.pro` and `CMakeLists.txt`.
- Module detection behavior differs by build environment; misconfigured Qt can alter example set unexpectedly.

**Study notes**
- Useful for understanding Qt’s transition period supporting both CMake and qmake.
- Check one-to-one alignment with CMake file when auditing example coverage.

