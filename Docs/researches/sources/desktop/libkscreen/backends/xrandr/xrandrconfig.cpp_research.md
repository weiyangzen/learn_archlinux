# Research: sources/desktop/libkscreen/backends/xrandr/xrandrconfig.cpp

Source group: `group-011472-cd1be08ffdb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/libkscreen/backends/xrandr/CMakeLists.txt`
- **Purpose:** Builds the XRandR backend as a loadable KScreen plugin module (`KSC_XRandR`).
- **Key config:** `MODULE` library, no `lib` prefix, output to `bin/kf6/kscreen`, installs to `${KDE_INSTALL_PLUGINDIR}/kf6/kscreen/`.
- **Dependencies:** `Qt::Core`, `Qt::Gui`, `Qt::GuiPrivate` (explicitly for `QX11Info`), `${XCB_LIBRARIES}`, `KF6::Screen`.
- **Integration role:** Wires backend source set (`xrandr*` plus shared `xcbwrapper/xcbeventlistener/utils`) into KDE plugin discovery path.
- **Risks/study notes:** Reliance on `Qt::GuiPrivate` is ABI-fragile; plugin load path/version coupling (`kf6`) must match runtime loader expectations.

### FILE: `sources/desktop/libkscreen/backends/xrandr/xrandr.cpp`
- **Purpose:** Main `XRandR` backend implementation (`AbstractBackend`) handling init, event-driven state updates, config retrieval/apply, EDID/property access.
- **Important symbols:** Static globals (`s_internalConfig`, `s_screen`, `s_rootWindow`, RANDR event/error bases), `m_configChangeCompressor` (`QTimer` 500ms), `s_has_1_3` + `s_xorgCacheInitialized` fast-path logic.
- **Dependencies:** `xrandrconfig`, `xrandrscreen`, `XCBEventListener`, `XCB` wrapper, `QX11Info` private API, XCB RANDR calls.
- **Integration role:** Entry point used by plugin metadata; translates RANDR notifications (`outputChanged`, `crtcChanged`, `screenChanged`) into delayed `configChanged(config())`.
- **Risks:** `hasProperty()` dereferences `prop_reply` without null-check; static shared state implies lifecycle/thread-safety constraints across backend instances; raw `new`/manual free patterns are error-prone.
- **Study notes:** Review `screenResources()` cache-init hack assumptions; verify whether multiple backend instances are possible in process.

### FILE: `sources/desktop/libkscreen/backends/xrandr/xrandr.h`
- **Purpose:** Declares backend API surface and static utility accessors for RANDR/XCB state.
- **Important symbols:** `Q_PLUGIN_METADATA(IID "org.kf6.kscreen.backends.xrandr")`, overrides (`config`, `setConfig`, `edid`, `isValid`), static helpers (`outputEdid`, `screenResources`, `hasProperty`).
- **Dependencies:** `abstractbackend.h`, Qt meta-object system, XCB RANDR types.
- **Integration role:** Contract between plugin loader/KScreen core and XRandR backend internals.
- **Risks/study notes:** Static mutable members centralize global backend state; good target for race/lifetime audit if backend ever used off main thread.

### FILE: `sources/desktop/libkscreen/backends/xrandr/xrandrconfig.cpp`
- **Purpose:** Maintains internal model of CRTCs/outputs/screen and applies `KScreen::Config` to live RANDR state.
- **Important symbols:** `applyKScreenConfig()` orchestration (`toDisable/toChange/toEnable`, `prioritiesChange`, `intermediateScreenSize`, `XCB::GrabServer`), `sendConfig`, `setScreenSize`, debug helpers.
- **Dependencies:** `xrandr`, `xrandrmode`, `xrandrscreen`, `xcbwrapper`, KScreen `Config/Output/Mode/Screen/Edid`.
- **Integration role:** Core reconciliation engine from abstract KScreen config to ordered RANDR operations.
- **Risks:** `setScreenSize()` computes DPI from `height_in_millimeters` (possible divide-by-zero); many “best-effort” returns with partial state mutation; assumes xcb replies are valid in several places.
- **Study notes:** Operation ordering (disable -> intermediate size -> change -> enable -> final size) is critical; preserve if refactoring.

### FILE: `sources/desktop/libkscreen/backends/xrandr/xrandrconfig.h`
- **Purpose:** Declares XRandR config manager and private apply helpers.
- **Important symbols:** Public model access (`outputs/crtcs/screen`), mutators (`addNewOutput`, `addNewCrtc`, `removeOutput`), conversion/apply methods.
- **Dependencies:** `xrandrcrtc.h`, `xrandroutput.h`, QObject.
- **Integration role:** Internal state hub used by backend (`XRandR`) and per-entity wrappers (`XRandROutput`, `XRandRCrtc`).
- **Risks/study notes:** Header documents known bug-hunt path (`currentMode is null`) indicating historical instability area in mode tracking.

### FILE: `sources/desktop/libkscreen/backends/xrandr/xrandrcrtc.cpp`
- **Purpose:** Wraps one RANDR CRTC and tracks mode/geometry/rotation/output attachments plus timestamps.
- **Important symbols:** `update()` from `XCB::CRTCInfo`, `connectOutput`, `disconectOutput` (typo in name), `updateTimestamp` vs `updateConfigTimestamp`, `isChangedFromOutside`.
- **Dependencies:** `xrandr`, `xrandrconfig`, `xcbwrapper`.
- **Integration role:** Used by outputs/config applier to select free CRTCs and detect external hotplug/reconfiguration races.
- **Risks:** No explicit null checks around `CRTCInfo` reply in `update()` path; timestamp logic depends on monotonic server timestamps.
- **Study notes:** Outside-change detection feeds `followPreferredMode` behavior downstream in output conversion.

### FILE: `sources/desktop/libkscreen/backends/xrandr/xrandrcrtc.h`
- **Purpose:** CRTC wrapper interface and storage layout.
- **Important symbols:** `Map` typedef, `isFree()`, dual `update(...)` overloads, timestamp APIs.
- **Dependencies:** Qt containers/geometry, XCB RANDR types.
- **Integration role:** Shared type for `XRandRConfig` and `XRandROutput` relationship management.
- **Risks/study notes:** Method signature typo mismatch risk is low now (decl/def both `disconectOutput`) but hurts discoverability/maintenance.

### FILE: `sources/desktop/libkscreen/backends/xrandr/xrandrmode.cpp`
- **Purpose:** Represents a display mode and converts to `KScreen::Mode`.
- **Important symbols:** Refresh-rate computation from `dot_clock / (htotal*vtotal)` with double-scan/interlace adjustments.
- **Dependencies:** `xrandroutput`, KScreen `Mode`.
- **Integration role:** Per-output mode map source for `toKScreenOutput()`.
- **Risks:** `m_name` is never populated (`FIXME XCB`), so exported mode names may be empty; no guard against zero divisors in refresh math.
- **Study notes:** If user-facing mode labels matter, mode-name extraction is an obvious improvement point.

### FILE: `sources/desktop/libkscreen/backends/xrandr/xrandrmode.h`
- **Purpose:** Mode wrapper declaration.
- **Important symbols:** `Map`, getters, `toKScreenMode()`.
- **Dependencies:** Qt core types, XCB RANDR, local `types.h`.
- **Integration role:** Lightweight bridge object used in output mode lists.
- **Risks/study notes:** Minimal class; correctness depends mostly on constructor parsing logic in `.cpp`.

### FILE: `sources/desktop/libkscreen/backends/xrandr/xrandroutput.cpp`
- **Purpose:** Wraps one RANDR output: connection/enabled state, modes, EDID, rotation/position, priority, logical scaling transform.
- **Important symbols:** `update()` state machine for connect/disconnect/CRTC reassignment, `_KDE_SCREEN_INDEX` property read/write, `setAsPrimary`, `updateLogicalSize` using RANDR CRTC transform.
- **Dependencies:** `xrandr`, `xrandrconfig`, `utils`, KScreen `Output/Mode`, XCB RANDR + RENDER.
- **Integration role:** Central per-display adapter between RANDR objects and `KScreen::Output`.
- **Risks:** `currentTransform()` returns early on error without freeing `error` (leak) and doesn’t null-check `reply` before dereference; priority/property semantics rely on atom availability; mode list rebuild on hotplug may race with concurrent updates.
- **Study notes:** `followPreferredMode` behavior ties to CRTC “changed from outside”; useful for understanding dynamic resize behavior (e.g., QXL).

### FILE: `sources/desktop/libkscreen/backends/xrandr/xrandroutput.h`
- **Purpose:** Declares output wrapper API and state fields.
- **Important symbols:** `Priority` type + `PRIORITY_FORMAT`, `updateLogicalSize`, `toKScreenOutput`, property helpers.
- **Dependencies:** `xrandrmode.h`, `xcbwrapper.h`, KScreen `output.h`.
- **Integration role:** Interface consumed by `XRandRConfig` when applying or exporting config.
- **Risks/study notes:** Declares `disabled()`/`disconnected()` but snippet shows no implementation here; verify if dead declarations or implemented elsewhere.

### FILE: `sources/desktop/libkscreen/backends/xrandr/xrandrscreen.cpp`
- **Purpose:** Wraps screen-level size constraints/current size and converts to `KScreen::Screen`.
- **Important symbols:** ctor initializes min/max from `XCB::ScreenSize`, `update()` from current X11 screen, `toKScreenScreen()` sets `maxActiveOutputsCount` from `num_crtcs`.
- **Dependencies:** `xrandr`, `xrandrconfig`, `xcbwrapper`, `QX11Info`, KScreen `Screen`.
- **Integration role:** Supplies global screen bounds/capacity to full `KScreen::Config`.
- **Risks:** Assumes `screenResources` reply validity before dereferencing; screen ID tied to `QX11Info::appScreen()`.
- **Study notes:** `update(const QSize&)` trusts caller and does not re-query server, so cache consistency depends on apply flow correctness.

### FILE: `sources/desktop/libkscreen/backends/xrandr/xrandrscreen.h`
- **Purpose:** Screen wrapper declaration.
- **Important symbols:** `toKScreenScreen`, `updateKScreenScreen`, `update` overloads, stored min/max/current size and ID.
- **Dependencies:** `types.h`, QObject, QSize.
- **Integration role:** Lightweight object owned by `XRandRConfig` and embedded in exported config snapshots.
- **Risks/study notes:** Mutable cache object; any missed update path can leak stale screen size into emitted configs.

