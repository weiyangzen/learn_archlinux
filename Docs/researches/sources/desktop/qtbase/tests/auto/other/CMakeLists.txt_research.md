# Research: sources/desktop/qtbase/tests/auto/other/CMakeLists.txt

Source group: `group-016415-5849fcb8698a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/other/CMakeLists.txt`

### Purpose
Top-level CMake test aggregator for `qtbase/tests/auto/other`. It conditionally includes sub-test directories based on available Qt targets, platform, and feature flags, so only buildable/relevant tests are enabled in a given configuration.

### Important symbols / configuration gates
- Target checks:
  - `TARGET Qt::Widgets`, `TARGET Qt::Gui`, `TARGET Qt::Network`
- Feature checks:
  - `QT_FEATURE_accessibility`
  - `QT_FEATURE_process`
  - `QT_FEATURE_accessibility_atspi_bridge`
  - `QT_FEATURE_xkbcommon`
- Platform/build checks:
  - `MACOS`, `ANDROID`, `embedded`
  - `NOT ANDROID` (for `qprocess_and_guieventloop`)
- Explicitly disabled/TODO tests:
  - `windowsmobile` (missing)
  - `qaccessibilitylinux` (broken)
  - `macnativeevents` (disabled in qmake too)

### Dependencies
- CMake target graph depends on prior Qt package/target setup (`Qt::...` imported targets must already exist).
- Feature variables must be exported by Qt’s build configuration.
- Subdirectories each contain their own test definitions and additional dependencies.

### Integration role
- Acts as a selective dispatcher for this test suite segment.
- Encodes cross-platform policy and known exclusions, aligning test inclusion with runtime/backend capabilities.
- Helps keep CI/build matrix stable by avoiding unsupported tests on incompatible platforms/features.

### Risks / maintenance concerns
- Silent coverage gaps when features/targets are absent; test omission may be mistaken for pass.
- Drift risk between CMake and qmake-era disable decisions (comments indicate historical parity concerns).
- TODO-disabled tests can become permanent blind spots if not periodically revalidated.
- `embedded` variable semantics depend on external definition; unclear scope can cause inconsistent behavior.

### Study notes
- Map each `add_subdirectory(...)` to its owning module and required runtime backend to understand matrix coverage.
- Track TODO-disabled tests separately for periodic re-enable attempts.
- Verify where `embedded` and `QT_FEATURE_*` are defined in the parent Qt build to avoid misinterpreting gate behavior.

