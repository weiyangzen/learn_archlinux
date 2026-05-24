# Research: sources/multimedia/libcamera/test/media_device/media_device_print_test.cpp

Source group: `group-025476-aac37973aa3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/test/media_device/media_device_acquire.cpp`
- **Purpose**: Validates `MediaDevice::acquire()` / `release()` ownership semantics on a test media device.
- **Important symbols/config**:
  - `class MediaDeviceAcquire : public MediaDeviceTest`
  - `run()` asserts:
    - first `acquire()` succeeds,
    - second `acquire()` fails while already held,
    - `release()` allows reacquire.
  - `TEST_REGISTER(MediaDeviceAcquire)` hooks it into the test framework.
- **Dependencies**: Inherits fixture state from `media_device_test.h` (`media_` set up against VIMC device).
- **Integration role**: Sanity guard for exclusive-access behavior expected by other tests and runtime code that requires serialized media graph operations.
- **Risks**:
  - Does not verify error codes/reasons, only boolean success/failure.
  - Assumes single-threaded test behavior; no concurrency contention coverage.
- **Study notes**: This is a minimal contract test for acquire idempotency and release recovery.

### `sources/multimedia/libcamera/test/media_device/media_device_link_test.cpp`
- **Purpose**: Exercises Media Controller graph link lookup and link state mutation APIs on a known VIMC topology.
- **Important symbols/config**:
  - `MediaDeviceLinkTest::init()` calls base init then `media_->acquire()`.
  - `run()` covers:
    - `media_->disableLinks()` baseline reset,
    - link lookup consistency across overloads:
      - by names (`link("Debayer A",1,"Scaler",0)`),
      - by entities,
      - by pads,
    - link enable/disable via `MediaLink::setEnabled(bool)` and `flags() & MEDIA_LNK_FL_ENABLED`,
    - immutable link enforcement (`MEDIA_LNK_FL_IMMUTABLE`),
    - non-existent link lookup returning `nullptr`,
    - global disable (`disableLinks()`) clears enabled state.
  - `cleanup()` releases device.
- **Dependencies**:
  - VIMC topology and specific entity names (`Sensor A`, `Debayer A/B`, `Scaler`, `Raw Capture 0`).
  - Kernel media flags (`MEDIA_LNK_FL_ENABLED`, `MEDIA_LNK_FL_IMMUTABLE`).
- **Integration role**: High-value behavioral regression test for media graph API correctness and consistency across query surfaces.
- **Risks**:
  - Hard-coded topology/entity names make it tightly coupled to VIMC graph details.
  - Failure messages are descriptive, but no granular errno/path diagnostics.
  - Returns `0` on success (works if framework maps 0 to pass, but other tests use `TestPass` explicitly).
- **Study notes**: Good reference for expected semantics of `disableLinks()`, immutable links, and link-lookup equivalence guarantees.

### `sources/multimedia/libcamera/test/media_device/media_device_print_test.cpp`
- **Purpose**: Enumerates `/dev/media*`, populates each graph, and prints entities/pads/links for structural verification.
- **Important symbols/config**:
  - `MAX_MEDIA_DEV 256` scan range.
  - `testMediaDevice()` constructs `MediaDevice`, calls `populate()`, then dumps graph.
  - Graph formatting helpers:
    - `printNode(const MediaPad *)`
    - `printLinkFlags(const MediaLink *)` (`ENABLED`, `IMMUTABLE`)
    - `printMediaGraph(const MediaDevice &, ostream &)`.
  - Uses `77` as skip exit code when no accessible media nodes are found.
- **Dependencies**:
  - Internal libcamera media APIs (`libcamera/internal/media_device.h`).
  - Filesystem node probing via `stat()` on `/dev/mediaN`.
- **Integration role**: Diagnostic/integration smoke test across real system media devices, unlike VIMC-only fixture tests.
- **Risks**:
  - Output-based validation is manual/implicit; no strict assertions on topology.
  - Device-node scan cap (`256`) is fixed.
  - Uses internal headers, so API/internal refactors may break this quickly.
- **Study notes**: Useful for quickly understanding how libcamera models pads/links and for debugging unexpected kernel media topology.

### `sources/multimedia/libcamera/test/media_device/media_device_test.cpp`
- **Purpose**: Shared fixture initialization for media-device tests requiring a VIMC-backed `MediaDevice`.
- **Important symbols/config**:
  - `MediaDeviceTest::init()`:
    - creates `DeviceEnumerator`,
    - calls `enumerate()`,
    - searches with `DeviceMatch("vimc")`,
    - returns `TestSkip` if no VIMC device.
- **Dependencies**:
  - `DeviceEnumerator` and `DeviceMatch` from internal device enumeration layer.
  - Test result constants (`TestFail`, `TestSkip`, `TestPass`) from test framework.
- **Integration role**: Centralizes environment detection and skip behavior, keeping individual tests focused on behavior under test.
- **Risks**:
  - All derived tests depend on VIMC availability; missing module skips coverage.
  - Search criterion is driver-name based (`"vimc"`), so naming changes would affect detection.
- **Study notes**: Key file for understanding why link/acquire tests may skip on CI or host setups lacking virtual media controller support.

### `sources/multimedia/libcamera/test/media_device/media_device_test.h`
- **Purpose**: Declares common base test class used by VIMC-oriented media-device tests.
- **Important symbols/config**:
  - `class MediaDeviceTest : public Test`
  - Protected `media_` (`std::shared_ptr<libcamera::MediaDevice>`) for derived tests.
  - Private `enumerator_` (`std::unique_ptr<libcamera::DeviceEnumerator>`).
  - Inline constructor initializes both pointers to `nullptr`.
- **Dependencies**:
  - Internal headers for enumerator and media device.
  - Common test harness header `test.h`.
- **Integration role**: Defines lifecycle/state-sharing contract for test subclasses (`init()` populates `media_` once).
- **Risks**:
  - Exposes mutable shared device handle to subclasses; misuse (missing `release()`) can leak state across tests.
- **Study notes**: Small but important fixture abstraction that keeps setup duplication low in this test suite.

### `sources/multimedia/libcamera/test/media_device/meson.build`
- **Purpose**: Build and register media-device test executables in Meson.
- **Important symbols/config**:
  - Shared fixture lib: `lib_mdev_test` from `media_device_test.cpp`.
  - Test list:
    - `media_device_acquire`
    - `media_device_print_test`
    - `media_device_link_test`
  - Each executable links `test_libraries` + `lib_mdev_test`, depends on `libcamera_private`.
  - `test(..., suite : 'media_device', is_parallel : false)`.
- **Dependencies**:
  - Meson targets: `libcamera_private`, `test_libraries`, `test_includes_internal`.
- **Integration role**: Encodes suite composition and enforces non-parallel execution (important for shared device state/hardware interaction).
- **Risks**:
  - `is_parallel : false` reduces scheduling parallelism in CI but avoids flakiness from device contention.
  - Reliance on private/internal libcamera targets may require synchronized build-system changes during refactors.
- **Study notes**: This file is the source of truth for which media-device tests are built/run and how fixture code is shared.

