# Research: sources/desktop/qtbase/tests/auto/gui/text/CMakeLists.txt

Source group: `group-016269-4c2de9fde862`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/CMakeLists.txt`

### Purpose
Top-level CMake dispatcher for QtBase GUI text auto-tests. It assembles the text-related test suite by including per-component subdirectories and gating some tests behind feature/platform/target checks.

### Important Symbols / Configuration
- Unconditional test groups via `add_subdirectory(...)`: core text/font/layout areas (`qfont*`, `qtext*`, `qglyphrun`, `qinputcontrol`, etc.).
- Feature-gated groups:
  - `if(QT_FEATURE_texthtmlparser)` → `qtextdocumentfragment`
  - `if(QT_FEATURE_textmarkdownreader)` → `qtextmarkdownimporter`
  - `if(QT_FEATURE_private_tests AND QT_FEATURE_textmarkdownwriter)` → `qtextmarkdownwriter`
- Private-test gates:
  - `if(QT_FEATURE_private_tests AND TARGET Qt::Xml)` → `qcssparser`
  - `if(QT_FEATURE_private_tests)` → `qfontcache`, `qtextlayout`, `qtextodfwriter`
  - `if(QT_FEATURE_private_tests AND UNIX)` → `qtextpiecetable`
- Target-gated:
  - `if(TARGET Qt::Xml)` → `qtextdocument`
- Explicitly disabled:
  - `# add_subdirectory(qtextscriptengine)` with note: disabled until `system_harfbuzz` is available.

### Dependencies
- Qt feature flags: `QT_FEATURE_*` values must be set by the broader Qt build configuration.
- Optional module target dependency: `Qt::Xml`.
- Platform conditional: `UNIX`.
- Implicit dependency on each listed subdirectory containing valid CMake test definitions.

### Integration Role
Acts as the aggregation layer between Qt’s global test build and individual text test modules. It ensures only compatible tests are built for a given feature/module/platform matrix, reducing invalid test builds.

### Risks / Maintenance Concerns
- Feature-flag drift: renamed/removed `QT_FEATURE_*` flags can silently drop test coverage.
- Target-availability branching (`Qt::Xml`) may hide regressions in XML-dependent text paths when XML is absent.
- Disabled `qtextscriptengine` can become stale if not periodically revisited after HarfBuzz conditions change.
- Private tests split coverage; CI profiles without `QT_FEATURE_private_tests` may miss internals regressions.

### Study Notes
- Use this file as the entry map for text GUI auto-tests.
- To understand a specific test domain, inspect the corresponding subdirectory CMake/test sources.
- For coverage analysis, compare build configs with and without `QT_FEATURE_private_tests`, markdown/html parser flags, and `Qt::Xml`.

