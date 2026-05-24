# Research: sources/desktop/plasma-workspace/runners/locations/autotests/locationsrunnertest.cpp

Source group: `group-013123-bdbe097739a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/runners/locations/autotests/CMakeLists.txt`

**Purpose**
- Defines and wires the `locationsrunnertest` autotest target for the Locations KRunner runner.

**Important symbols/configuration**
- `ecm_add_test(locationsrunnertest.cpp TEST_NAME locationsrunnertest ...)`
- `krunner_configure_test(locationsrunnertest locations)` links the test to runner plugin/test setup for `locations`.

**Dependencies**
- Qt: `Qt::Test`, `Qt::Gui`
- KDE Frameworks: `KF6::Runner`, `KF6::KIOCore`, `KF6::Service`

**Integration role**
- Build-system entry point that ensures this runner test is compiled, linked against runner/KIO/service APIs, and configured with KRunner test harness expectations.

**Risks**
- Test behavior depends on runtime availability/behavior of KF6 service and protocol infrastructure; build passes do not guarantee deterministic runtime assertions across environments.

**Study notes**
- `krunner_configure_test(...)` is key to understanding how runner plugin metadata/config is injected in tests; worth tracing its macro definition when studying broader runner test patterns.


## FILE: `sources/desktop/plasma-workspace/runners/locations/autotests/locationsrunnertest.cpp`

**Purpose**
- Validates query-to-match behavior of the Locations runner: what should/shouldn’t produce matches, URL normalization/expansion behavior, and MIME export for drag/clipboard flows.

**Important symbols/configuration**
- Test class: `LocationsRunnerTest : KRunner::AbstractRunnerTest`
- Lifecycle:
  - `initTestCase()` enables test mode paths, prepares `applications.menu`, creates one normal and one executable file in home.
  - `cleanupTestCase()` removes created files.
- Core assertions:
  - `shouldNotProduceResult[_data]()` negative matrix (executables, malformed/empty input, nonexistent files/protocols).
  - `shouldProduceResult[_data]()` positive matrix (home dir/file paths, tilde/$HOME expansion, file URLs, protocol URLs).
  - `testMimeData()` checks `manager->mimeDataForMatch(...)` returns expected URL list.
- Environment-conditional rows:
  - Protocol/service gated by `KProtocolInfo::isHelperProtocol`, `isKnownProtocol`, and `KApplicationTrader::preferredService(...)`.

**Dependencies**
- Runner test harness: `KRunner/AbstractRunnerTest` (`launchQuery`, `manager`, `initProperties`)
- KDE APIs: `KApplicationTrader`, `KProtocolInfo`, `KShell`
- Qt APIs: `QTest`, `QMimeData`, `QFile`, `QDir`, `QStandardPaths`, `QUrl`

**Integration role**
- Acts as behavioral contract for Locations runner parsing and match generation in realistic desktop-service/protocol conditions.
- Verifies interop path from query result to MIME payload used by downstream UI/actions.

**Risks**
- Environment sensitivity:
  - Relies on installed protocol handlers/services; some rows are conditional, so coverage differs by machine.
  - Uses real home-path expansion and filesystem writes in test mode; path assumptions may still vary.
- Potential typo/coverage smell: SMB block condition checks known protocol `"smb"` but includes `"ssh"`/`"help"` cases in same guard, which may hide failures if SMB is unavailable.
- Executable permission manipulation tests only owner execute bit; behavior could differ under unusual permission models.

**Study notes**
- Good reference for KDE runner tests that combine deterministic fixtures with dynamic protocol/service capability checks.
- `applications.menu` setup indicates KService availability is required for protocol handler resolution; this is a recurring pattern in integration-level KDE autotests.

