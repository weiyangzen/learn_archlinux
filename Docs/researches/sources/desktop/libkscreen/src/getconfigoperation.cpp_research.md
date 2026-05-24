# Research: sources/desktop/libkscreen/src/getconfigoperation.cpp

Source group: `group-011518-099d431401e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/libkscreen/src/CMakeLists.txt`
- **Purpose:** Defines how `KF6Screen` (libkscreen core library) is built, linked, exported, and installed.
- **Important symbols/config:** `libkscreen_SRCS`, `qt_add_dbus_interface(...org.kde.KScreen.Backend.xml...)`, logging categories `KSCREEN` and `KSCREEN_EDID`, shared target `KF6Screen`, alias `KF6::Screen`, optional QCH docs and pkg-config generation.
- **Dependencies:** Qt Core/Gui/DBus, `Qt::GuiPrivate` (`QX11Info` usage), KDE ECM macros.
- **Integration role:** Central build hub for all API/data-model/operation classes plus backend DBus glue; also includes subtools (`backendlauncher`, `doctor`, `libdpms`).
- **Risks:** Private Qt API link (`Qt::GuiPrivate`) can be ABI-fragile; header install mixes private `backendmanager_p.h` (intentional for tests but easy to misuse).

### `sources/desktop/libkscreen/src/Messages.sh`
- **Purpose:** Extracts translatable strings into `libkscreen6_qt.pot`.
- **Important symbols/config:** Uses `$EXTRACT_TR_STRINGS` + `lupdate/lconvert` path via KDE i18n tooling; scans `*.cpp/*.h/*.ui/*.qml`.
- **Dependencies:** Shell, KDE translation extraction environment (`$podir`, extraction helpers).
- **Integration role:** Localization pipeline support for library/user-facing messages.
- **Risks:** Uses backticks + `find` without robust quoting; unusual filenames/spaces could break extraction.

### `sources/desktop/libkscreen/src/abstractbackend.cpp`
- **Purpose:** Provides default no-op implementations for optional backend hooks.
- **Important symbols/config:** `AbstractBackend::init(...)` ignores arguments; `edid(int)` returns empty `QByteArray`.
- **Dependencies:** Qt core types.
- **Integration role:** Base behavior for concrete backends; lets backends omit EDID support safely.
- **Risks:** Silent defaults can hide missing backend initialization/EDID support.

### `sources/desktop/libkscreen/src/abstractbackend.h`
- **Purpose:** Declares backend interface contract for in-process/out-of-process implementations.
- **Important symbols/config:** `SetConfigResult = std::expected<void, QString>`, pure virtuals `name/serviceName/config/setConfig/isValid`, signal `configChanged`.
- **Dependencies:** Qt `QObject`, `QFuture`; libkscreen `types.h`.
- **Integration role:** Core abstraction used by `BackendManager`, `GetConfigOperation`, `SetConfigOperation`.
- **Risks:** Async contract is strict (`QFuture` semantics differ by process mode); implementers must ensure thread-safe signal/config behavior.

### `sources/desktop/libkscreen/src/backendmanager.cpp`
- **Purpose:** Singleton orchestrator that selects, starts, and communicates with screen backends (plugin or DBus launcher).
- **Important symbols/config:** Env vars `KSCREEN_BACKEND_INPROCESS`, `KSCREEN_BACKEND`; platform heuristic (`X11 -> XRandR`, `wayland -> KWayland`); methods `requestBackend`, `loadBackendInProcess`, `shutdownBackend`.
- **Dependencies:** Qt DBus, plugin loading, `QX11Info` private API, `ConfigMonitor`, `GetConfigOperation`, generated DBus interface.
- **Integration role:** Central runtime bridge between API operations and actual backend implementation.
- **Risks:** State machine complexity (pending requests/shutdown loop/service watcher); `mBackendService` handling is fragile-looking; hard waits (`QThread::msleep`) can stall shutdown paths.

### `sources/desktop/libkscreen/src/backendmanager_p.h`
- **Purpose:** Private (non-ABI-stable) declaration of `BackendManager`.
- **Important symbols/config:** `Method { InProcess, OutOfProcess }`, singleton API, backend selection/loading, DBus lifecycle methods.
- **Dependencies:** Qt DBus/service watcher/plugin/event loop/timer; `types.h`.
- **Integration role:** Internal coordination point for all config operations and monitor wiring.
- **Risks:** Explicitly unstable private header is installed for tests; external consumers may accidentally depend on internals.

### `sources/desktop/libkscreen/src/config.cpp`
- **Purpose:** Implements `Config` data model, validity checks, output collection management, priority normalization, and config merging.
- **Important symbols/config:** `canBeApplied(...)`, `adjustPriorities(...)`, `connectedOutputsHash()`, logical-size helpers, `apply(...)`.
- **Dependencies:** `BackendManager` (for current config), `Output`, `Screen`, Qt containers/hash/geometry.
- **Integration role:** Core mutable snapshot used by get/set operations, monitor updates, and backend serialization.
- **Risks:** Priority logic is subtle; geometry constraint math depends on global coordinates and rotation/scale correctness; `canBeApplied` assumptions can reject edge layouts unexpectedly.

### `sources/desktop/libkscreen/src/config.h`
- **Purpose:** Public API for screen configuration object and validation/prioritization utilities.
- **Important symbols/config:** `ValidityFlag`, `Feature` flags (`PerOutputScaling`, `PrimaryDisplay`, etc.), output/screen accessors, `adjustPriorities`, tablet mode flags.
- **Dependencies:** `output.h`, `screen.h`, Qt meta-object/property system.
- **Integration role:** Main library object exposed to clients and used throughout operations/monitor.
- **Risks:** Large surface area with behavior coupled to backend feature flags; callers can create inconsistent intermediate states unless they call priority normalization.

### `sources/desktop/libkscreen/src/configmonitor.cpp`
- **Purpose:** Tracks backend configuration changes and propagates updates into watched `Config` instances.
- **Important symbols/config:** Singleton monitor, backend ready/change handlers, pending EDID request map, `updateConfigs(...)`.
- **Dependencies:** `BackendManager`, DBus backend interface, `ConfigSerializer`, `GetConfigOperation`.
- **Integration role:** Live-sync layer so clients holding `ConfigPtr` get updates without recreating objects.
- **Risks:** Async EDID fan-out and weak-pointer list management are race-prone; failed EDID calls can block final update until cleanup.

### `sources/desktop/libkscreen/src/configmonitor.h`
- **Purpose:** Public monitor API for registering/unregistering configs and receiving `configurationChanged`.
- **Important symbols/config:** `instance()`, `addConfig`, `removeConfig`, internal `connectInProcessBackend`.
- **Dependencies:** `config.h`, Qt object system.
- **Integration role:** External entry point for change notifications.
- **Risks:** Singleton lifecycle/global state; misuse of add/remove can retain stale watchers.

### `sources/desktop/libkscreen/src/configoperation.cpp`
- **Purpose:** Base async operation framework with shared backend-request and sync-wait (`exec`) logic.
- **Important symbols/config:** `ConfigOperationPrivate::requestBackend/loadBackend`, deferred `start` via queued invoke, `emitResult` and `finished`.
- **Dependencies:** `BackendManager`, Qt event loop/meta-object, DBus interface type.
- **Integration role:** Foundation for `GetConfigOperation` and `SetConfigOperation`.
- **Risks:** Nested event loop in `exec()` can cause reentrancy pitfalls; lifetime management differs between async and `exec()` paths.

### `sources/desktop/libkscreen/src/configoperation.h`
- **Purpose:** Abstract operation API for config get/set workflow.
- **Important symbols/config:** `Option { NoOptions, NoEDID }`, `hasError/errorString`, pure virtual `config()`, virtual `start()`.
- **Dependencies:** Qt object model, `types.h`.
- **Integration role:** Public operation contract used by clients.
- **Risks:** Header comment placeholder indicates doc debt; operation misuse (ignoring `finished`) can leak intent or block UI with `exec()`.

### `sources/desktop/libkscreen/src/configoperation_p.h`
- **Purpose:** Private helper class for common operation internals.
- **Important symbols/config:** DBus backend-ready hook, in-process `loadBackend`, queued `doEmitResult`.
- **Dependencies:** `abstractbackend.h`, generated `backendinterface.h`, `configoperation.h`.
- **Integration role:** Internal shared mechanics across operation subclasses.
- **Risks:** Error state is private and string-based only; no structured error typing.

### `sources/desktop/libkscreen/src/configserializer.cpp`
- **Purpose:** Serializes/deserializes config/output/mode/screen between Qt/DBus maps and in-memory models.
- **Important symbols/config:** `serializeConfig/Output/...`, `deserializeConfig/Output/...`, key schema (`features`, `outputs`, `screen`, HDR/VRR/etc fields).
- **Dependencies:** Qt DBus argument parsing, JSON objects, model classes.
- **Integration role:** Wire-format bridge for backend DBus calls and persisted/transported config payloads.
- **Risks:** Strict key parsing returns null on unknown keys; schema drift between serializer/deserializer/backends can fail whole operations.

### `sources/desktop/libkscreen/src/configserializer_p.h`
- **Purpose:** Serializer API declarations and generic list (de)serialization templates.
- **Important symbols/config:** `serializeList<T>`, `deserializeList<T>`, exported conversion function signatures.
- **Dependencies:** Qt DBus/JSON/QVariant, libkscreen pointer types.
- **Integration role:** Shared private contract for operations and monitor code paths.
- **Risks:** Template deserialization relies on QVariant conversions; weak type safety across DBus payloads.

### `sources/desktop/libkscreen/src/edid.cpp`
- **Purpose:** Parses raw EDID bytes into structured monitor identity and color/size metadata.
- **Important symbols/config:** EDID offsets/descriptors constants, vendor lookup via `PNP_IDS`, checksum/hash generation, color primaries/gamma parsing.
- **Dependencies:** Qt file/hash/string; raw byte parsing logic.
- **Integration role:** Enriches `Output` metadata (vendor/model/hash/device identity).
- **Risks:** Parser assumes baseline EDID layout and len>=128; malformed blocks and vendor-db absence reduce fidelity; uses legacy math (`pow`) per bit.

### `sources/desktop/libkscreen/src/edid.h`
- **Purpose:** Public EDID object API with readonly properties for monitor metadata.
- **Important symbols/config:** `deviceId/name/vendor/serial/eisaId/hash/pnpId`, color/gamma accessors, `rawData`.
- **Dependencies:** Qt object/property system.
- **Integration role:** Owned by `Output`, used for monitor identification and profile decisions.
- **Risks:** Validity-gated getters mostly return empty on parse failure; callers must check `isValid()`.

### `sources/desktop/libkscreen/src/getconfigoperation.cpp`
- **Purpose:** Fetches current config from backend and optionally resolves EDID per connected output.
- **Important symbols/config:** `GetConfigOperationPrivate`, `options` (`NoEDID`), DBus callbacks `onConfigReceived/onEDIDReceived`.
- **Dependencies:** `BackendManager`, DBus interface, `ConfigSerializer`, `Output`.
- **Integration role:** Primary read path for clients and internal refresh flows.
- **Risks:** Any EDID DBus error currently fails whole operation; multiple async watchers require careful ordering/lifetime.

### `sources/desktop/libkscreen/src/getconfigoperation.h`
- **Purpose:** Public class declaration for config retrieval operation.
- **Important symbols/config:** ctor with `Options`, override `config()`, protected `start()`.
- **Dependencies:** `configoperation.h`.
- **Integration role:** User-facing API wrapper around `GetConfigOperationPrivate`.
- **Risks:** None beyond base operation caveats.

### `sources/desktop/libkscreen/src/log.cpp`
- **Purpose:** Optional cross-process file logging facility for KScreen internals.
- **Important symbols/config:** `KSCREEN_LOGGING` env var toggle, custom Qt message handler, log file under generic data location, context tagging.
- **Dependencies:** Qt logging/date/file/system paths.
- **Integration role:** Diagnostic infrastructure used by manager/operations to correlate multi-process events.
- **Risks:** Global message handler side effects; synchronous append I/O on log path; implementation does not honor `KSCREEN_LOGFILE` despite header docs.

### `sources/desktop/libkscreen/src/log.h`
- **Purpose:** API for internal file logger singleton and context-aware logging.
- **Important symbols/config:** `Log::instance()`, static `log(...)`, `setContext`, `enabled`, `logFile`.
- **Dependencies:** Qt logging categories.
- **Integration role:** Shared debugging surface across lib and helpers.
- **Risks:** Documentation and implementation appear slightly out of sync (custom logfile env var mention).

### `sources/desktop/libkscreen/src/mode.cpp`
- **Purpose:** Implements display mode value object (id/name/size/refresh) with change notifications.
- **Important symbols/config:** clone/copy-private pattern, `operator==`, `modeChanged` signal emissions on setters.
- **Dependencies:** Qt object/types.
- **Integration role:** Component of each `Output` mode list and serialization payload.
- **Risks:** `operator==` compares size/rate only (not id/name), which may surprise equality consumers.

### `sources/desktop/libkscreen/src/mode.h`
- **Purpose:** Public `Mode` API definition and debug stream operator declaration.
- **Important symbols/config:** Q_PROPERTIES for id/name/size/refreshRate; `modeChanged` signal.
- **Dependencies:** Qt meta-object/debug; `types.h`.
- **Integration role:** Stable API type used in output capabilities and config operations.
- **Risks:** `const QString id() const` return style is old-style API but harmless.

### `sources/desktop/libkscreen/src/output.cpp`
- **Purpose:** Implements rich output/monitor model: identity, geometry, modes, replication, scaling, HDR/color, brightness, etc.
- **Important symbols/config:** Massive `Private` state, `apply(...)` diff-and-emit strategy, `preferredModeId` selection, EDID integration, capability-gated fields.
- **Dependencies:** `Edid`, `Mode`, Qt geometry/hash/application.
- **Integration role:** Most detailed per-display state object used by config validation, serialization, and backend operations.
- **Risks:** Large mutable surface and many signals increase regression risk; `preferredModeId()` assumes preferred IDs resolve; `setEdrPolicy` emits `edrPolicy()` instead of `edrPolicyChanged()` (likely notification bug).

### `sources/desktop/libkscreen/src/output.h`
- **Purpose:** Public declaration of `Output` and `ModeInfo`, including enums, properties, and control APIs.
- **Important symbols/config:** `Type`, `Rotation`, `Capability` flags, policy enums (`VrrPolicy`, `RgbRange`, `AutoRotatePolicy`, etc.), numerous NOTIFY signals.
- **Dependencies:** Qt meta-object system, `types.h`, `std::optional`.
- **Integration role:** Core API surface for display manipulation/features in clients/backends.
- **Risks:** API breadth and backward-compat constraints make semantic consistency hard; many properties are backend-capability dependent.

### `sources/desktop/libkscreen/src/screen.cpp`
- **Purpose:** Implements aggregate screen constraints/current size object.
- **Important symbols/config:** `id`, `currentSize`, `minSize`, `maxSize`, `maxActiveOutputsCount`, `apply(...)`.
- **Dependencies:** Qt object/types.
- **Integration role:** Constraint companion for `Config::canBeApplied` and backend-provided limits.
- **Risks:** `apply()` updates only mutable subset; callers expecting full sync must recreate/clone as needed.

### `sources/desktop/libkscreen/src/screen.h`
- **Purpose:** Public API for screen-level metadata and limits.
- **Important symbols/config:** Q_PROPERTIES (current/min/max size, max active outputs), setters/getters, `currentSizeChanged`.
- **Dependencies:** Qt object/size; `types.h`.
- **Integration role:** Shared constraint model inside config serialization and validation.
- **Risks:** Minimal signal coverage (only currentSize notify) may limit reactive consumers.

### `sources/desktop/libkscreen/src/setconfigoperation.cpp`
- **Purpose:** Applies a target config via backend and returns resulting config snapshot.
- **Important symbols/config:** Pre-send normalization (`normalizeOutputPositions`, `fixPriorities`), in-process `QFutureWatcher<SetConfigResult>`, out-of-process DBus `setConfig`.
- **Dependencies:** `BackendManager`, `AbstractBackend`, `ConfigSerializer`, Qt DBus/futures/ranges.
- **Integration role:** Primary write path for configuration changes.
- **Risks:** Preprocessing mutates caller-provided config object; normalization depends on feature flags and may shift coordinates unexpectedly.

### `sources/desktop/libkscreen/src/setconfigoperation.h`
- **Purpose:** Public declaration for set-config operation.
- **Important symbols/config:** ctor takes `ConfigPtr`, `config()` accessor, overridden `start()`.
- **Dependencies:** `configoperation.h`.
- **Integration role:** Client entry point for applying configurations.
- **Risks:** Same async/exec caveats as other operations.

### `sources/desktop/libkscreen/src/types.h`
- **Purpose:** Central shared pointer/container typedefs for core model types.
- **Important symbols/config:** `ConfigPtr`, `ScreenPtr`, `OutputPtr`, `ModePtr`, `OutputList`, `ModeList`.
- **Dependencies:** Qt `QSharedPointer`, `QMap`.
- **Integration role:** Common type glue across public API and private internals.
- **Risks:** Uses typedef aliases (not `using`) and Qt containers, so modern C++ interop ergonomics are limited.

