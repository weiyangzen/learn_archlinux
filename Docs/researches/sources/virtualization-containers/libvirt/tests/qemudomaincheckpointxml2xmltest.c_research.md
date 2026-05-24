# Research: sources/virtualization-containers/libvirt/tests/qemudomaincheckpointxml2xmltest.c

Source group: `group-029673-3d4cba84ab4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/qemucapsprobe.c`
- **Purpose:** Standalone helper to probe QEMU capabilities for a given binary and exercise libvirt’s internal caps discovery path.
- **Important symbols/config:** `eventLoop()`, `virQEMUCapsNewForBinaryInternal(...)`, `VIR_TEST_PRELOAD(mock)`, `virFileActivateDirOverrideForProg(argv[0])`.
- **Dependencies:** libvirt init/event/thread APIs, QEMU caps internals (`qemu_capspriv.h`), host/guest arch helpers.
- **Integration role:** Generates/validates capability data used by the test suite; warns when probing non-native host arch (can miss KVM-native features).
- **Risks:** Infinite event loop thread has no shutdown path; relies on preload mock binary existing/executable; direct use of internal API increases coupling to private interfaces.
- **Study notes:** Follow call chain from `virQEMUCapsNewForBinaryInternal` into monitor negotiation to understand what capability artifacts get produced.

## `sources/virtualization-containers/libvirt/tests/qemucapsprobemock.c`
- **Purpose:** `LD_PRELOAD` hook that intercepts monitor send/receive to print normalized QMP command/reply traffic.
- **Important symbols/config:** `REAL_SYM(...)` (`dlsym(RTLD_NEXT, __FUNCTION__)`), overrides `qemuMonitorSend` and `qemuMonitorJSONIOProcessLine`, `first` delimiter state.
- **Dependencies:** JSON formatting/parsing (`virJSONStringReformat`, `virJSONValue*`), monitor internals.
- **Integration role:** Produces deterministic transcript output for capability probing workflows and fixture generation.
- **Risks:** Hard-aborts on parse/reformat failures; global `first` is process-global and not thread-safe for concurrent monitor streams.
- **Study notes:** `printLineSkipEmpty()` intentionally strips YAJL empty-object/array blank-line artifacts to align with Python/json expectations.

## `sources/virtualization-containers/libvirt/tests/qemucommandutiltest.c`
- **Purpose:** Validates JSON-to-QEMU `key=value` command-line flattening, especially array handling for drive/server objects.
- **Important symbols/config:** `testQemuCommandBuildFromJSON`, `virQEMUBuildCommandLineJSON`, `virQEMUBuildCommandLineJSONArrayNumbered`.
- **Dependencies:** `virJSONValueFromString`, `virBuffer`, `virTestRun`.
- **Integration role:** Guards low-level command construction logic used when building QEMU CLI from structured domain/storage config.
- **Risks:** Very narrow coverage (single test case); regressions in other JSON patterns may pass unnoticed.
- **Study notes:** Good minimal reproduction for dotted-numbered array key serialization (`server.0.type`, etc.).

## `sources/virtualization-containers/libvirt/tests/qemucpumock.c`
- **Purpose:** Mock implementation of host CPU probing for deterministic tests.
- **Important symbols/config:** `virQEMUCapsProbeHostCPU(...)`, env var `VIR_TEST_MOCK_FAKE_HOST_CPU`.
- **Dependencies:** `testUtilsHostCpusGetDefForModel`, CPU/caps headers.
- **Integration role:** Decouples tests from real host CPU state by forcing model-based synthetic CPU defs.
- **Risks:** Behavior depends entirely on env var correctness; unknown model strings may produce null/invalid expectations.
- **Study notes:** Used where real host probing would make results non-reproducible.

## `sources/virtualization-containers/libvirt/tests/qemudomaincheckpointxml2xmltest.c`
- **Purpose:** Round-trip/validation tests for QEMU checkpoint XML parse+format behavior, including redefine and invalid inputs.
- **Important symbols/config:** test flags `TEST_REDEFINE|TEST_PARENT|TEST_VDA_BITMAP|TEST_SIZE|TEST_INVALID`, `testCheckpointPostParse`.
- **Dependencies:** checkpoint parser/formatter, QEMU driver test init/caps insertion, XML option post-parse hooks.
- **Integration role:** Ensures checkpoint XML semantics stay stable across parser/formatter changes and default-filling logic.
- **Risks:** Mutates parsed structs in tests (manual parent/disk insertion), which can hide parser gaps; assumes disk index 0 in size test.
- **Study notes:** Compare `in` vs `out` fixture directories to see exactly what normalization/parsing side effects are expected.

## `sources/virtualization-containers/libvirt/tests/qemudomainsnapshotxml2xmltest.c`
- **Purpose:** Snapshot XML round-trip tests across internal/redefine/current/running-state scenarios.
- **Important symbols/config:** flags `TEST_INTERNAL|TEST_REDEFINE|TEST_RUNNING`, `testSnapshotPostParse`.
- **Dependencies:** snapshot parser/formatter, QEMU test driver/caps, moment post-parse hook.
- **Integration role:** Verifies stable snapshot XML contract and automatic moment fields (creation time/name) insertion.
- **Risks:** Coverage is fixture-driven; subtle schema evolution may require many fixture updates; relies on explicit parse flags matching scenario intent.
- **Study notes:** Internal snapshot mode toggles both parse and format flags, which is key to understanding “cur/current” behavior.

## `sources/virtualization-containers/libvirt/tests/qemufakedrivers.c`
- **Purpose:** Provides fake secret/storage/nwfilter/network drivers for qemu tests without real host services.
- **Important symbols/config:** `testQemuGetFake*Driver()` exports; magic names (`inactive`, `nonexistent`, `vhost-user0`, `NETWORK;PORT` composite).
- **Dependencies:** libvirt object constructors (`virGetSecret`, `virGetStorageVol`, `virGetNetworkPort`, etc.), fixture XML files under `abs_srcdir`.
- **Integration role:** Injected into fake `virConnect` to satisfy code paths that expect driver callbacks during command generation/hotplug/migration tests.
- **Risks:** Heavy reliance on naming conventions and file presence; mock logic can diverge from real driver semantics over time.
- **Study notes:** Read this first when a test failure looks like “real host dependency leaked into unit test”.

## `sources/virtualization-containers/libvirt/tests/qemufakedrivers.h`
- **Purpose:** Public test header exposing fake driver getter functions.
- **Important symbols/config:** declarations for secret/storage/nwfilter/network fake drivers.
- **Dependencies:** `driver.h` types.
- **Integration role:** Lets other tests wire fake drivers into `virConnect`.
- **Risks:** Minimal; ABI changes in driver structs require synchronized updates.
- **Study notes:** Small but central include for test environment composition.

## `sources/virtualization-containers/libvirt/tests/qemufirmwaretest.c`
- **Purpose:** Tests firmware JSON parse/format, config precedence ordering, and machine/arch-based supported firmware selection.
- **Important symbols/config:** `testParseFormatFW`, `testFWPrecedence`, `testSupportedFW`, `virFileWrapperAddPrefix(...)`.
- **Dependencies:** `qemuFirmware*` APIs, firmware list parsing, file wrappers, fixed test firmware trees.
- **Integration role:** Protects firmware auto-selection behavior and ordered config resolution (`/etc`, `/usr/share`, user config).
- **Risks:** Expected path order is strict and brittle to upstream packaging/layout changes; large table-driven expectations can be tedious to maintain.
- **Study notes:** `DO_SUPPORTED_TEST` fixture strings encode expected `${FW}:${NVRAM}` pairs; this is the authoritative behavior spec.

## `sources/virtualization-containers/libvirt/tests/qemuhotplugmock.c`
- **Purpose:** Mock overrides for hotplug-related runtime behavior (timeouts, devmapper targets, PR daemon, vDPA fd handling, monitor fd writes).
- **Important symbols/config:** overrides `qemuDomainGetUnplugTimeout`, `virDevMapperGetTargets`, `qemuVDPAConnect`, `qemuMonitorIOWriteWithFD`.
- **Dependencies:** hotplug/process/command helpers, `open("/dev/null")`, monitor internals.
- **Integration role:** Makes hotplug tests deterministic and avoids real FD passing/daemon operations.
- **Risks:** Test behavior intentionally diverges from production timing/path semantics; may miss race/timing issues present in real environments.
- **Study notes:** The shortened unplug timeout is central to fast negative/timeout-path testing.

## `sources/virtualization-containers/libvirt/tests/qemuhotplugtest.c`
- **Purpose:** Large integration-style test matrix for live attach/detach/update and CPU hotplug behavior against mocked QMP replies.
- **Important symbols/config:** `qemuHotplugCreateObjects`, `testQemuHotplug`, CPU helpers (`testQemuHotplugCpu*`), extensive `DO_TEST_*` macros.
- **Dependencies:** real caps/schema fixtures, monitor test harness, fake drivers, hostdev manager, lock manager plugin, multiple preload mocks.
- **Integration role:** Core regression net for QEMU hotplug flows, alias/address assignment, expected QMP command sequences, and resulting domain XML.
- **Risks:** Very broad fixture matrix can hide causality when failures occur; sequence-sensitive monitor expectations are fragile to harmless command reordering.
- **Study notes:** Debugging strategy: isolate one failing `DO_TEST_*`, inspect its domain/device/result XML and monitor transcript tuple list.

## `sources/virtualization-containers/libvirt/tests/qemumemlocktest.c`
- **Purpose:** Validates computed memlock limits for different domain configurations and host architectures.
- **Important symbols/config:** `testCompareMemLock`, `qemuDomainGetMemLockLimitBytes`, x86_64 vs ppc64 host arch switching.
- **Dependencies:** domain XML parser, qemu domain logic, caps insertion, preload mocks (`virpci`, `domaincaps`).
- **Integration role:** Guards resource-limit calculations affecting runtime launch/locking behavior.
- **Risks:** Numeric expectations are fixed constants; algorithmic or platform default changes require coordinated fixture/expectation updates.
- **Study notes:** Comments document precedence rules (`hard_limit` vs `locked` vs hostdev), useful as policy reference.

## `sources/virtualization-containers/libvirt/tests/qemumigparamstest.c`
- **Purpose:** Tests migration params conversion among QMP JSON, internal structs, and XML; includes schema validation of generated `migrate-set-parameters`.
- **Important symbols/config:** `qemuMigParamsTestXML/JSON/XML2XML`, `qemuMigrationParamsFromJSON/ToJSON`, `testQEMUSchemaValidateCommand`.
- **Dependencies:** monitor test harness with reply files, XML parser, QMP schema loader.
- **Integration role:** Ensures migration parameter handling remains round-trip safe and schema-compliant.
- **Risks:** Depends on “latest” schema fixtures; schema drift can break tests even if behavior remains backward-compatible.
- **Study notes:** Good entry point for understanding migration param serialization boundaries.

## `sources/virtualization-containers/libvirt/tests/qemumigrationcookiexmltest.c`
- **Purpose:** Tests migration cookie generation/parsing/roundtrip, including source vs destination population and block-dirty-bitmap to migration-params conversion.
- **Important symbols/config:** `qemuMigrationCookieFormat/Parse/XMLFormat`, default flag masks excluding unsupported test paths, helper `tn(...)` for dynamic test names.
- **Dependencies:** domain status XML parsing, migration cookie/params internals, QMP schema validation for generated migration params.
- **Integration role:** Verifies migration metadata compatibility and correctness for advanced features like NBD dirty bitmaps.
- **Risks:** Uses broad `~0` flags then masks some unsupported ones, which can be brittle if new flags are added; relies on doctored hostname/UUID for deterministic output.
- **Study notes:** The bitmap test path demonstrates end-to-end cookie -> internal -> QMP param mapping.

## `sources/virtualization-containers/libvirt/tests/qemumonitorjsontest.c`
- **Purpose:** Comprehensive unit/integration tests for QEMU JSON monitor command builders and reply parsers across many QMP operations.
- **Important symbols/config:** macro-generated tests (`GEN_TEST_FUNC`, `DO_TEST_*`), schema query/validation tests, CPU info/guest CPU extraction tests, transaction/export/blockdev cases.
- **Dependencies:** monitor test harness, QMP schema fixtures for `x86_64` and `s390x`, numerous qemu monitor/domain/block/migration APIs.
- **Integration role:** Primary safety net for monitor protocol compatibility, command argument correctness, reply interpretation, and schema-awareness.
- **Risks:** Very large and sequence-heavy; failures can be noisy and broad; exact command JSON expectations may require frequent updates as QMP evolves.
- **Study notes:** Start with targeted test families (`GetStatus`, `GetCPUInfo`, `QAPI validate/query`) before tackling macro-generated full matrix.

## `sources/virtualization-containers/libvirt/tests/qemumonitortestutils.c`
- **Purpose:** Implements reusable fake monitor/agent server, command queueing, response injection, file-driven scripts, and optional QAPI validation.
- **Important symbols/config:** `qemuMonitorTest` struct, I/O loop (`qemuMonitorTestIO`), command processors (`AddItem`, `AddItemVerbatim`), constructors (`New`, `NewFromFile`, `NewFromFileFull`, `NewAgent`).
- **Dependencies:** sockets/events/threads, monitor+agent open/close APIs, schema validator helpers, tempdir/socket lifecycle.
- **Integration role:** Foundational infrastructure used by most QEMU monitor tests in this directory.
- **Risks:** Concurrency/event-loop complexity (thread lifecycle, callbacks, shutdown hacks via timeout); unused-command policy can terminate tests hard.
- **Study notes:** Understand `qemuMonitorTestProcessFileEntries()` format (command/reply blocks separated by blank lines); it defines fixture file syntax.

## `sources/virtualization-containers/libvirt/tests/qemumonitortestutils.h`
- **Purpose:** Public API for the monitor test harness.
- **Important symbols/config:** `qemuMonitorTest` opaque type, add-handler/item APIs, constructors, schema/deprecation toggles, accessor helpers.
- **Dependencies:** QEMU monitor/agent and driver types.
- **Integration role:** Shared interface consumed by monitor/hotplug/migration tests to set up deterministic monitor interactions.
- **Risks:** Interface stability matters broadly; behavioral changes in defaults (e.g., unused command strictness) affect many tests.
- **Study notes:** `qemuMonitorTestNewSimple` and `qemuMonitorTestNewSchema` macros are the common entry points for most unit tests.

