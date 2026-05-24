# Research: sources/desktop/kwin/autotests/drm/mockDrmTest.cpp

Source group: `group-010886-ef915ee97e7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/drm/CMakeLists.txt`

- **Purpose**: Builds DRM autotest support library (`LibDrmTest`) plus test executable (`testMockDrm`) for KWin’s DRM backend logic.
- **Important symbols/config**:
  - `mockDRM_SRCS`: mixes test mock implementation (`mock_drm.cpp`) with many real DRM backend sources from `../../src/backends/drm/*`.
  - `DrmLeaseServerProtocol` object library generated from Wayland protocol XML (`drm-lease-v1.xml`) via `ecm_add_qtwayland_server_protocol_kde`.
  - `LibDrmTest` static lib includes generated protocol objects (`$<TARGET_OBJECTS:DrmLeaseServerProtocol>`).
  - Registers test with CTest as `kwin-testMockDrm`.
- **Dependencies**: Qt (`Core/Gui/Widgets/Test`), KF6 modules, `Libdrm`, `gbm`, `libxcvt`, Wayland server, and `kwin` target.
- **Integration role**: Provides a hybrid test harness where mock libdrm calls are exercised against actual KWin DRM backend classes.
- **Risks**:
  - Tight coupling to internal backend source list; backend file moves/renames can silently break test build.
  - Generated Wayland protocol path depends on `WaylandProtocols_DATADIR` availability.
- **Study notes**: This file explains test composition boundaries; use it first to understand why tests cover both mock and real backend code paths.

---

## `sources/desktop/kwin/autotests/drm/mockDrmTest.cpp`

- **Purpose**: End-to-end unit-style tests for KWin DRM behavior using `MockGpu` and mocked libdrm entry points.
- **Important symbols/config**:
  - `findPrimaryDevice(int crtcCount)`: acquires DRM fd, with CI-specific `/dev/dri/card1` workaround when `HAVE_LIBDRM_FAUX` is absent.
  - `DrmTest` test slots cover AMS detection, output hotplug/unplug, zero-mode handling, mode generation, connector lifetime, VRR capability changes, and DRM lease edge cases.
  - `verifyCleanup(MockGpu*)`: asserts no leaked DRM resource wrappers remain after each test scenario.
  - `QTEST_GUILESS_MAIN(DrmTest)`: headless Qt test entry.
- **Dependencies**: KWin core/DRM/Wayland classes (`DrmBackend`, `DrmGpu`, `DrmOutput`, `DrmLeaseManagerV1`, etc.), Qt Test (`QTest`, `QSignalSpy`), system sockets, libdrm headers.
- **Integration role**:
  - Validates backend behavior against mock kernel/DRM state transitions.
  - Lease tests specifically exercise interaction between DRM output availability and Wayland `drm-lease-v1` advertisement lifecycle.
- **Risks**:
  - Environment sensitivity (`/dev/dri/*`, CI assumptions, fd/device availability).
  - `testModeset()` is skipped, so modeset/presentation path regression coverage is intentionally incomplete.
  - Lease tests depend on event ordering (`processEvents`, `outputsQueried`, `activeChanged`) and can become flaky if signal timing changes.
- **Study notes**:
  - Read lease-focused tests (`testLease*`) as executable specs for connector withdraw/re-offer semantics.
  - `testModeGeneration_data()` documents expected synthesized mode sets for several native resolutions/refreshes.

---

## `sources/desktop/kwin/autotests/drm/mock_drm.cpp`

- **Purpose**: Provides mock implementations of libdrm/libdrm_mode APIs and internal mock DRM object model used by tests.
- **Important symbols/config**:
  - Global state: `s_gpus` (fd→`MockGpu*`) and `s_nextLeaseId`.
  - `GPU(fd, error)` macro: validates fd, retrieves `MockGpu`, applies mutex lock.
  - Core mock objects: `MockGpu`, `MockObject`, `MockConnector`, `MockCrtc`, `MockPlane`, `MockFb`, `MockPropertyBlob`.
  - Atomic path: `drmModeAtomicAlloc/AddProperty/Commit` with validation for flags, object/property existence, modeset constraints, blob validity, pipeline consistency.
  - Lease path: `drmModeCreateLease`, `drmModeListLessees`, `drmModeRevokeLease` with connector-connected filtering.
- **Dependencies**: libdrm API surface (`xf86drm*`/`xf86drmMode*` contracts), Qt containers/logging/synchronization, `libxcvt` for synthetic mode generation.
- **Integration role**:
  - Replaces kernel/libdrm behavior sufficiently for KWin backend logic tests.
  - Supports both legacy-emulation operations (`drmModeSetCrtc`, `drmModePageFlip`) and atomic checks used by modern DRM pipelines.
- **Risks**:
  - Intentional incompleteness (`drmHandleEvent`, async/page-flip event paths mostly unsupported) can hide bugs in real-event-driven behavior.
  - Global mutable state can couple tests if cleanup is imperfect.
  - Some behaviors are simplified vs real kernel DRM, so strict fidelity is not guaranteed.
- **Study notes**:
  - `drmModeAtomicCommit()` is the key correctness gate; most backend behavior assertions funnel through its validation rules.
  - Review free functions (`drmModeFree*`) with `verifyCleanup()` in tests to understand leak/lifetime expectations.

---

## `sources/desktop/kwin/autotests/drm/mock_drm.h`

- **Purpose**: Declares the mock DRM object model and the minimal data structures needed by `mock_drm.cpp` to emulate libdrm interactions.
- **Important symbols/config**:
  - Object hierarchy: `MockObject` base with property helpers (`getProp`, `setProp`, `getPropId`); derived connector/encoder/crtc/plane.
  - `MockGpu`: central state container for capabilities, object registries, created libdrm wrapper pointers, framebuffers, leases, and mutex.
  - Atomic request struct `_drmModeAtomicReq` stores `legacyEmulation` plus `QList<Prop>`.
  - `MOCKDRM_DEVICE_CAP_ATOMIC` custom capability key used by tests to toggle atomic support.
- **Dependencies**: libdrm type definitions (`xf86drm.h`, `xf86drmMode.h`), Qt containers/geometry, STL smart pointers/mutex/vector.
- **Integration role**: Defines the in-memory schema that test code mutates (e.g., adding connectors/planes, changing properties) before calling real KWin backend code.
- **Risks**:
  - Public mutable fields make tests powerful but also easy to misuse (invariants can be broken directly).
  - Copyable mock objects (`= default` copy ctors) require care since pointer members/reference semantics can diverge from real DRM object identity.
- **Study notes**:
  - Start with `MockGpu` members to map what resources must be empty for cleanup assertions.
  - Track how property flags/enums on `MockProperty` drive filtering/validation in `drmModeObjectGetProperties` and atomic commit logic.

