# Research: sources/desktop/powerdevil/daemon/dbus/org.freedesktop.UPower.KbdBacklight.xml.license

Source group: `group-013222-080b64d8d47c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/powerdevil/daemon/dbus/net.hadess.PowerProfiles.xml.license`
- **Purpose:** License metadata for the `net.hadess.PowerProfiles` DBus XML.
- **Important symbols/config:** `SPDX-FileCopyrightText` (Bastien Nocera, 2020), `SPDX-License-Identifier: GPL-3.0-or-later`.
- **Dependencies:** SPDX tooling, packaging/compliance scanners.
- **Integration role:** Ensures redistribution/legal attribution for copied or vendored interface definitions.
- **Risks:** License mismatch if corresponding XML is treated as a different license class.
- **Study notes:** Track this as GPL-licensed interface metadata (unlike several CC0 UPower specs nearby).

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.freedesktop.PowerManagement.Inhibit.xml`
- **Purpose:** Legacy freedesktop inhibition API for preventing sleep/idle actions.
- **Important symbols/config:** `Inhibit(application, reason) -> cookie`, `UnInhibit(cookie)`, `HasInhibit()`, signal `HasInhibitChanged(bool)`.
- **Dependencies:** DBus introspection (`org.freedesktop` conventions), cookie lifecycle handling in daemon.
- **Integration role:** Compatibility bridge for apps using older inhibition interface.
- **Risks:** Cookie leaks (client crash/no `UnInhibit`), ambiguous inhibition scope (single boolean `HasInhibit`).
- **Study notes:** Compare behavior with KDE PolicyAgent inhibition flags (`active/allowed`) for modern policy depth.

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.freedesktop.PowerManagement.xml`
- **Purpose:** Legacy power management control surface (suspend/hibernate capability + state signals).
- **Important symbols/config:** Methods `Suspend`, `Hibernate`, `Can*`, `GetPowerSaveStatus`; signals `Can*Changed`, `PowerSaveStatusChanged`.
- **Dependencies:** Underlying suspend/hibernate backend and capability detection.
- **Integration role:** Exposes standardized freedesktop API expected by older desktop clients.
- **Risks:** Capability drift if backend support changes but signals/caches lag.
- **Study notes:** `CanHybridSuspend` and `CanSuspendThenHibernate` indicate support for richer sleep modes beyond basic suspend/hibernate.

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.freedesktop.ScreenSaver.xml`
- **Purpose:** Screen saver/session-idle control API (lock, activity simulation, idle inhibition/throttling).
- **Important symbols/config:** `Lock`, `SimulateUserActivity`, `GetActive`, `GetActiveTime`, `GetSessionIdleTime`, `SetActive`, `Inhibit/UnInhibit`, `Throttle/UnThrottle`, signal `ActiveChanged`.
- **Dependencies:** Session idle tracking, lock screen integration, inhibition bookkeeping.
- **Integration role:** Cross-desktop compatibility endpoint for apps preventing lock/dim during playback/presentation.
- **Risks:** Method signature oddity in `SetActive` (`out` bool before `in` bool) may cause client confusion/codegen quirks.
- **Study notes:** Distinguish `Inhibit` vs `Throttle` semantics in implementation; both use cookie-based release.

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.freedesktop.UPower.Device.xml`
- **Purpose:** Full per-device power telemetry/metadata contract (battery, AC, UPS, peripherals).
- **Important symbols/config:**  
  - Method: `Refresh` (debug-mode oriented).  
  - Core properties: identity (`NativePath`, `Vendor`, `Model`, `Serial`), classification (`Type`, `PowerSupply`), live metrics (`Energy*`, `EnergyRate`, `Voltage`, `Percentage`, `TimeToEmpty/Full`, `Temperature`), state (`State`, `WarningLevel`, `BatteryLevel`, `IsPresent`, `IsRechargeable`), UI hint (`IconName`), extras (`ChargeCycles`, `Luminosity`).  
  - Rich enum mappings for `Type`, `State`, `Technology`, `WarningLevel`, `BatteryLevel`.
- **Dependencies:** UPower daemon schema, DBus properties interface, Linux power data (sysfs/driver), desktop UI consumers.
- **Integration role:** Primary data source for battery and power device status in PowerDevil and related components.
- **Risks:**  
  - Many properties are conditionally valid by `Type`; clients can misread unset/zero values.  
  - Coarse `BatteryLevel` can diverge from `Percentage`; UI needs fallback logic.  
  - Commented-out history/statistics methods suggest version differences across deployments.
- **Study notes:** Treat `0`/empty as “not set” unless documented otherwise; always gate battery-only fields by `Type == Battery`.

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.freedesktop.UPower.Device.xml.license`
- **Purpose:** License metadata for UPower device interface definition.
- **Important symbols/config:** Copyright (David Zeuthen, Richard Hughes), `SPDX-License-Identifier: CC0-1.0`.
- **Dependencies:** SPDX/license audit tooling.
- **Integration role:** Confirms permissive/public-domain style status for the interface spec text.
- **Risks:** Mixing CC0 interface text with GPL implementation code requires clear boundary in notices.
- **Study notes:** Keep attribution records even when license is CC0.

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.freedesktop.UPower.KbdBacklight.xml`
- **Purpose:** UPower keyboard backlight control API.
- **Important symbols/config:** `GetMaxBrightness`, `GetBrightness`, `SetBrightness(value)`, signals `BrightnessChanged(value)` and `BrightnessChangedWithSource(value, source)`.
- **Dependencies:** UPower daemon, hardware backlight support, DBus clients.
- **Integration role:** Shared interface for keyboard illumination control and telemetry.
- **Risks:** Source attribution string is limited (`external`/`internal`); clients may assume exhaustive source taxonomy.
- **Study notes:** Prefer `BrightnessChangedWithSource` when available to distinguish user-requested vs hardware-triggered changes.

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.freedesktop.UPower.KbdBacklight.xml.license`
- **Purpose:** License metadata for keyboard backlight DBus spec.
- **Important symbols/config:** `SPDX-License-Identifier: CC0-1.0`, same core authors as UPower specs.
- **Dependencies:** Compliance automation.
- **Integration role:** Legal metadata for shipped introspection XML.
- **Risks:** None technical; only compliance if detached from paired XML.
- **Study notes:** Consistent with UPower interface licensing pattern.

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.freedesktop.UPower.xml`
- **Purpose:** Root UPower service API for device enumeration, display device abstraction, system-level power state.
- **Important symbols/config:**  
  - Methods: `EnumerateDevices`, `GetDisplayDevice`, `GetCriticalAction`.  
  - Signals: `DeviceAdded`, `DeviceRemoved`.  
  - Properties: `DaemonVersion`, `OnBattery`, `LidIsClosed`, `LidIsPresent`.
- **Dependencies:** System bus service `org.freedesktop.UPower`, child `org.freedesktop.UPower.Device` objects.
- **Integration role:** Entry point used by PowerDevil to discover devices and global power conditions.
- **Risks:** DisplayDevice is synthetic/composite; clients may incorrectly treat it like a physical device.
- **Study notes:** `GetCriticalAction` exposes policy outcome (`HybridSleep`/`Hibernate`/`PowerOff`) useful for low-power UX warnings.

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.freedesktop.UPower.xml.license`
- **Purpose:** License metadata for root UPower interface definition.
- **Important symbols/config:** Copyright Zeuthen/Hughes, `CC0-1.0`.
- **Dependencies:** SPDX consumers.
- **Integration role:** Documents permissive licensing of protocol description.
- **Risks:** Administrative only.
- **Study notes:** Same licensing family as other UPower XML files in this set.

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.kde.PowerManagement.xml`
- **Purpose:** Minimal callback contract for scheduled wake events.
- **Important symbols/config:** Method `wakeupCallback(int cookie)`.
- **Dependencies:** Invoked by PowerDevil wake scheduling flow (`scheduleWakeup` in Solid.PowerManagement API).
- **Integration role:** Target interface clients must implement to receive wakeup notifications.
- **Risks:** Cookie correlation is caller-managed; stale/missing cookie handling required client-side.
- **Study notes:** This is a helper interface, not a full control API.

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.kde.ScreenBrightness.Display.xml`
- **Purpose:** Per-display brightness object API under KDE namespace.
- **Important symbols/config:** Properties `Label`, `IsInternal`, `MaxBrightness`, `Brightness`; methods `SetBrightness(brightness, flags)` and `SetBrightnessWithContext(..., source_client_context)`. Flag `0x1` = suppress indicator.
- **Dependencies:** Parent `org.kde.ScreenBrightness` service, display backend(s), DBus child object paths.
- **Integration role:** Fine-grained brightness control for each display device.
- **Risks:** Reported `Brightness` may lag/approximate actual external display brightness (explicitly documented).
- **Study notes:** Context passthrough is designed for observability/audit through parent `BrightnessChanged`.

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.kde.ScreenBrightness.xml`
- **Purpose:** Global KDE screen brightness orchestration API across multiple displays.
- **Important symbols/config:**  
  - Property: `DisplaysDBusNames`.  
  - Discovery signals: `DisplayAdded`, `DisplayRemoved`.  
  - Adjustment methods: ratio-based and step-based variants, each with optional context and flags (`SuppressIndicator`).  
  - Telemetry signals: `BrightnessChanged(display, value, source_client_name, source_client_context)`, `BrightnessRangeChanged`.
  - Step actions enum-like values: 0/1/2/3 for increase/decrease regular/small.
- **Dependencies:** Child `org.kde.ScreenBrightness.Display` objects, display stack, DBus clients (OSD, hotkey handlers).
- **Integration role:** Main high-level API for user-initiated and programmatic brightness changes.
- **Risks:**  
  - Predetermined display set for global adjust methods may be policy-dependent and opaque to clients.  
  - Signal value may not match physical brightness for some hardware.
- **Study notes:** Use context-bearing methods to preserve intent through async signal pipeline.

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.kde.Solid.PowerManagement.PolicyAgent.xml`
- **Purpose:** KDE inhibition policy API with richer state than legacy freedesktop inhibit interface.
- **Important symbols/config:**  
  - Properties: `RequestedInhibitions`, `ActiveInhibitions` of type `a(ssssu)` (`what/who/why/mode/flags`).  
  - Methods: `AddInhibition`, `ReleaseInhibition`, `HasInhibition`, `SetInhibitionAllowed`.  
  - Flags: `0x1 Active`, `0x2 Allowed`.  
  - Deprecated compatibility: `ListInhibitions`, `InhibitionsChanged`.
- **Dependencies:** Policy layer, likely login1 inhibitor model semantics, QtDBus custom type annotations.
- **Integration role:** Central authority deciding which app inhibitions are active vs suppressed.
- **Risks:** Persisted allow/deny decisions can create surprising future behavior for same `who+why`.
- **Study notes:** `Requested` vs `Active` split is critical for debugging “why wasn’t my inhibit honored?”.

### FILE: `sources/desktop/powerdevil/daemon/dbus/org.kde.Solid.PowerManagement.xml`
- **Purpose:** Primary KDE PowerDevil control/status API (profiles, battery timing, lid, wake scheduling, capabilities).
- **Important symbols/config:**  
  - State/control methods: `refreshStatus`, `reparseConfiguration`, `loadProfile`, `currentProfile`, `backendCapabilities`, `isActionSupported`.  
  - Battery/lid: `batteryRemainingTime`, `smoothedBatteryRemainingTime`, `isLidClosed`, `isLidPresent`, conservation + charge thresholds.  
  - Wake APIs: `scheduleWakeup(service, path, timestamp) -> cookie`, `wakeup`, `clearWakeup(cookie)`.  
  - Signals mirror major state changes (`profileChanged`, `batteryRemainingTimeChanged`, `supportedActionsChanged`, etc.).
- **Dependencies:** PowerDevil core backend, platform wake timer support (Linux `timerfd` note), DBus callback interface `org.kde.PowerManagement`.
- **Integration role:** Canonical KDE-facing interface that unifies policy, hardware state, and control operations.
- **Risks:**  
  - Wake scheduling is platform-conditional and time-sensitive (invalid past timestamps, unsupported backend).  
  - Mixed integer sizes (`u`, `i`, `t`) require careful client bindings.
- **Study notes:** Comments document error names and callback contract; treat those comments as part of API behavior expectations even if not formal annotations.

