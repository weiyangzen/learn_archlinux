# Research: sources/desktop/qtbase/tests/auto/widgets/dialogs/CMakeLists.txt

Source group: `group-016698-c432edc217c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/dialogs/CMakeLists.txt`

**Purpose**
- Defines the test-suite composition for Qt Widgets dialog auto-tests under `qtbase/tests/auto/widgets/dialogs`.
- Uses CMake `add_subdirectory(...)` entries to include each dialog test target.

**Important symbols / configuration**
- `add_subdirectory(...)`: Pulls in per-component test directories (`qcolordialog`, `qdialog`, `qfiledialog`, etc.).
- `if(NOT ANDROID) ... add_subdirectory(qmessagebox)`: Platform gate disabling `qmessagebox` tests on Android due to `QTBUG-101217` hang.
- `if(QT_FEATURE_private_tests) ... add_subdirectory(qsidebar)`: Feature gate for private/internal tests only when enabled.

**Dependencies**
- CMake build system.
- Expects each listed subdirectory to contain its own `CMakeLists.txt` and test definitions.
- Depends on Qt feature configuration (`QT_FEATURE_private_tests`) and platform variable (`ANDROID`).

**Integration role**
- Acts as an aggregator/dispatcher for dialog-related widget tests.
- Enforces platform/feature-specific inclusion rules at the test collection boundary, before individual tests are configured.

**Risks**
- Missing or renamed subdirectories will break configure-time processing.
- Android exclusion may hide regressions in `qmessagebox` behavior on that platform until bug is resolved.
- Private-test gating can cause coverage differences between CI variants if `QT_FEATURE_private_tests` is inconsistent.

**Study notes**
- This file contains no test logic; behavior comes from child directories.
- Useful as a quick map of dialog test coverage and current known platform exceptions.
- `QTBUG-101217` comment is an important maintenance breadcrumb for future re-enablement of Android `qmessagebox` tests.

