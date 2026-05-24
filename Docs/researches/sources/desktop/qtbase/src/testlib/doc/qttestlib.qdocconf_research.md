# Research: sources/desktop/qtbase/src/testlib/doc/qttestlib.qdocconf

Source group: `group-014706-09c5b61e2fd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/testlib/doc/qttestlib.qdocconf`

### Purpose
QDoc configuration for building **Qt Test module reference documentation** (`QtTestLib`). It defines project metadata, content inputs (headers/sources/examples), QHP help-package structure, navigation, and strict warning policy.

### Important Symbols / Configuration
- `include(...)`: pulls shared Qt doc defaults and qtbase example URL mapping.
- Project identity:
  - `project = QtTestLib`
  - `moduleheader = QtTest`
  - `description = Qt Test Reference Documentation`
  - `version = $QT_VERSION`
- Source-linking:
  - `url.sources.rootdir = ../../..` (maps docs back to qtbase source root).
- Qt Help packaging (`qhp.*`):
  - Output file: `qttestlib.qhp`
  - Namespace: `org.qt-project.qttest.$QT_VERSION_TAG`
  - Virtual folder: `qttest`
  - Subprojects:
    - `manual` (module topics)
    - `classes` (selector: `class fake:headerfile`, sorted pages)
- Tag output:
  - `tagfile = ../../../doc/qttestlib/qttestlib.tags`
- Documented API inputs:
  - Headers: `qtestsupport_core/gui/widgets.h`
  - Sources: `qtestsupport_core/gui/widgets.cpp`
- Example/doc content roots:
  - `exampledirs += ../../../examples/qtestlib .. . snippets includes`
  - `excludedirs += ../../../examples/widgets/doc`
- Feature gate:
  - `defines += QT_FEATURE_batch_test_support`
- Navigation setup:
  - Landing page/title wiring for module topics and C++ classes.
- Quality gate:
  - `warninglimit = 0` (fail on any doc warning).

### Dependencies
Declared doc/build dependencies:
- `qtcore`, `qtdoc`, `qtwidgets`, `qtgui`, `qmake`, `qtqmltest`, `qtcmake`.

These indicate this doc set depends on both core Qt doc tooling and related module metadata/features.

### Integration Role
Acts as the **module-level documentation manifest** for Qt Test inside qtbase:
- Connects raw code/docs/examples to generated module docs.
- Produces QHP artifacts for Qt Assistant/help integration.
- Emits tag file for cross-module symbol linking.
- Enforces documentation hygiene in CI via zero-warning policy.

### Risks
- `warninglimit = 0` can make builds brittle if upstream comments/examples drift.
- Relative paths (`../../..`, example/header/source dirs) are fragile to tree layout changes.
- `QT_FEATURE_batch_test_support` define may hide/show content depending on feature config, risking inconsistent doc output across builds.
- Dependency list includes tooling/modules; missing any in environment can break doc generation.

### Study Notes
- Compare this file with other qtbase module `.qdocconf` files to learn standard Qt doc conventions.
- Track how `qhp.*.subprojects.*` controls topic/class indexing and selector behavior.
- Verify how `qtestsupport_*` files are documented (public API vs support API exposure).
- For research continuity, inspect generated `qttestlib.qhp` and `qttestlib.tags` outputs to confirm symbol/link coverage.

