# Research: sources/desktop/kwin/src/utils/executable_path_sysctl.cpp

Source group: `group-011450-476e30d13d45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/utils/CMakeLists.txt`
- **Purpose:** Registers `utils` implementation units into `kwin` target.
- **Important symbols/config:** `KWIN_BUILD_X11` gates `xcbutils.cpp`; `CMAKE_SYSTEM_NAME` selects `executable_path_proc.cpp` (Linux) vs `executable_path_sysctl.cpp` (FreeBSD), else hard fail.
- **Dependencies:** CMake target graph, platform macros.
- **Integration role:** Build-time composition point for this utility layer.
- **Risks:** Unsupported OS causes `FATAL_ERROR`; wrong feature flags can omit required source files.
- **Study notes:** Map each listed `.cpp` to its owning subsystem to understand runtime footprint.

### `sources/desktop/kwin/src/utils/c_ptr.h`
- **Purpose:** RAII bridge for C-allocated pointers.
- **Important symbols/config:** `CDeleter` calls `free()`, alias `UniqueCPtr<T>`.
- **Dependencies:** `<memory>`, C APIs returning heap pointers compatible with `free`.
- **Integration role:** Used in XCB/libdisplay-info wrappers to avoid leaks.
- **Risks:** UB if pointer wasn’t allocated by `malloc`-family.
- **Study notes:** Audit all `UniqueCPtr` uses for allocator compatibility.

### `sources/desktop/kwin/src/utils/common.cpp`
- **Purpose:** Defines global logging categories, `StrutRect` methods, and X11 server grab helpers.
- **Important symbols/config:** `Q_LOGGING_CATEGORY(...)`; `grabXServer()/ungrabXServer()` under `KWIN_BUILD_X11`; static `server_grab_count`.
- **Dependencies:** `RectF`, Qt logging, XCB connection helpers.
- **Integration role:** Shared base utility glue used broadly across KWin.
- **Risks:** Grab count imbalance can deadlock X server interaction.
- **Study notes:** Track all grab/ungrab call pairs in X11 paths.

### `sources/desktop/kwin/src/utils/common.h`
- **Purpose:** Core shared utility declarations/constants for many modules.
- **Important symbols/config:** logging category declarations, `invalidPoint`, `StrutArea` flags, `StrutRect`.
- **Dependencies:** `config-kwin.h`, geometry types, effect globals, Qt containers/math.
- **Integration role:** Widely included foundational header.
- **Risks:** Global constant in header (`invalidPoint`) relies on modern linkage behavior; flag/operator misuse can propagate widely.
- **Study notes:** Identify where `StrutRects` affect placement/available-area calculations.

### `sources/desktop/kwin/src/utils/containerof.h`
- **Purpose:** `container_of`-style pointer arithmetic helper for standard-layout types.
- **Important symbols/config:** `offsetOf`, `containerOf`, `static_assert(std::is_standard_layout_v<T>)`.
- **Dependencies:** `<cstddef>`, `<cstdint>`, type traits.
- **Integration role:** Low-level intrusive-structure helper.
- **Risks:** Misuse with invalid member/pointer breaks strict aliasing/lifetime assumptions.
- **Study notes:** Find actual call sites to understand which intrusive patterns exist.

### `sources/desktop/kwin/src/utils/cursortheme.cpp`
- **Purpose:** Cursor theme discovery/loading (XCursor and scalable SVG cursor packages), including inheritance.
- **Important symbols/config:** `CursorSprite`, `CursorTheme`, `CursorThemePrivate::discover*`, `defaultSearchPaths()`, lazy `CursorThemeEntry::load`.
- **Dependencies:** `XCursorReader`, `SvgCursorReader`, `KConfig`, `KShell`, `QStandardPaths`.
- **Integration role:** Runtime cursor asset resolver for themed cursor rendering.
- **Risks:** Symlink alias handling assumes same-directory targets; incomplete themes/inheritance can yield missing shapes.
- **Study notes:** Trace how `shape(name)` misses are handled by higher layers.

### `sources/desktop/kwin/src/utils/cursortheme.h`
- **Purpose:** Public API for cursor sprites and cursor themes.
- **Important symbols/config:** `CursorSprite` (image/hotspot/delay), `CursorTheme` (name/size/dpr/isEmpty/shape).
- **Dependencies:** Qt image/shared-data primitives, chrono.
- **Integration role:** Consumer-facing utility API for cursor pipelines.
- **Risks:** `operator==` compares shared-data identity, not deep content.
- **Study notes:** Confirm expected equality semantics in callers/caches.

### `sources/desktop/kwin/src/utils/damagejournal.h`
- **Purpose:** Small ring-log-like tracker for recent damage regions.
- **Important symbols/config:** `setCapacity`, `add`, `accumulate(bufferAge,fallback)`, `lastDamage`.
- **Dependencies:** `Region`, `QList`.
- **Integration role:** Supports partial repaint logic with buffer-age workflows.
- **Risks:** `lastDamage()` calls `m_log.first()` without empty check.
- **Study notes:** Verify callers ensure non-empty log before reading last damage.

### `sources/desktop/kwin/src/utils/dbus.h`
- **Purpose:** Converts async DBus calls into `QFuture<std::expected<...>>`.
- **Important symbols/config:** `intoFuture<T>()` template + `void` specialization using `QDBusPendingCallWatcher`.
- **Dependencies:** Qt DBus + Qt Concurrent promise/future + C++ `std::expected`.
- **Integration role:** Shared async adaptation layer used by sensor utilities.
- **Risks:** Requires active event loop; watcher lifetime tied to callback execution.
- **Study notes:** Check error propagation consistency in all `then(...)` consumers.

### `sources/desktop/kwin/src/utils/edid.cpp`
- **Purpose:** Parses EDID blobs into monitor identity, physical data, colorimetry, HDR, VRR hints, and likely native resolution.
- **Important symbols/config:** `parsePnpId/parseEisaId/parseVendor`, `determineScreenPhysicalSizeMm`, env override `KWIN_FORCE_ASSUME_HDR_SUPPORT`, `Edid` constructors.
- **Dependencies:** `libdisplay-info`, Qt I/O/hash, localization, `Colorimetry`.
- **Integration role:** Critical display metadata source for output configuration and HDR decisions.
- **Risks:** Mixed heuristics (EDID vs DisplayID) can still misidentify native mode; manual `di_info_destroy` path may leak if future early-returns are added after parse.
- **Study notes:** Compare parsed fields with kernel DRM-reported preferred mode behavior.

### `sources/desktop/kwin/src/utils/edid.h`
- **Purpose:** Public EDID parser/model interface.
- **Important symbols/config:** validity, identity strings, colorimetry/HDR accessors, `likelyNativeResolution`, VRR minimum.
- **Dependencies:** `core/colorspace.h`, Qt value types, `std::optional`.
- **Integration role:** Typed contract between low-level display parsing and higher output policy.
- **Risks:** “Identifier” explicitly not guaranteed unique; callers must not assume stable uniqueness.
- **Study notes:** Inspect where `identifier()` is used as a key.

### `sources/desktop/kwin/src/utils/envvar.h`
- **Purpose:** Safe optional wrappers for environment variable parsing.
- **Important symbols/config:** `environmentVariableIntValue`, `environmentVariableBoolValue` (`1` => `true`).
- **Dependencies:** Qt env helpers, `std::optional`.
- **Integration role:** Centralizes env-driven feature toggles.
- **Risks:** Bool parser ignores common strings (`true/false`); only int parse works.
- **Study notes:** Catalog current env variables using this helper.

### `sources/desktop/kwin/src/utils/executable_path.h`
- **Purpose:** Declares cross-platform function to resolve executable path by PID.
- **Important symbols/config:** `KWIN_EXPORT QString executablePathFromPid(pid_t)`.
- **Dependencies:** Qt string, platform-specific implementation units.
- **Integration role:** Used by service metadata/security policy helpers.
- **Risks:** API gives empty string on failure; callers must handle gracefully.
- **Study notes:** Review all policy decisions that depend on this lookup.

### `sources/desktop/kwin/src/utils/executable_path_proc.cpp`
- **Purpose:** Linux implementation via `/proc/<pid>/exe` symlink.
- **Important symbols/config:** `QFileInfo(...).symLinkTarget()`.
- **Dependencies:** procfs availability.
- **Integration role:** Backend selected when `CMAKE_SYSTEM_NAME` matches Linux.
- **Risks:** Namespace/container/proc restrictions can return empty/incorrect paths.
- **Study notes:** Validate behavior under sandboxed apps.

### `sources/desktop/kwin/src/utils/executable_path_sysctl.cpp`
- **Purpose:** FreeBSD implementation via `sysctl(KERN_PROC_PATHNAME, pid)`.
- **Important symbols/config:** MIB query + `realpath`.
- **Dependencies:** FreeBSD sysctl APIs.
- **Integration role:** FreeBSD backend for PID-to-executable resolution.
- **Risks:** `realpath(buf, nullptr)` allocates memory; current code does not free it (potential leak).
- **Study notes:** Confirm expected ownership semantics and patch if needed.

### `sources/desktop/kwin/src/utils/filedescriptor.cpp`
- **Purpose:** RAII wrapper for Unix file descriptors with move semantics and readiness helpers.
- **Important symbols/config:** destructor/`reset` close path, `duplicate`, `isReadable/isClosed` via `poll`.
- **Dependencies:** POSIX `close/fcntl/poll`, Qt logging category.
- **Integration role:** Core primitive used by pipes, socketpairs, memfd wrappers.
- **Risks:** `isClosed` treats poll errors as closed; may conflate transient errors.
- **Study notes:** Check call sites relying on `isClosed` for state machines.

### `sources/desktop/kwin/src/utils/filedescriptor.h`
- **Purpose:** Interface for `FileDescriptor`.
- **Important symbols/config:** move-only class, bool conversion, static and instance query methods.
- **Dependencies:** export macro.
- **Integration role:** Common header for fd-owning utilities.
- **Risks:** No copy semantics by design; accidental copies prevented.
- **Study notes:** Ensure API use prefers `take()` when transferring ownership externally.

### `sources/desktop/kwin/src/utils/gravity.cpp`
- **Purpose:** Applies resize gravity rules to move rectangle relative to bounds.
- **Important symbols/config:** `Gravity::apply` switch over `Kind`.
- **Dependencies:** `RectF`.
- **Integration role:** Geometry transformation helper for resize/path-dependent placement.
- **Risks:** Behavior for each gravity is non-obvious; mistakes here manifest as window jump bugs.
- **Study notes:** Cross-check against X11/ICCCM gravity expectations.

### `sources/desktop/kwin/src/utils/gravity.h`
- **Purpose:** Declares gravity abstraction and enum.
- **Important symbols/config:** `Kind` values and `apply`.
- **Dependencies:** geometry core.
- **Integration role:** Shared type for resize anchoring.
- **Risks:** Implicit `operator Kind()` may allow unintended conversions.
- **Study notes:** Inspect parser/mapping from protocol gravity values.

### `sources/desktop/kwin/src/utils/kernel.h`
- **Purpose:** Reads Linux kernel version into `Version`.
- **Important symbols/config:** `linuxKernelVersion()` using `uname`, `Version::parseString`.
- **Dependencies:** `sys/utsname.h`, `Version`.
- **Integration role:** Runtime feature gating by kernel capability/version.
- **Risks:** No `uname` error check; non-Linux returns `0.0.0`.
- **Study notes:** Find users to see which kernel thresholds are enforced.

### `sources/desktop/kwin/src/utils/keys.h`
- **Purpose:** Key helpers for media keys and modifier-string parsing.
- **Important symbols/config:** `s_mediaKeys`, `isMediaKey`, `stringToKeyboardModifiers`.
- **Dependencies:** Qt key enums, ranges.
- **Integration role:** Input/settings translation helper.
- **Risks:** Modifier parser ignores unknown tokens silently.
- **Study notes:** Verify accepted strings from QML/UI producers.

### `sources/desktop/kwin/src/utils/lightsensor.cpp`
- **Purpose:** DBus-backed ambient light sensor client via `net.hadess.SensorProxy`.
- **Important symbols/config:** `LightSensor`, internal `LightSensorSubscription`, async `ClaimLight/Get`, service watcher, unit filter to `"lux"`.
- **Dependencies:** generated DBus interfaces, `intoFuture`, Qt DBus/service watcher.
- **Integration role:** Supplies ambient readings to adaptive behavior (e.g., brightness/color policies).
- **Risks:** Only accepts lux unit; other units drop readings. No retry/backoff strategy beyond service watcher lifecycle.
- **Study notes:** Inspect signal consumers of `readingReceived()` for debounce/smoothing.

### `sources/desktop/kwin/src/utils/lightsensor.h`
- **Purpose:** Public QObject interface for ambient light sensor state.
- **Important symbols/config:** `isAvailable`, `reading`, enable/disable subscription, signals.
- **Dependencies:** QObject, optional values, DBus watcher forward declarations.
- **Integration role:** Clean boundary for sensor feature toggles in higher modules.
- **Risks:** `availableChanged` declared but availability depends on remote property fidelity.
- **Study notes:** Confirm threading assumptions (main thread event loop).

### `sources/desktop/kwin/src/utils/memorymap.h`
- **Purpose:** Move-only RAII wrapper over `mmap/munmap`.
- **Important symbols/config:** constructors for mapping, `isValid/data/size`.
- **Dependencies:** POSIX `mmap`, `munmap`.
- **Integration role:** Safer mapped-memory lifecycle management.
- **Risks:** Size stored as `int`; large mappings could overflow on some paths.
- **Study notes:** Check usage for trusted mapping sizes.

### `sources/desktop/kwin/src/utils/orientationsensor.cpp`
- **Purpose:** DBus-backed accelerometer orientation sensor client.
- **Important symbols/config:** `OrientationSensor`, `OrientationSensorSubscription`, string→`AccelerometerOrientation` mapping.
- **Dependencies:** SensorProxy DBus interfaces, futures helper, service watcher.
- **Integration role:** Provides orientation updates for auto-rotate/transform decisions.
- **Risks:** Enum includes `FaceUp/FaceDown` but mapping does not populate them from strings.
- **Study notes:** Verify upstream SensorProxy orientation vocabulary and missing mappings.

### `sources/desktop/kwin/src/utils/orientationsensor.h`
- **Purpose:** Public API for orientation sensor.
- **Important symbols/config:** `AccelerometerOrientation` enum, availability/reading/enabled methods, signals.
- **Dependencies:** QObject.
- **Integration role:** Consumer-facing sensor abstraction.
- **Risks:** Initial reading is `Undefined`; callers must handle that explicitly.
- **Study notes:** Track where orientation transitions drive output rotation.

### `sources/desktop/kwin/src/utils/pipe.h`
- **Purpose:** Simple factory for Unix pipe endpoints with RAII descriptors.
- **Important symbols/config:** `Pipe::create(flags)` using `pipe2`.
- **Dependencies:** `FileDescriptor`, POSIX `pipe2`.
- **Integration role:** IPC primitive for internal async workflows.
- **Risks:** Non-portable to systems lacking `pipe2` unless build guards exist elsewhere.
- **Study notes:** Check passed flags (`O_CLOEXEC`, nonblocking) at call sites.

### `sources/desktop/kwin/src/utils/proximitysensor.cpp`
- **Purpose:** DBus-backed proximity sensor client.
- **Important symbols/config:** `ProximitySensor`, internal subscription using `ClaimProximity`, property `ProximityNear`.
- **Dependencies:** SensorProxy DBus interfaces, service watcher, `intoFuture`.
- **Integration role:** Optional sensor input for proximity-aware behavior.
- **Risks:** Header declares `availableChanged` but implementation has no availability tracking/emission.
- **Study notes:** Confirm whether omission is intentional or interface drift.

### `sources/desktop/kwin/src/utils/proximitysensor.h`
- **Purpose:** Public interface for proximity readings and subscription control.
- **Important symbols/config:** optional bool reading, enable/disable, signals.
- **Dependencies:** QObject, DBus watcher fwd decl.
- **Integration role:** Upstream abstraction for consumers not tied to DBus details.
- **Risks:** Ambiguous semantics for `std::nullopt` vs `false` if not documented to callers.
- **Study notes:** Audit consumers for tri-state handling.

### `sources/desktop/kwin/src/utils/ramfile.cpp`
- **Purpose:** Creates in-memory transferable file (memfd or temp-file fallback), writes payload, applies seals.
- **Important symbols/config:** `HAVE_MEMFD`, constructor with data copy and `Flag::SealWrite`, `effectiveFlags()`.
- **Dependencies:** `FileDescriptor` or `QTemporaryFile`, `mmap`, `fcntl` seals.
- **Integration role:** Efficient large-blob sharing (e.g., keymaps) over fd passing.
- **Risks:** Fallback path relies on filesystem semantics; seal operations may silently not apply.
- **Study notes:** Verify callers check `effectiveFlags()` before multi-client reuse.

### `sources/desktop/kwin/src/utils/ramfile.h`
- **Purpose:** API declaration for RAM-backed file abstraction.
- **Important symbols/config:** `Flag::SealWrite`, `fd`, `size`, `isValid`, move semantics.
- **Dependencies:** compile-time `HAVE_MEMFD`.
- **Integration role:** Portable fd-backed blob transport abstraction.
- **Risks:** Comment mentions `seal()` but API only exposes flags/effective flags (doc drift).
- **Study notes:** Align docs with implementation to avoid misuse.

### `sources/desktop/kwin/src/utils/realtime.cpp`
- **Purpose:** Attempts to elevate current thread to realtime scheduling.
- **Important symbols/config:** `gainRealTime()`, `HAVE_SCHED_RESET_ON_FORK`, `pthread_setschedparam`.
- **Dependencies:** pthread/sched APIs, runtime capabilities (`CAP_SYS_NICE`).
- **Integration role:** Latency-sensitive path tuning hook.
- **Risks:** Failure is only logged; scheduling assumptions must remain optional.
- **Study notes:** Identify where this is called and whether fallback QoS exists.

### `sources/desktop/kwin/src/utils/realtime.h`
- **Purpose:** Exports realtime scheduling helper.
- **Important symbols/config:** `KWIN_EXPORT void gainRealTime();`
- **Dependencies:** none beyond export macro.
- **Integration role:** Public utility hook.
- **Risks:** API name implies success though call may fail.
- **Study notes:** Consider whether return status would improve observability.

### `sources/desktop/kwin/src/utils/resource.h`
- **Purpose:** Typed cast helper from `wl_resource*` to KWin object.
- **Important symbols/config:** `resource_cast<T>()` requiring `ObjectType::Resource::fromResource`.
- **Dependencies:** Wayland resource conventions in wrapper classes.
- **Integration role:** Reduces repetitive cast boilerplate in Wayland handlers.
- **Risks:** Template assumes strict class contract; misuse yields compile errors or null.
- **Study notes:** Inventory classes implementing the required nested `Resource` adapter.

### `sources/desktop/kwin/src/utils/serial.h`
- **Purpose:** Wrap-around-aware comparison type for 32-bit serial counters.
- **Important symbols/config:** `UInt32Serial`, custom `<=>` returning `std::weak_ordering`.
- **Dependencies:** C++20 compare, limits.
- **Integration role:** Correct ordering for protocol serials with rollover.
- **Risks:** Weak ordering around half-range boundary can be context-dependent.
- **Study notes:** Validate usage domains where ambiguous midpoint cases cannot occur.

### `sources/desktop/kwin/src/utils/serviceutils.h`
- **Purpose:** Maps process executable/desktop id to service metadata fields (Wayland and restricted DBus interfaces).
- **Important symbols/config:** field keys `X-KDE-Wayland-Interfaces`, `X-KDE-DBUS-Restricted-Interfaces`; `fetchProcessServiceField`.
- **Dependencies:** `executablePathFromPid`, `KApplicationTrader`, `KService`, `QProcess`.
- **Integration role:** Policy/config discovery for per-app capabilities.
- **Risks:** Matches by canonical executable path only; wrappers/launchers may misassociate services.
- **Study notes:** Confirm first-match behavior when multiple services share executable.

### `sources/desktop/kwin/src/utils/socketpair.h`
- **Purpose:** RAII factory for Unix socket pair.
- **Important symbols/config:** `SocketPair::create(domain,type,protocol)`.
- **Dependencies:** `socketpair`, `FileDescriptor`.
- **Integration role:** Bidirectional local IPC primitive.
- **Risks:** Caller must choose `SOCK_CLOEXEC`/nonblock in `type` where needed.
- **Study notes:** Review security-sensitive channels for proper flags.

### `sources/desktop/kwin/src/utils/softwarevsyncmonitor.cpp`
- **Purpose:** Synthetic vblank generator using timer and configured refresh rate.
- **Important symbols/config:** `SoftwareVsyncMonitor::arm`, `alignTimestamp`, emits `vblankOccurred`.
- **Dependencies:** `QTimer`, chrono.
- **Integration role:** Fallback vsync source when hardware/event-based monitoring unavailable.
- **Risks:** Timer millisecond granularity may add jitter; default `m_refreshRate=60000` implies milli-Hz interpretation.
- **Study notes:** Check expected units of refresh rate at call sites.

### `sources/desktop/kwin/src/utils/softwarevsyncmonitor.h`
- **Purpose:** Interface declaration for software vsync monitor.
- **Important symbols/config:** `create`, `setRefreshRate`, override `arm`.
- **Dependencies:** base `VsyncMonitor`.
- **Integration role:** Pluggable monitor implementation in render timing stack.
- **Risks:** No explicit validation for zero/invalid refresh rate.
- **Study notes:** Confirm guards upstream prevent division-by-zero in `arm()`.

### `sources/desktop/kwin/src/utils/subsurfacemonitor.cpp`
- **Purpose:** Recursively tracks and signals changes in Wayland sub-surface trees.
- **Important symbols/config:** `registerSurface/registerSubSurface`, forwards child events to monitor-level signals.
- **Dependencies:** `SurfaceInterface`, `SubSurfaceInterface`.
- **Integration role:** Central observer for compositing/tree-structure invalidation.
- **Risks:** Dynamic tree changes rely on connect/disconnect correctness to avoid stale callbacks.
- **Study notes:** Validate behavior with deep nesting and rapid add/remove sequences.

### `sources/desktop/kwin/src/utils/subsurfacemonitor.h`
- **Purpose:** QObject API for sub-surface tree change notifications.
- **Important symbols/config:** signals for add/remove/move/resize/map/unmap/commit.
- **Dependencies:** Wayland surface types (forward-declared).
- **Integration role:** Used by components needing coherent sub-surface lifecycle events.
- **Risks:** Signal-only API has no direct state snapshot.
- **Study notes:** Pair with caller-side tree queries to avoid race assumptions.

### `sources/desktop/kwin/src/utils/svgcursorreader.cpp`
- **Purpose:** Loads cursor sprites from scalable cursor package (`metadata.json` + SVG frames).
- **Important symbols/config:** `SvgCursorMetaDataEntry::parse`, `SvgCursorReader::load`, hotspot/size scaling, frame delay.
- **Dependencies:** JSON parsing, `QSvgRenderer`, painting into DPR-aware `QImage`.
- **Integration role:** Backend for SVG cursor themes discovered by `CursorTheme`.
- **Risks:** Strict metadata parsing aborts entire cursor on any malformed entry.
- **Study notes:** Evaluate whether partial-frame tolerance would improve robustness.

### `sources/desktop/kwin/src/utils/svgcursorreader.h`
- **Purpose:** Declares SVG cursor loading API.
- **Important symbols/config:** `load(filePath, desiredSize, dpr)`.
- **Dependencies:** `CursorSprite` types via `cursortheme.h`.
- **Integration role:** Reader abstraction parallel to XCursor backend.
- **Risks:** API does not expose parse diagnostics beyond empty list.
- **Study notes:** Could be extended with error reporting for troubleshooting themes.

### `sources/desktop/kwin/src/utils/udev.cpp`
- **Purpose:** Wraps libudev enumeration/monitoring for GPUs/render nodes and device metadata.
- **Important symbols/config:** `Udev`, `UdevDevice`, `UdevMonitor`, internal `UdevEnumerate`, GPU sort preference (non-USB, boot_vga).
- **Dependencies:** `libudev`, Qt containers/logging.
- **Integration role:** Device discovery backbone for DRM backend initialization and hotplug handling.
- **Risks:** FreeBSD path hardcodes single node assumptions; USB/hotplug heuristics may not match all hardware topologies.
- **Study notes:** Compare selected primary GPU behavior with multi-GPU systems.

### `sources/desktop/kwin/src/utils/udev.h`
- **Purpose:** Public declarations for udev wrapper classes.
- **Important symbols/config:** conversion operators to raw udev pointers, list/query APIs.
- **Dependencies:** libudev opaque types, STL/Qt containers.
- **Integration role:** Low-level device access contract for higher backends.
- **Risks:** Raw pointer conversion operators ease interop but can hide lifetime boundaries.
- **Study notes:** Track ownership expectations when passing to external C APIs.

### `sources/desktop/kwin/src/utils/version.cpp`
- **Purpose:** Implements semantic-ish version utility with parsing and formatting.
- **Important symbols/config:** `parseString` trims prefix/suffix noise and parses `major.minor.patch`.
- **Dependencies:** Qt character/string utilities.
- **Integration role:** Shared version comparisons across feature gating.
- **Risks:** Uses `toInt()` without explicit error handling; malformed tokens become `0`.
- **Study notes:** Review callers needing strict parse failure detection.

### `sources/desktop/kwin/src/utils/version.h`
- **Purpose:** `Version` value type API.
- **Important symbols/config:** defaulted `<=>`, `isValid`, string/byte conversion, static parser.
- **Dependencies:** Qt string/bytearray.
- **Integration role:** Common lightweight version representation.
- **Risks:** `isValid` treats `0.0.1` etc. as valid, which is fine but should match caller expectations.
- **Study notes:** Ensure ordering semantics are sufficient for all version schemes in use.

### `sources/desktop/kwin/src/utils/vsyncmonitor.cpp`
- **Purpose:** Minimal base-class constructor definition.
- **Important symbols/config:** `VsyncMonitor::VsyncMonitor() = default`.
- **Dependencies:** QObject moc linkage.
- **Integration role:** Shared abstract base for vsync implementations.
- **Risks:** None here; behavior defined by subclasses.
- **Study notes:** Focus analysis on concrete monitors.

### `sources/desktop/kwin/src/utils/vsyncmonitor.h`
- **Purpose:** Abstract interface for vblank monitoring.
- **Important symbols/config:** pure virtual slot `arm()`, signals `errorOccurred`, `vblankOccurred(timestamp)`.
- **Dependencies:** QObject, chrono.
- **Integration role:** Polymorphic timing source for rendering loop.
- **Risks:** Contract for when to re-arm is implicit.
- **Study notes:** Check renderer’s scheduling assumptions against each implementation.

### `sources/desktop/kwin/src/utils/xcbutils.cpp`
- **Purpose:** X11 utility implementation: extension probing, SHM setup, coordinate conversion, atom/mime helpers.
- **Important symbols/config:** `Extensions` singleton/version probing, `Shm` RAII, `toXNative/fromXNative`, atom mapping helpers.
- **Dependencies:** XCB extension libs (`randr`, `shape`, `xfixes`, `sync`, etc.), global X11 app context, `UniqueCPtr`.
- **Integration role:** Core X11 backend support and protocol convenience layer.
- **Risks:** Global singleton lifecycle and raw X11 interactions are error-prone; SHM assumptions (`MAXSIZE`) are fixed heuristic.
- **Study notes:** Follow extension availability checks in X11 codepaths to see fallback behavior.

### `sources/desktop/kwin/src/utils/xcbutils.h`
- **Purpose:** Large X11 helper header with RAII wrappers/templates over XCB requests and window ops.
- **Important symbols/config:** `WrapperData/Wrapper/AbstractWrapper`, macro generators, `Window`, `Property`, RandR wrappers, `Extensions`, `Shm`.
- **Dependencies:** `KWIN_BUILD_X11`, XCB, KWin X11 globals/types.
- **Integration role:** Primary abstraction layer reducing raw XCB boilerplate across legacy/Xwayland paths.
- **Risks:** Template complexity can hide ownership/response-lifetime bugs; many inline operations directly mutate X server state.
- **Study notes:** Start with `Property` and `Window` wrappers, then map high-traffic call sites.

### `sources/desktop/kwin/src/utils/xcursorreader.cpp`
- **Purpose:** Loads classic XCursor files into `CursorSprite` frames.
- **Important symbols/config:** `XcursorXcFileLoadImages`, per-frame DPR normalization and hotspot scaling.
- **Dependencies:** bundled `3rdparty/xcursor.h`, `QFile`, image memory copy.
- **Integration role:** Raster cursor backend used by `CursorTheme`.
- **Risks:** Returns empty on any file/read parse failure; no partial degradation.
- **Study notes:** Compare frame scaling behavior with SVG backend for consistency.

### `sources/desktop/kwin/src/utils/xcursorreader.h`
- **Purpose:** Declares XCursor loading API.
- **Important symbols/config:** static `load(filePath, desiredSize, dpr)`.
- **Dependencies:** `CursorSprite` type.
- **Integration role:** Reader abstraction used by cursor theme registry.
- **Risks:** Same opaque-error surface as SVG reader.
- **Study notes:** Consider unified diagnostics path across both cursor readers.

