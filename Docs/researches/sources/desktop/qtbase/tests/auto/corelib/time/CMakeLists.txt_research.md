# Research: sources/desktop/qtbase/tests/auto/corelib/time/CMakeLists.txt

Source group: `group-016027-e7a3dd3890c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/time/CMakeLists.txt`

### Purpose
Top-level CMake driver for Qt CoreLib time-related auto-tests. It assembles which test subdirectories are included in this test suite.

### Important symbols / configuration
- `add_subdirectory(qcalendar)`
- `add_subdirectory(qdate)`
- `add_subdirectory(qdatetime)`
- `if(QT_FEATURE_datetimeparser) ... add_subdirectory(qdatetimeparser) ... endif()`
- `add_subdirectory(qtime)`
- `add_subdirectory(qtimezone)`
- `if(QT_FEATURE_timezone AND QT_FEATURE_developer_build) ... add_subdirectory(qtimezonebackend) ... endif()`

Feature gates:
- `QT_FEATURE_datetimeparser` controls parser test coverage.
- `QT_FEATURE_timezone` and `QT_FEATURE_developer_build` jointly control backend-specific timezone tests.

### Dependencies
- Depends on CMake and Qt’s feature-flag variables being defined in the parent build configuration.
- Depends on presence of listed test subdirectories with valid `CMakeLists.txt` files.

### Integration role
- Acts as a composition point under `tests/auto/corelib/time`.
- Ensures baseline time tests always build (`qcalendar`, `qdate`, `qdatetime`, `qtime`, `qtimezone`) while conditionally including feature-specific/internal tests.
- Helps align test matrix with enabled Qt features and build mode.

### Risks
- Feature flags can silently exclude tests, reducing coverage in some build variants.
- `qtimezonebackend` only in developer builds may hide backend regressions from non-developer CI pipelines.
- Missing/misnamed subdirectories will fail configure phase quickly.

### Study notes
- To understand effective coverage, inspect resolved values of `QT_FEATURE_datetimeparser`, `QT_FEATURE_timezone`, and `QT_FEATURE_developer_build` in the target build.
- Follow-up files: each subdirectory’s own `CMakeLists.txt` to see specific test targets and sources.

