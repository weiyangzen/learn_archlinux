# Research: sources/desktop/kwin/src/core/shmgraphicsbufferallocator.cpp

Source group: `group-011249-5628f3c2ffee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/core/session.h`
- Purpose: Defines KWin’s abstract compositor session interface (VT/device/suspend control) independent of backend (`Logind`, `ConsoleKit`, `Noop`).
- Important symbols/configuration: `Session::Type`, `Session::Capability` + `Q_DECLARE_FLAGS(Capabilities)`, factory methods `create()`, `create(Type)`, privileged I/O APIs `openRestricted()/closeRestricted()`, sleep delay API `delaySleep()`, and error enum `Error { EBusy, Other }`.
- Dependencies: Qt (`QObject`, signals), C++20 `std::expected`, POSIX `dev_t`, KWin `FileDescriptor`.
- Integration role: Core contract consumed by DRM/input backends and power/session lifecycle handling.
- Risks: Narrow error taxonomy (`EBusy` vs `Other`) can hide specific root causes; backend implementations must keep signal semantics consistent.
- Study notes: Track all concrete `Session` implementations and where `Session::create()` chooses backend.

## `sources/desktop/kwin/src/core/session_consolekit.cpp`
- Purpose: ConsoleKit-backed `Session` implementation over system D-Bus.
- Important symbols/configuration: D-Bus service/interface constants (`org.freedesktop.ConsoleKit`), `DBusConsoleKitSeat` marshalling, `findProcessSessionPath()` via `GetSessionByPID`, `TakeControl/ReleaseControl`, property names (`active`, `Seat`, `VTNr`), device methods (`TakeDevice`, `ReleaseDevice`, `PauseDeviceComplete`), sleep inhibit (`Inhibit`).
- Dependencies: Qt D-Bus APIs, POSIX `stat/fstat/fcntl/close`, `major()/minor()/makedev()`.
- Integration role: Provides real seat/VT activity and device pause/resume notifications; emits base `Session` signals for compositor/device backends.
- Risks: Startup blocks on `waitForFinished()` for three D-Bus calls; many async D-Bus calls have no completion/error handling; assumes ConsoleKit error name `"System.Error.EBUSY"` mapping.
- Study notes: Compare behavior parity with logind path; inspect callers handling `devicePaused/deviceResumed` timing and master loss.

## `sources/desktop/kwin/src/core/session_consolekit.h`
- Purpose: Declares `ConsoleKitSession` class and slot surface for D-Bus signal handling.
- Important symbols/configuration: Overrides all `Session` virtuals; private slots for pause/resume/properties/sleep events; state fields `m_sessionPath`, `m_seatId`, `m_seatPath`, `m_terminal`, `m_isActive`, `m_suspendLock`.
- Dependencies: `session.h`, `QDBusUnixFileDescriptor`.
- Integration role: Header contract used by `Session::create(Type)` or backend selection logic.
- Risks: Lifetime correctness depends on destructor always running to `ReleaseControl`.
- Study notes: Confirm ownership/lifetime where instances are stored and destroyed during compositor shutdown/restart.

## `sources/desktop/kwin/src/core/session_logind.cpp`
- Purpose: systemd-logind-backed `Session` implementation, structurally parallel to ConsoleKit.
- Important symbols/configuration: Service constants (`org.freedesktop.login1`), `findProcessSessionPath()` via `GetSession(XDG_SESSION_ID|auto)`, property names (`Active`, `Seat`, `VTNr`), same `TakeControl`, device take/release, sleep inhibit flow.
- Dependencies: Qt D-Bus APIs, POSIX FD/device helpers, libC env access (`qEnvironmentVariable`).
- Integration role: Primary Linux session backend for privileged device brokering and active-session transitions.
- Risks: Same blocking startup and fire-and-forget async calls; many `drm/input`-critical transitions depend on external D-Bus ordering; return values of control methods are only partially surfaced.
- Study notes: Verify backend selection precedence between logind and ConsoleKit, and fallback behavior when logind is present but partially functional.

## `sources/desktop/kwin/src/core/session_logind.h`
- Purpose: Declares `LogindSession` interface and state, mirroring ConsoleKit variant.
- Important symbols/configuration: Same override set and slot handlers; same internal state fields including weak suspend lock.
- Dependencies: `session.h`, `QDBusUnixFileDescriptor`.
- Integration role: Compile-time type for logind backend construction and session lifecycle wiring.
- Risks: Duplication with ConsoleKit header implies maintenance drift risk.
- Study notes: Good candidate for shared helper abstraction if behavior must evolve in lockstep.

## `sources/desktop/kwin/src/core/session_noop.cpp`
- Purpose: Minimal fallback `Session` with no external session manager.
- Important symbols/configuration: Always active (`isActive=true`), no capabilities, `seat="seat0"`, `terminal=0`, direct `open(..., O_RDWR|O_CLOEXEC)`, no-op `switchTo`, no sleep lock (`delaySleep=nullptr`).
- Dependencies: POSIX file APIs only.
- Integration role: Enables compositor operation in environments without logind/ConsoleKit.
- Risks: No pause/resume/device mediation; direct device open may fail under restricted permissions; reduced power-management correctness.
- Study notes: Identify where `NoopSession` is acceptable vs explicitly unsupported in production/session-managed setups.

## `sources/desktop/kwin/src/core/session_noop.h`
- Purpose: Declares fallback `NoopSession`.
- Important symbols/configuration: Static `create()`, full override set, private default ctor.
- Dependencies: `session.h`.
- Integration role: Backend endpoint for `Session::Type::Noop` or fallback factory path.
- Risks: None beyond behavioral limitations in `.cpp`.
- Study notes: Check tests that assert fallback behavior and capability-dependent call sites.

## `sources/desktop/kwin/src/core/shmgraphicsbufferallocator.cpp`
- Purpose: Implements software shared-memory graphics buffer allocation and mapping.
- Important symbols/configuration: Internal `ShmGraphicsBuffer` (`GraphicsBuffer` subclass), allocation constraints (`options.software`, linear modifiers only, formats `DRM_FORMAT_ARGB8888/XRGB8888`), memfd path (`HAVE_MEMFD`) with seals, fallback `mkstemp` path, `MemoryMap` with `MAP_SHARED`.
- Dependencies: KWin `GraphicsBuffer`, `GraphicsBufferOptions`, `ShmAttributes`, `MemoryMap`, POSIX memory/file APIs, `drm_fourcc.h`.
- Integration role: Provides CPU-renderable buffers for software rendering/compositing or paths requiring SHM buffers.
- Risks: `int` math for `stride`/`bufferSize` may overflow on extreme sizes; no explicit zero-initialization; limited format/modifier support.
- Study notes: Trace who owns/deletes returned raw pointer and whether allocator callers validate size bounds before allocation.

## `sources/desktop/kwin/src/core/shmgraphicsbufferallocator.h`
- Purpose: Declares `ShmGraphicsBufferAllocator`.
- Important symbols/configuration: Single override `allocate(const GraphicsBufferOptions&)`.
- Dependencies: `graphicsbufferallocator.h`.
- Integration role: Pluggable allocator class used by graphics buffer allocation framework.
- Risks: Interface uses raw pointer return; ownership discipline relies on surrounding framework.
- Study notes: Locate allocator registration/selection logic to see when SHM is preferred over GPU-backed allocators.

## `sources/desktop/kwin/src/core/syncobjtimeline.cpp`
- Purpose: Implements DRM syncobj timeline helpers and RAII release-point signaling.
- Important symbols/configuration: `SyncReleasePoint::mergeSyncFds()` via `SYNC_IOC_MERGE`; `SyncObjReleasePoint` destructor auto-signals timeline point or imports merged release fence; `SyncTimeline` wrappers for `drmSyncobj*` APIs (`Create`, `Destroy`, `Eventfd`, `TimelineSignal`, `Transfer`, `Import/ExportSyncFile`, `TimelineWait`).
- Dependencies: libdrm (`xf86drm.h`), Linux sync-file ioctl ABI (or fallback struct), `eventfd`, `ioctl`.
- Integration role: Bridges per-job release fences into compositor timeline synchronization and event notification.
- Risks: Several DRM calls ignore return codes (potential silent failure/leak/state desync); no explicit guard against invalid `m_handle` creation failures; correctness depends on destructor timing of release-point objects.
- Study notes: Audit call sites for `SyncObjReleasePoint` lifetime scopes; add error-path observability where fence/timeline ops can fail.

## `sources/desktop/kwin/src/core/syncobjtimeline.h`
- Purpose: Declares synchronization abstractions for timeline-based release signaling.
- Important symbols/configuration: Abstract `SyncReleasePoint`, concrete `SyncObjReleasePoint`, and `SyncTimeline` API (`eventFd`, `fileDescriptor`, `signal`, `moveInto`, `exportSyncFile`, `isMaterialized`).
- Dependencies: `kwin_export.h`, `FileDescriptor`, `<memory>`, fixed-width ints.
- Integration role: Public core API for rendering/scheduling components that need explicit fence/timeline coordination.
- Risks: API does not expose error status for most mutating operations, pushing failure handling into implicit behavior.
- Study notes: Map these APIs to render loop and explicit sync protocol code to understand end-to-end fence flow.

