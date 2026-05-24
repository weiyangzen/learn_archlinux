# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/doc/qtwaylandclient.qdocconf

Source group: `group-014605-4f0e9a8df29a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/doc/qtwaylandclient.qdocconf`

### Purpose
QDoc configuration for building the **Qt Wayland Client** reference docs and Qt Help Project (`.qhp`) metadata, including a CMake-command subproject entry for generated protocol client source docs.

### Important symbols / configuration
- `include($QT_INSTALL_DOCS/global/qt-module-defaults.qdocconf)`  
  Pulls standard module-wide QDoc defaults.
- `include($QT_INSTALL_DOCS/config/exampleurl-qtwayland.qdocconf)`  
  Adds QtWayland example URL mapping.
- Project identity:
  - `project = QtWaylandClient`
  - `description = Qt Wayland Client Reference Documentation`
  - `version = $QT_VERSION`
- Qt Help output:
  - `qhp.projects = QtWaylandClient`
  - `qhp.QtWaylandClient.file = qtwaylandclient.qhp`
  - `namespace = org.qt-project.QtWaylandClient.$QT_VERSION_TAG`
  - `virtualFolder = QtWaylandClient`
  - `indexTitle = Qt Wayland Client`
- Subproject index slice:
  - `qhp.QtWaylandClient.subprojects = cmakecommand`
  - Defines a section keyed by selector `group:cmakecommand` for
    `qt_generate_wayland_protocol_client_sources`.
- Source scan roots:
  - `headerdirs += ../`
  - `sourcedirs += ../`
- Navigation and quality gate:
  - `navigation.landingpage = "Qt Wayland Client"`
  - `warninglimit = 0` (fails on any doc warning)

### Dependencies
Declared QDoc dependencies:
- `qtcore`, `qtqml`, `qtquick`, `qtdoc`, `qtcmake`, `qtwaylandcompositor`.

These are required for symbol/link resolution and cross-module doc references during generation.

### Integration role
- Participates in Qt’s documentation build pipeline for the Wayland client plugin area.
- Produces help metadata (namespace/versioned) consumed by Qt Assistant/help systems.
- Exposes CMake API documentation grouping for Wayland protocol client codegen command.

### Risks
- `warninglimit = 0` can break CI/doc builds on minor warning regressions.
- Broad `../` source/header scope may unintentionally include extra items if tree layout changes.
- Namespace/version fields depend on correct `$QT_VERSION`/`$QT_VERSION_TAG` injection; mismatch can fragment help indexing across versions.
- Dependency drift (module rename/removal) may cause unresolved links.

### Study notes
- Track where `group:cmakecommand` tags are defined in comments/QDoc blocks to confirm this subproject actually populates.
- Verify included default configs for inherited behaviors (output paths, macros, warning policies) before changing local settings.
- If doc build instability appears, inspect warning sources first due to strict zero-warning enforcement.

