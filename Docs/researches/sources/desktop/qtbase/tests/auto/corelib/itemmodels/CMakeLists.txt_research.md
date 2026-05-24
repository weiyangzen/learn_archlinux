# Research: sources/desktop/qtbase/tests/auto/corelib/itemmodels/CMakeLists.txt

Source group: `group-015252-a01fd504d8a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/itemmodels/CMakeLists.txt`

### Purpose
Defines which `corelib/itemmodels` auto-test subdirectories are added to the build, with module/feature gating so tests only build when relevant Qt components are available.

### Important symbols / configuration
- `add_subdirectory(...)`: registers each test target directory.
- `if(TARGET Qt::Gui)`: enables GUI-dependent model tests.
- `if(QT_FEATURE_proxymodel)`: further gates proxy-model-related tests.
- `if(TARGET Qt::Widgets AND QT_FEATURE_proxymodel)`: enables `qsortfilterproxymodel` (widgets + proxy support).
- `if(TARGET Qt::Sql AND TARGET Qt::Widgets)`: enables `qitemmodel` SQL/widgets-related test set.

### Dependency map (from conditions)
- Always added: `qstringlistmodel`.
- Requires `Qt::Gui`: `qrangemodel`, `qrangemodeladapter`, `qabstractitemmodel`, `qitemselectionmodel`.
- Requires `Qt::Gui` + `QT_FEATURE_proxymodel`: `qabstractproxymodel`, `qconcatenatetablesproxymodel`, `qidentityproxymodel`, `qsortfilterproxymodel_recursive`, `qsortfilterproxymodel_regularexpression`, `qtransposeproxymodel`.
- Requires `Qt::Widgets` + `QT_FEATURE_proxymodel`: `qsortfilterproxymodel`.
- Requires `Qt::Sql` + `Qt::Widgets`: `qitemmodel`.

### Integration role
Acts as the test-suite composition layer for item model tests in QtBase, routing build inclusion based on available Qt modules/features in the current build configuration.

### Risks / caveats
- Conditional inclusion can silently reduce test coverage when modules/features are absent.
- Coverage differs across CI/build variants; failures may be configuration-specific.
- Proxy-model behavior may be under-tested in minimal builds without `QT_FEATURE_proxymodel`.

### Study notes
- For debugging missing tests, first inspect whether `Qt::Gui`, `Qt::Widgets`, `Qt::Sql`, and `QT_FEATURE_proxymodel` are enabled in that build.
- This file is orchestration-only; test logic lives in the referenced subdirectories.

