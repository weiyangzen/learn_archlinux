# Research: sources/desktop/libkscreen/backends/kwayland/org.kde.KWin.TabletModeManager.xml

Source group: `group-011471-f249689dea23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/libkscreen/backends/kwayland/CMakeLists.txt`
- Purpose: Builds the Wayland backend plugin module `KSC_KWayland` for libkscreen.
- Important symbols/configuration: `wayland_SRCS`; `qt_add_dbus_interface(... org.kde.KWin.TabletModeManager.xml ...)`; logging category `KSCREEN_WAYLAND`; generated protocol clients from `kde-output-device-v2.xml` and `kde-output-management-v2.xml`; plugin output dir `bin/kf6/kscreen`; no `lib` prefix (`PREFIX ""`).
- Dependencies: Qt6 (`Core`, `DBus`, `Gui`, `WaylandClient`), `KF6::Screen`, `Wayland::Client`, Plasma Wayland protocol XMLs.
- Integration role: Produces loadable backend plugin installed at `${KDE_INSTALL_PLUGINDIR}/kf6/kscreen/`.
- Risks: Hard dependency on protocol XML availability/version compatibility; generated interfaces must match runtime compositor protocol support.
- Study notes: This file defines backend wiring and generated code surface; good entry point for feature/version support assumptions.

### `sources/desktop/libkscreen/backends/kwayland/README.md`
- Purpose: High-level design notes for listing outputs, applying output configs, and internal object ownership.
- Important symbols/configuration: `WaylandBackend::internalConfig()`, `WaylandConfig`, `WaylandOutput`, `Wayland{Screen,Output,...}` update flow; warns output IDs are backend-internal.
- Dependencies: KWin Wayland protocols `org_kde_kwin_outputdevice` and `org_kde_kwin_outputmanagement`.
- Integration role: Explains runtime data flow between protocol objects and KScreen API objects.
- Risks: Doc appears partially stale/inexact (older naming, typos like `OutputManagmenent`), so code should be source of truth.
- Study notes: The “output id scope” warning is critical for avoiding config cross-mapping mistakes.

### `sources/desktop/libkscreen/backends/kwayland/org.kde.KWin.TabletModeManager.xml`
- Purpose: D-Bus introspection contract for KWin tablet mode state.
- Important symbols/configuration: Interface `org.kde.KWin.TabletModeManager`; properties `tabletModeAvailable`, `tabletMode`; signals `tabletModeAvailableChanged`, `tabletModeChanged`.
- Dependencies: Qt DBus code generation (`qt_add_dbus_interface`), KWin session bus service/object path.
- Integration role: Enables backend to expose tablet mode feature/state via `KScreen::Config`.
- Risks: If service/path/interface absent, backend silently degrades tablet mode support.
- Study notes: Only read-only state and change notifications are modeled; no mutating methods.

### `sources/desktop/libkscreen/backends/kwayland/waylandbackend.cpp`
- Purpose: Implements `AbstractBackend` entry points and bridges async config apply lifecycle.
- Important symbols/configuration: `SetConfigJob` (`QPromise<QFuture<SetConfigResult>>` wrapper); `setConfig()` wiring to `WaylandConfig::configChanged/configFailed`; `name()`=`kwayland`; `serviceName()` DBus ID.
- Dependencies: `WaylandConfig`, `WaylandOutputDevice`, Qt concurrent futures, KScreen types.
- Integration role: Plugin-facing façade used by KScreen operations (`config()`, `setConfig()`, `edid()`, `isValid()`).
- Risks: `setConfig()` treats “no changes” as successful finish; callers must not interpret that as compositor acknowledgment.
- Study notes: Signal-scoping helper (`SetConfigJob`) avoids leaking unrelated future completions.

### `sources/desktop/libkscreen/backends/kwayland/waylandbackend.h`
- Purpose: Declares Wayland backend plugin class.
- Important symbols/configuration: `Q_PLUGIN_METADATA(IID "org.kf6.kscreen.backends.kwayland")`; overrides for config/query/apply; `m_internalConfig`.
- Dependencies: `abstractbackend.h`, Qt plugin/object system, logging category declaration.
- Integration role: Defines plugin identity and required backend API contract.
- Risks: Minimal; correctness mainly depends on `WaylandConfig` behavior.
- Study notes: Plugin IID is key for runtime backend discovery.

### `sources/desktop/libkscreen/backends/kwayland/waylandconfig.cpp`
- Purpose: Core state manager for outputs and config application against Wayland/KWin protocols.
- Important symbols/configuration: `m_outputManagement` (version 21), `m_outputRegistry` (version 23), `m_outputMap`, `m_initializingOutputs`, `m_blockSignals`, `m_kscreenPendingConfig`; `initKWinTabletMode()`, `applyConfig()`, `currentConfig()`.
- Dependencies: `WaylandOutputManagement`, `WaylandOutputDeviceRegistry`, `WaylandScreen`, DBus tablet manager, `QNativeInterface::QWaylandApplication`, raw `wl_display_roundtrip`.
- Integration role: Maintains canonical backend-internal output state, materializes `KScreen::Config`, and serializes apply requests to compositor.
- Risks: Signal-blocking/pending-config queue is subtle; ordering bugs can cause missed/merged updates. `wl_display_roundtrip` in ctor may have startup timing impact. `configChanged` emitted after both success/failure may trigger extra refresh churn.
- Study notes: Feature flags are explicitly set (`PerOutputScaling`, `TabletMode`, `OutputReplication`, etc.), making this file authoritative for capability exposure.

### `sources/desktop/libkscreen/backends/kwayland/waylandconfig.h`
- Purpose: Declares state manager API/signals and ownership model.
- Important symbols/configuration: signals `configChanged`, `configFailed`; internal maps/lists for active/initializing outputs; pending apply config pointer.
- Dependencies: KScreen config types, Wayland backend helper classes, Qt containers/object model.
- Integration role: Internal orchestrator between backend façade and protocol wrappers.
- Risks: `m_lastOutputId` appears unused in provided code, suggesting legacy field drift.
- Study notes: `outputMap()` exposes raw pointer map copy; lifetime assumptions rely on registry ownership.

### `sources/desktop/libkscreen/backends/kwayland/waylandoutputdevice.cpp`
- Purpose: Wraps `kde_output_device_v2` objects, tracks per-output properties/modes, and translates to/from KScreen output model.
- Important symbols/configuration: `WaylandOutputDeviceRegistry`; static `nextOutputId()` (backend-local IDs); rotation conversion helpers; `updateKScreenOutput()`; `setWlConfig()` with extensive version-gated setters.
- Dependencies: QtWayland generated protocol classes, `WaylandOutputManagement`, KScreen `Output/Mode`, `../utils.h` output type guesser.
- Integration role: Main translation layer between compositor protocol state and user-facing KScreen output configuration.
- Risks: `deviceModeFromId(mode->id())` is dereferenced without null-check in mode apply path; protocol/client divergence could crash. Many unit conversions/scaling (x10,000, refresh*1000) are error-prone. Replication source is always sent when supported (`changed = true`), potentially forcing broader applies.
- Study notes: Handles modern display controls (HDR/WCG/ICC/EDR/ABM/custom modes), so this is the key file for feature parity audits.

### `sources/desktop/libkscreen/backends/kwayland/waylandoutputdevice.h`
- Purpose: Declares output registry and output device wrappers with full protocol callback surface.
- Important symbols/configuration: `WaylandOutputDeviceRegistry` signals `outputAdded/outputRemoved`; large property cache in `WaylandOutputDevice`; `setWlConfig(...)`.
- Dependencies: `qwayland-kde-output-device-v2.h`, KScreen types, Qt Wayland extension base.
- Integration role: Defines data contract used by `WaylandConfig` for runtime state and apply diffs.
- Risks: Many mutable fields with protocol defaults; stale/default values may leak if compositor omits events.
- Study notes: Header shows complete supported protocol callbacks and is useful for mapping protocol-version growth.

### `sources/desktop/libkscreen/backends/kwayland/waylandoutputdevicemode.cpp`
- Purpose: Wraps `kde_output_device_mode_v2` and exposes immutable-ish mode metadata/state.
- Important symbols/configuration: static `nextId()` (backend-local mode IDs), callbacks for size/refresh/preferred/flags/removed, `get()` from protocol object.
- Dependencies: QtWayland generated mode wrapper, KScreen `ModeInfo` flags.
- Integration role: Sub-object used by `WaylandOutputDevice` to build KScreen mode lists and mode selection requests.
- Risks: Mode IDs are process-local and synthetic; persistence/comparison across sessions is invalid.
- Study notes: Refresh is normalized from mHz to Hz (`/1000.0`), matching KScreen expectations.

### `sources/desktop/libkscreen/backends/kwayland/waylandoutputdevicemode.h`
- Purpose: Declares mode wrapper interface and stored fields.
- Important symbols/configuration: getters `id/refreshRate/size/preferred/flags`; signal `removed`.
- Dependencies: `output.h`, generated Wayland mode bindings, Qt object model.
- Integration role: Typed adapter for per-mode protocol updates.
- Risks: None major beyond lifetime coupling to parent output object and protocol callbacks.
- Study notes: Flags support includes custom and reduced-blanking, used later for custom mode round-trip.

### `sources/desktop/libkscreen/backends/kwayland/waylandoutputmanagement.cpp`
- Purpose: Wraps `kde_output_management_v2` and `kde_output_configuration_v2` apply lifecycle.
- Important symbols/configuration: `WaylandOutputManagement::createConfiguration()`; config signals `applied`, `failed`, and failure reason capture.
- Dependencies: Qt Wayland client extension framework, generated management/config protocol classes.
- Integration role: Factory and event conduit for compositor-side atomic output apply.
- Risks: Destroys protocol object on inactive transition; callers must handle null configs and async teardown safely.
- Study notes: Thin wrapper by design; policy/control logic is intentionally in `WaylandConfig`.

### `sources/desktop/libkscreen/backends/kwayland/waylandoutputmanagement.h`
- Purpose: Declares management/config wrapper classes for apply operations.
- Important symbols/configuration: `WaylandOutputConfiguration` signals and overridden protocol callbacks; `WaylandOutputManagement` extension template.
- Dependencies: `qwayland-kde-output-management-v2.h`, Qt object system.
- Integration role: API boundary used by `WaylandConfig` and `WaylandOutputDevice::setWlConfig`.
- Risks: Error string is mutable state set by callback ordering; assumes failure reason arrives before `failed`.
- Study notes: Keep callback order assumptions in mind when debugging empty failure messages.

### `sources/desktop/libkscreen/backends/kwayland/waylandscreen.cpp`
- Purpose: Computes aggregate virtual screen geometry and maps it to `KScreen::Screen`.
- Important symbols/configuration: `setOutputs()` unions enabled output rects with scale-adjusted size; `updateKScreenScreen()` sets min/max/current sizes and max active output count.
- Dependencies: `WaylandOutputDevice`, KScreen `Screen`, Qt geometry types.
- Integration role: Provides screen-level state derived from output-level devices.
- Risks: Geometry uses `pixelSize()/scale()` with integer `QSize` math; fractional scaling can introduce rounding/truncation drift.
- Study notes: Max size hardcoded to `64000x64000`, likely policy inherited from broader KScreen constraints.

### `sources/desktop/libkscreen/backends/kwayland/waylandscreen.h`
- Purpose: Declares lightweight screen aggregator.
- Important symbols/configuration: `m_size`, `m_outputCount`; conversion/update methods.
- Dependencies: KScreen smart-pointer types, Qt object and size types.
- Integration role: Internal helper owned by `WaylandConfig`.
- Risks: Minimal; correctness tied to caller keeping outputs list current.
- Study notes: Separation keeps screen math isolated from protocol event handling.

