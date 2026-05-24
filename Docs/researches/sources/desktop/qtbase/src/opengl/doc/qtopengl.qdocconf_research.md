# Research: sources/desktop/qtbase/src/opengl/doc/qtopengl.qdocconf

Source group: `group-014494-13d45e954d08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/opengl/doc/QtOpenGLDoc`

### Purpose
Custom module header used by QDoc for the Qt OpenGL docs. It centralizes the public include surface that docs should treat as the module entry point.

### Important symbols / configuration
- `#include <QtOpenGL/QtOpenGL>`
- `#include <QtOpenGLWidgets/QtOpenGLWidgets>`

This is effectively a doc-facing umbrella header combining both legacy OpenGL module APIs and OpenGL widgets APIs.

### Dependencies
- Depends on availability of the `QtOpenGL` and `QtOpenGLWidgets` module headers at doc-build time.
- Tied to QDoc config via `moduleheader = QtOpenGLDoc` in the companion `qtopengl.qdocconf`.

### Integration role
- Lets the Qt OpenGL documentation present a unified module header, so class/header discovery and generated “module include” guidance can reference one entry point.
- Bridges docs across two source trees (`opengl` and `openglwidgets`).

### Risks
- If one included module is removed/renamed, doc generation can fail or present stale include guidance.
- Can hide module-boundary differences by implying a single include contract for APIs that may still have separate packaging/deprecation status.

### Study notes
- Verify how QDoc resolves `moduleheader` when this file has no declarations (include-only shim).
- Check whether generated docs still recommend this header in Qt versions where parts of `QtOpenGL` are legacy/deprecated.

---

## FILE: `sources/desktop/qtbase/src/opengl/doc/qtopengl.qdocconf`

### Purpose
QDoc project configuration for building the Qt OpenGL documentation set (HTML + QHP/QCH metadata), including classes and examples.

### Important symbols / configuration
- Base includes:
  - `qt-module-defaults.qdocconf`
  - `exampleurl-qtbase.qdocconf`
- Module identity:
  - `project = QtOpenGL`
  - `moduleheader = QtOpenGLDoc`
  - `tagfile = qtopengl.tags`
- Source scan roots:
  - `{sourcedirs,headerdirs} += .. ../../openglwidgets`
- Example/image roots:
  - `exampledirs += ../../../examples/opengl . snippets .. ../../gui/doc/snippets`
  - `imagedirs += images`
- Cross-module doc dependencies:
  - `depends += qtcore qtgui qtwidgets qtdoc qmake qtcmake qtquick`
- Source-linking:
  - `url.sources.rootdir = ../../..`
- Help packaging:
  - `qhp.projects = QtOpenGL`
  - `qhp.QtOpenGL.file = qtopengl.qhp`
  - `qhp.QtOpenGL.namespace = org.qt-project.qtopengl.$QT_VERSION_TAG`
  - Subprojects: `classes`, `examples` with selectors and sorting
- Navigation labels:
  - Landing/classes/examples page names set explicitly.
- Quality gate:
  - `warninglimit = 0` (fail on any doc warning).

### Dependencies
- Requires Qt’s global QDoc config files and full Qt doc toolchain (QDoc + qhelpgenerator workflow).
- Relies on relative directory layout across `opengl`, `openglwidgets`, `examples/opengl`, and `gui/doc/snippets`.
- Depends on tags/indices from other Qt modules listed in `depends`.

### Integration role
- Acts as the authoritative doc build manifest for the Qt OpenGL module docs within qtbase.
- Integrates API docs and examples into Qt Assistant/Qt Creator help ecosystems via QHP namespace/folder metadata.
- Enforces strict documentation hygiene through zero-warning policy.

### Risks
- Relative-path fragility: tree moves can silently break source/example discovery.
- `warninglimit = 0` can block CI/release doc builds for minor warning regressions.
- Namespace/version coupling (`$QT_VERSION_TAG`) requires consistent version-tag expansion across build environments.
- Mixed module surface (`opengl` + `openglwidgets`) can blur ownership if module boundaries change.

### Study notes
- Confirm how many warnings are currently emitted to assess practical impact of `warninglimit = 0`.
- Validate whether all listed `depends` are still necessary, especially `qtquick`, for reducing doc-build coupling.
- Trace generated `qtopengl.qhp` consumers (Assistant/Creator packaging) to understand downstream breakage impact.

