# Research: sources/desktop/qtbase/src/widgets/doc/qtwidgets.qdocconf

Source group: `group-014757-acba06c7c586`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/doc/qtwidgets.qdocconf`

### Purpose
QDoc configuration for building **QtWidgets module reference docs** (API classes + manual/topic pages + examples), and packaging them into a Qt Help Project (`.qhp`) with module-specific navigation and metadata.

### Important symbols / configuration
- `include(...)`: pulls shared Qt doc defaults and qtbase example URL mapping.
- `project`, `description`, `version`: identifies this doc set as `QtWidgets` at `$QT_VERSION`.
- `includepaths += -I./macOS`: uses dummy macOS headers to allow doc generation on non-macOS hosts.
- `url.sources.rootdir = ../../..`: enables source-code link mapping from docs to qtbase tree.
- `qhp.*` block:
  - output file: `qtwidgets.qhp`
  - namespace: `org.qt-project.qtwidgets.$QT_VERSION_TAG`
  - virtual folder: `qtwidgets`
  - subprojects: `manual` and `classes` (with class selectors/sorting rules).
- `tagfile = ../../../doc/qtwidgets/qtwidgets.tags`: generated tag file for cross-doc linking.
- Content roots:
  - `headerdirs`, `sourcedirs`, `exampledirs`, `imagedirs`
- Exclusions:
  - `excludedirs += snippets`
  - specific `excludefiles` to avoid duplicate/forwarding-header nodes and skip a test support file handled elsewhere.
- Navigation and metadata:
  - landing/classes/topic TOC titles
  - highlighted example names for category surfacing.
- Quality gates:
  - `warninglimit = 0` (fail on any warning)
  - `reportmissingalttextforimages = true`.

### Dependencies
Declared doc dependencies:
`qtcore`, `qtgui`, `qtdoc`, `qtsql`, `qtdesigner`, `qtquick`, `qmake`, `qtnetwork`, `qtcmake`, `qtsvg`, `qtlinguist`, `qthelp`, `qtopengl`, `qtshadertools`, `qttestlib`.

Also depends on shared doc config files under `$QT_INSTALL_DOCS/...`.

### Integration role
Acts as the **module-level doc assembly point** for QtWidgets within qtbase:
- aggregates headers/sources/examples/images,
- defines how pages are partitioned in help output,
- enforces doc QA constraints,
- controls navigation and discoverability signals (highlighted examples),
- supports cross-module links via tag/dependency setup.

### Risks / maintenance concerns
- `warninglimit = 0` can make CI/doc builds brittle when upstream comments/images change.
- Hardcoded relative paths (`../../..`, example/doc dirs) are sensitive to tree layout changes.
- Explicit exclusion lists (forwarding headers) can drift if files move/rename, causing duplicate nodes or missing coverage.
- Highlighted example names are string-matched and may silently stale if titles change.

### Study notes
- Compare with other module `*.qdocconf` files to understand common vs module-specific knobs.
- Verify how `qhp.*.subprojects.*.selectors` maps to generated class pages in QDoc output.
- Track where `qt-module-defaults.qdocconf` defines inherited defaults (warning behavior, macros, output format).

