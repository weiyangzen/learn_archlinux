# Research: sources/desktop/qtbase/src/sql/doc/qtsql.qdocconf

Source group: `group-014687-4fafd772f279`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/sql/doc/qtsql.qdocconf`

### Purpose
QDoc configuration for building the **Qt SQL module documentation** (`QtSql`) and its Qt Help Package (`qtsql.qhp`). It defines metadata, source/example/image inputs, navigation, subproject structure, and strict doc-quality gates.

### Important Symbols / Configuration
- `include(...)`: pulls shared Qt doc defaults and example URL mapping from central docs config.
- `project`, `description`, `version`: identifies this doc set as Qt SQL tied to `$QT_VERSION`.
- `examplesinstallpath = sql`: example install grouping/category.
- `url.sources.rootdir = ../../..`: root path used for source-code linking in generated docs.
- QHP setup:
  - `qhp.projects = QtSql`
  - `qhp.QtSql.file = qtsql.qhp`
  - `qhp.QtSql.namespace = org.qt-project.qtsql.$QT_VERSION_TAG`
  - `qhp.QtSql.virtualFolder = qtsql`
- Subprojects:
  - `manual`: module topics pages.
  - `classes`: C++ API classes (`selectors = class fake:headerfile`, sorted pages).
- Inputs:
  - `headerdirs += ..`
  - `sourcedirs += ..` and SQL example docs source path.
  - `exampledirs += ../../../examples/sql`, module dirs, `snippets`.
  - `imagedirs += images` and example images.
- Navigation:
  - landing/classes pages explicitly named.
  - TOC auto-linking from `"Qt SQL module topics"` with non-inclusive behavior.
- Metadata:
  - highlighted examples: Master Detail, SQL Browser.
- Quality controls:
  - `warninglimit = 0` (fail on any warning).
  - `reportmissingalttextforimages = true`.

### Dependencies
Declared doc/build dependencies:
- `qtcore`, `qtwidgets`, `qtdoc`, `qmake`, `qtcmake`.
Also implicitly depends on included global qdocconf files and tag output path:
- `tagfile = ../../../doc/qtsql/qtsql.tags`.

### Integration Role
This file is the **module-level doc entrypoint** for Qt SQL in `qtbase`, wiring API/class docs + manual topics + examples into Qt’s unified documentation and help ecosystem (QHP/tags/navigation/highlight manifests).

### Risks / Fragility
- Very strict `warninglimit = 0` can break CI/doc builds on minor regressions.
- Multiple relative paths (`../../..`, example/image dirs) are brittle if directory layout changes.
- `qhp namespace` tied to version tag: mistakes can cause help-index/version collisions.
- `selectors = class fake:headerfile` may omit/misclassify pages if tagging conventions drift.
- Alt-text reporting increases accessibility quality but may introduce new failures in image-heavy updates.

### Study Notes
- Compare with other module `*.qdocconf` files to understand common Qt doc conventions vs module-specific overrides.
- Validate how `manual` vs `classes` subprojects map to generated TOC and Qt Assistant views.
- If editing paths, run doc generation early to catch relative-path and include breakage quickly.
- Track how highlighted examples propagate into higher-level “Data Processing & IO” docs.

