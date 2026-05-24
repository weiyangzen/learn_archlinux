# Research: sources/desktop/qtbase/src/gui/doc/qtgui.qdocconf

Source group: `group-014287-e4926de81ba4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/doc/qtgui.qdocconf`

### Purpose
Configuration for generating **QtGui module documentation** with QDoc/QHelp. It defines project metadata, source/example/image inputs, help-project output (`qtgui.qhp`), navigation structure, and strict warning policy.

### Important symbols / configuration
- `include(...)`: pulls shared defaults and example URL rules from global Qt docs config.
- Project identity:
  - `project = QtGui`
  - `description = Qt GUI Reference Documentation`
  - `version = $QT_VERSION`
- QHelp output:
  - `qhp.projects = QtGui`
  - `qhp.QtGui.file = qtgui.qhp`
  - `qhp.QtGui.namespace = org.qt-project.qtgui.$QT_VERSION_TAG`
  - virtual folder/index titles and subprojects (`manual`, `classes`).
- Content selection/layout:
  - `sourcedirs`, `headerdirs`, `exampledirs`, `imagedirs`
  - class selector: `class fake:headerfile`
  - `sortPages = true`
- Source-linking:
  - `url.sources.rootdir = ../../..` for auto links to qtbase sources.
- Output metadata/navigation:
  - `tagfile = ../../../doc/qtgui/qtgui.tags`
  - landing/classes page titles and TOC-based nav generation.
- Quality gates:
  - `reportmissingalttextforimages = true`
  - `warninglimit = 0` (fail on any warning)
  - `spurious += ...QGradient::Preset` to suppress known noisy warning.
- Custom macros:
  - `macro.svgcolor.HTML` / `DocBook` for color swatch rendering.
- Exclusions:
  - `excludefiles` for specific implementation files not meant for this doc set.

### Dependencies
Declared `depends +=` spans many Qt modules/tools required for cross-module linking and complete docs:
`qtcore`, `qtimageformats`, `qtnetwork`, `qtopengl`, `qtprintsupport`, `qtsvg`, `qtqml`, `qtquick`, `qtwidgets`, `qtdoc`, `qmake`, `qtcmake`, `qtshadertools`, `qttestlib`, `qtplatformintegration`, `qthelp`, `qtquickcontrols`.

### Integration role
Acts as the **module-level doc build contract** for QtGui within qtbase:
- consumes common Qt doc defaults,
- aggregates local and example/snippet sources,
- emits Qt Help artifacts and tag files,
- enforces doc quality standards for CI/release doc generation.

### Risks
- `warninglimit = 0` can make builds brittle from minor upstream doc regressions.
- Relative paths (`../../..`, `../../../examples/...`) are sensitive to repo layout changes.
- `spurious` suppression regex may hide real enum-doc issues if warning patterns broaden.
- Large `depends` surface increases coupling to availability/state of other module docs.

### Study notes
- Compare with other module `.qdocconf` files to identify shared vs module-specific policy.
- Trace where `qt-module-defaults.qdocconf` defines inherited behavior (output formats, global warnings, link rules).
- Verify how `manifestmeta.highlighted.names` is consumed in generated landing pages.

