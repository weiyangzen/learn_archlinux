# Research: sources/desktop/powerdevil/daemon/controllers/keyboardbrightnesscontroller.cpp

Source group: `group-013221-bb9f0cd214f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/daemon/controllers/backlight_helper_actions.actions`
- **Purpose:** KAuth policy/action manifest for privileged backlight helper operations.
- **Important symbols/config:**
  - Domain section (`Name=KDE`, `Icon=kde`).
  - Actions:  
    `org.kde.powerdevil.backlighthelper.brightnessmax`,  
    `org.kde.powerdevil.backlighthelper.brightness`,  
    `org.kde.powerdevil.backlighthelper.setbrightness`,  
    `org.kde.powerdevil.backlighthelper.syspath`.
  - `Policy=yes` on all; `PolicyInactive=yes` on read/syspath actions (not on `setbrightness`).
- **Dependencies:** KAuth helper ID/action IDs must match controller/helper code.
- **Integration role:** Authorization surface used by `BacklightDetector`/`BacklightBrightness` via KAuth `Action`.
- **Risks:** ID mismatch breaks runtime helper calls; policy choices affect whether inactive sessions can query brightness metadata.
- **Study notes:** Localization is extensive; functional behavior is in policy keys, not translated strings.

## FILE: `sources/desktop/powerdevil/daemon/controllers/backlightbrightness.cpp`
- **Purpose:** Internal backlight detector + runtime brightness object for built-in panel backlight control.
- **Important symbols/config:**
  - `HELPER_ID = "org.kde.powerdevil.backlighthelper"`.
  - `BacklightDetector::detect()` runs chained KAuth jobs: `brightness` -> `brightnessmax` -> (`syspath` except FreeBSD).
  - `BacklightBrightness` tracks `m_observedBrightness`, `m_requestedBrightness`, `m_executedBrightness`.
  - Animation gating via `m_brightnessAnimationThreshold=100`, duration `250ms`.
  - External change detection through udev + expected min/max boundaries.
- **Dependencies:** Qt signals/jobs, KAuth, `UdevQt::Client` (Linux path), `DisplayBrightness` interface.
- **Integration role:** Provides one internal display candidate to `ScreenBrightnessController`.
- **Risks:** Async state machine complexity (queued requests while KAuth job active); udev event interpretation can misclassify expected vs external changes if timing drifts.
- **Study notes:** FreeBSD branch intentionally skips `syspath` and still reports supported if `maxBrightness > 0`.

## FILE: `sources/desktop/powerdevil/daemon/controllers/backlightbrightness.h`
- **Purpose:** Declarations for internal backlight detector and concrete brightness implementation.
- **Important symbols/config:**
  - `BacklightDetector` owns single `std::unique_ptr<BacklightBrightness>`.
  - `BacklightBrightness` constructor private/friend to detector.
  - Slot `onDeviceChanged(const UdevQt::Device&)`.
  - Internal animation and expectation members (`m_expectedMinBrightness`, `m_expectedMaxBrightness`).
- **Dependencies:** `displaybrightness.h`, forward-declared `UdevQt::Device`.
- **Integration role:** Contract between detector-level discovery and display-level operations.
- **Risks:** Single-display assumption is explicit; not suitable for multi-internal-backlight environments without redesign.
- **Study notes:** `isSupported()` is private guard used before write operations.

## FILE: `sources/desktop/powerdevil/daemon/controllers/backlighthelper_freebsd.cpp`
- **Purpose:** FreeBSD KAuth helper backend for reading/setting backlight via `backlight(8)` and/or ACPI sysctl.
- **Important symbols/config:**
  - `BACKLIGHT_PATH="/dev/backlight/"`, fallback max `100`.
  - Initialization preference: `initUsingFreeBSDBacklight()` then `initUsingSysctl()`.
  - `brightness`, `brightnessmax`, `setbrightness`, `syspath` KAuth slots.
  - Animation via `QVariantAnimation`; nearest-level rounding for sysctl levels.
- **Dependencies:** KAuth helper runtime, `QProcess`, FreeBSD `sysctlbyname`, ACPI video sysctls.
- **Integration role:** OS-specific privileged executor invoked by `BacklightBrightness` KAuth actions.
- **Risks:** Heavy reliance on external command and sysctl availability; `syspath()` always returns error (expected, matched by FreeBSD detector path in caller).
- **Study notes:** Multi-device writes scale brightness relative to first device max, with overflow-safe 64-bit intermediate math.

## FILE: `sources/desktop/powerdevil/daemon/controllers/backlighthelper_freebsd.h`
- **Purpose:** Interface/class definition for FreeBSD backlight KAuth helper.
- **Important symbols/config:** Public KAuth slots mirror action IDs; internal dual backend methods (`initUsingSysctl`, `initUsingFreeBSDBacklight`).
- **Dependencies:** Qt object/animation, KAuth headers/macros.
- **Integration role:** Header contract for FreeBSD helper binary.
- **Risks:** `m_isSupported` gating means partial init failures disable all operations.
- **Study notes:** Stores both discrete sysctl levels and device list for alternate write path.

## FILE: `sources/desktop/powerdevil/daemon/controllers/backlighthelper_linux.cpp`
- **Purpose:** Linux KAuth helper backend for `/sys/class/backlight` and LED-style backlight interfaces.
- **Important symbols/config:**
  - `BACKLIGHT_SYSFS_PATH`, `LED_SYSFS_PATH`.
  - Device selection preference: LED `*lcd*/*wled*` first; else backlight types priority firmware > platform > raw-enabled > raw-all.
  - KAuth slots for brightness read/write/max/syspath.
  - Animation optional via `animationDuration`.
- **Dependencies:** Qt file/dir I/O, KAuth, Linux sysfs.
- **Integration role:** Privileged writer/reader backing `BacklightDetector` and `BacklightBrightness`.
- **Risks:** Write failures in per-device loop are not aggregated (function returns true after loop); possible silent partial apply.  
  Also `brightnessmax()` has `return -1;` in an `ActionReply` function path, which is suspicious and worth verifying.
- **Study notes:** Uses scaled writes for multi-device consistency with overflow-safe intermediate.

## FILE: `sources/desktop/powerdevil/daemon/controllers/backlighthelper_linux.h`
- **Purpose:** Declarations for Linux backlight helper class.
- **Important symbols/config:** `initUsingBacklightType()` and `getBacklightTypeDevices()` encode device discovery policy.
- **Dependencies:** Qt, KAuth.
- **Integration role:** API surface for Linux helper implementation.
- **Risks:** Contains unused sysctl-related members (`m_sysctlDevice`, `m_sysctlBrightnessLevels`) in Linux variant, potential maintenance confusion.
- **Study notes:** `m_devices` holds `(path,max)` pairs used for scaling.

## FILE: `sources/desktop/powerdevil/daemon/controllers/batterycontroller.cpp`
- **Purpose:** Tracks AC state and battery remaining-time estimates from UPower over DBus.
- **Important symbols/config:**
  - DBus constants for UPower service/path/interfaces.
  - Uses display device when available (`GetDisplayDevice`), else enumerates all devices.
  - Workaround for UPower issue 252 by deriving sign from `State` and `abs(energyRate)`.
  - `setBatteryRate()` computes raw + EMA-smoothed remaining time.
- **Dependencies:** Qt DBus, generated `OrgFreedesktopUPowerInterface`, `UPowerDevice`.
- **Integration role:** Core power status feed (plugged/unplugged + time estimates) for daemon policies/UI.
- **Risks:** Early return when display device not present can leave stale totals unless later updates fix it; smoothing depends on update timestamps quality.
- **Study notes:** EMA weight scales with elapsed time (`0.005 * min(60, dt)`), not fixed per-sample.

## FILE: `sources/desktop/powerdevil/daemon/controllers/batterycontroller.h`
- **Purpose:** Public API/signals for battery and AC adapter state controller.
- **Important symbols/config:** `AcAdapterState` enum; signals for AC changes and raw/smoothed remaining time.
- **Dependencies:** `upower_interface.h`, `upowerdevice.h`, Qt object/DBus types.
- **Integration role:** Stable controller contract used by other daemon components.
- **Risks:** Mixed single-display-device and multi-device code paths complicate assumptions in consumers.
- **Study notes:** `updateAcAdapterState()` is explicit refresh hook for post-suspend drift scenarios.

## FILE: `sources/desktop/powerdevil/daemon/controllers/ddcutildetector.cpp`
- **Purpose:** Detects/manages external DDC/CI-capable displays via libddcutil, including hotplug callbacks.
- **Important symbols/config:**
  - `DDCutilPrivateSingleton` centralizes global ddcutil state.
  - Environment kill switch: `POWERDEVIL_NO_DDCUTIL`.
  - Optional callback-based redetect/remove flows for ddcutil >= 2.1.
  - Maintains `m_displays` and `m_pendingDisplays` (retrying init).
- **Dependencies:** `WITH_DDCUTIL`, ddcutil C API, Qt mutex/signals, `DDCutilDisplay`.
- **Integration role:** One of three detector backends consumed by `ScreenBrightnessController`.
- **Risks:** Global singleton and callback threading add concurrency sensitivity; repeated detect/redetect lifecycles can be fragile.
- **Study notes:** Unsupported displays are not dropped immediately; they can retry initialization with backoff.

## FILE: `sources/desktop/powerdevil/daemon/controllers/ddcutildetector.h`
- **Purpose:** Detector class declaration for DDCutil-backed displays.
- **Important symbols/config:** Inherits `DisplayBrightnessDetector`, exposes `detect()` and `displays()`.
- **Dependencies:** `displaybrightness.h`.
- **Integration role:** Adapter layer inserted into unified brightness detector list.
- **Risks:** No public knobs for retry policy; behavior controlled internally by singleton.
- **Study notes:** Destructor exists mainly for completeness; heavy lifecycle is in singleton.

## FILE: `sources/desktop/powerdevil/daemon/controllers/ddcutildisplay.cpp`
- **Purpose:** Per-monitor DDC/CI brightness control with async worker thread and retry logic.
- **Important symbols/config:**
  - VCP brightness code `0x10`.
  - Delayed apply (`1s`) and retry intervals `{1s,2s,3s}`.
  - `init()` staged: display info -> open/read VCP -> worker/timer wiring.
  - `generatePathId`: `i2c:<bus>` or `usb:<devno>`.
- **Dependencies:** ddcutil API, Qt timer/thread/mutex, `DisplayBrightness`.
- **Integration role:** Concrete external display implementation used by `DDCutilDetector`.
- **Risks:** `setBrightness()` ignores `allowAnimations`; long 1s delay may feel laggy; failure disables brightness support for that display.
- **Study notes:** Protects global ddcutil handle operations with shared mutex to avoid cross-display contention.

## FILE: `sources/desktop/powerdevil/daemon/controllers/ddcutildisplay.h`
- **Purpose:** Class definitions for `DDCutilDisplay` and worker that executes DDC writes.
- **Important symbols/config:** Conditional ddcutil types/macros (`DDCUTIL_VERSION`), signals for retry/init/support changes.
- **Dependencies:** Qt core/threading; optional ddcutil headers; `displaybrightness.h`.
- **Integration role:** Interface and lifecycle state storage for DDC display objects.
- **Risks:** Raw pointers (`BrightnessWorker*`, `QTimer*`, mutex pointer) require lifecycle discipline.
- **Study notes:** `edidData()` override enables downstream display matching/filtering.

## FILE: `sources/desktop/powerdevil/daemon/controllers/displaybrightness.cpp`
- **Purpose:** Base-class default implementations for generic display brightness abstractions.
- **Important symbols/config:** Defaults: `isInternal=false`, `edidData=nullopt`, `usesDdcCi=false`, no dimming multiplier support.
- **Dependencies:** `displaybrightness.h`, Qt object model.
- **Integration role:** Shared fallback behavior across detector/display backends.
- **Risks:** Silent no-op `setDimmingMultiplier` can hide misuse if subclass forgets to override while claiming support.
- **Study notes:** Keeps interface extension-friendly while preserving ABI semantics.

## FILE: `sources/desktop/powerdevil/daemon/controllers/displaybrightness.h`
- **Purpose:** Core abstraction for display brightness devices and detector backends.
- **Important symbols/config:**
  - `DisplayBrightness`: id/label/min/max/get/set, optional internal/EDID/DDC/dimming features.
  - Signal: `externalBrightnessChangeObserved`.
  - `DisplayBrightnessDetector`: `detect()`, `displays()`, signals `detectionFinished` and `displaysChanged`.
- **Dependencies:** Qt object system, `std::optional`.
- **Integration role:** Primary polymorphic contract used by `ScreenBrightnessController` and Wayland external interface.
- **Risks:** Comments describe expectations (e.g., detect before displays) but no hard enforcement.
- **Study notes:** `knownSafeMinBrightness()` explicitly separates “screen off” from low but visible brightness.

## FILE: `sources/desktop/powerdevil/daemon/controllers/displaymatch.h`
- **Purpose:** Data structures for matching/filtering displays across reconnects/reboots.
- **Important symbols/config:**
  - `DisplayMatch` fields: `maxBrightness`, `isInternal`, `edidData`; `isValid()`.
  - Ordered comparison implemented manually (FreeBSD CI note).
  - `DisplayFilter` include/exclude EDID prefix matching + optional internal filter.
- **Dependencies:** Qt `QByteArray`/`QList`, `std::optional`, tuple compare.
- **Integration role:** Used by `ScreenBrightnessController` for remembered dimming state and KScreen matching.
- **Risks:** EDID prefix matching can collide for incomplete/non-unique EDIDs; maxBrightness used as part of identity may vary across drivers.
- **Study notes:** Fluent filter API is designed for concise policy construction in callers.

## FILE: `sources/desktop/powerdevil/daemon/controllers/externalbrightnesscontrol.cpp`
- **Purpose:** Exposes brightness devices over KDE Wayland external brightness protocol.
- **Important symbols/config:**
  - Protocol version constant `s_version = 3`.
  - Controller keeps map `DisplayBrightness* -> ExternalBrightnessControl`.
  - Device object publishes internal flag, EDID (base64), max brightness, observed brightness (v2+), DDC usage (v3+).
  - Incoming `requested_brightness` calls `setBrightness(value, false)`.
- **Dependencies:** Qt Wayland client extension, generated `qwayland-kde-external-brightness-v1.h`, `DisplayBrightness`.
- **Integration role:** Bridge from daemon-managed displays to external Wayland clients.
- **Risks:** Pointer-keyed map assumes display pointer stability for object lifetime; protocol version mismatch may limit fields.
- **Study notes:** Non-active extension mode clears all protocol objects immediately.

## FILE: `sources/desktop/powerdevil/daemon/controllers/externalbrightnesscontrol.h`
- **Purpose:** Declarations for Wayland external brightness controller/device wrappers.
- **Important symbols/config:** `ExternalBrightnessController::setDisplays(...)`; device callback override for brightness requests.
- **Dependencies:** Qt Wayland extension templates, unordered_map, `DisplayBrightness`.
- **Integration role:** Public internal header for screen brightness orchestration.
- **Risks:** Ownership split between controller and protocol object wrappers can be sensitive during hotplug churn.
- **Study notes:** Controller inherits both extension template and protocol interface class.

## FILE: `sources/desktop/powerdevil/daemon/controllers/keyboardbrightnesscontroller.cpp`
- **Purpose:** Controls keyboard backlight via UPower DBus interface and reports logic/OSD updates.
- **Important symbols/config:**
  - Uses `OrgFreedesktopUPowerKbdBacklightInterface`.
  - Caches max/current brightness; supports step adjustment and toggle-on/off restore behavior.
  - Listens to `BrightnessChangedWithSource` and only shows OSD for `source=="internal"`.
- **Dependencies:** Qt DBus, `powerdevilkeyboardbrightnesslogic`, OSD widget.
- **Integration role:** Separate brightness path for keyboard illumination controls/hotkeys.
- **Risks:** Synchronous `GetMaxBrightness().waitForFinished()` in ctor can block; repeated direct `GetBrightness()` calls may incur DBus overhead.
- **Study notes:** Handles hardware-key race by detecting if current brightness diverged from cached before applying own step.

## FILE: `sources/desktop/powerdevil/daemon/controllers/keyboardbrightnesscontroller.h`
- **Purpose:** API for keyboard backlight control and brightness info signaling.
- **Important symbols/config:** Methods for read/write/steps, key press adjustment, toggle; signal `brightnessInfoChanged`.
- **Dependencies:** brightness logic types, UPower kbd-backlight interface header.
- **Integration role:** Interface consumed by daemon action handlers and UI OSD logic.
- **Risks:** `m_brightnessBeforeTogglingOff` must be managed carefully to avoid restoring stale/unexpected values.
- **Study notes:** `m_isSupported` gate is central for safe no-op behavior on unsupported systems.

## FILE: `sources/desktop/powerdevil/daemon/controllers/kwinbrightness.cpp`
- **Purpose:** Brightness detector/control via KWin/KScreen output brightness capability.
- **Important symbols/config:**
  - `KWinDisplayDetector` fetches config, monitors changes, rebuilds tracked outputs.
  - Batching via zero-interval timer + `SetConfigOperation` dedup (`m_setConfigOutOfDate`).
  - `KWinDisplayBrightness` brightness scale normalized to `0..10000`.
  - Supports dimming multiplier via `Output::setDimming`.
- **Dependencies:** KScreen config APIs/monitor, Qt timer/signals, i18n.
- **Integration role:** Preferred high-level detector in `ScreenBrightnessController` order.
- **Risks:** Output identity reuse by libkscreen requires label-based recreation heuristic; still may miss some identity changes.
- **Study notes:** Internal panel labeling intentionally overrides output name to “Built-in Screen”.

## FILE: `sources/desktop/powerdevil/daemon/controllers/kwinbrightness.h`
- **Purpose:** Declarations for KWin/KScreen detector and per-output display object.
- **Important symbols/config:** `scheduleSetConfig()`, `applyPendingBrightness()`, `setConfigOperationDone()`.
- **Dependencies:** KScreen types/operations, unordered_map, `displaybrightness.h`.
- **Integration role:** Defines high-level display backend with dimming multiplier support.
- **Risks:** Uses raw `KScreen::Output*` as map key while owning `OutputPtr`; assumes pointer identity stability within config lifecycle.
- **Study notes:** Constructor stores precomputed label to detect meaningful output replacement.

## FILE: `sources/desktop/powerdevil/daemon/controllers/lidcontroller.cpp`
- **Purpose:** Tracks laptop lid presence/closed state via UPower DBus property changes.
- **Important symbols/config:** UPower service/path/interface constants; listens to DBus `PropertiesChanged`.
- **Dependencies:** Qt DBus, `OrgFreedesktopUPowerInterface`.
- **Integration role:** Feeds lid events for suspend/power profile logic.
- **Risks:** If `LidIsPresent` changes dynamically, current code only updates closed state when initial `m_isLidPresent` is true.
- **Study notes:** Emits initial `lidClosedChanged` in constructor after reading initial state.

## FILE: `sources/desktop/powerdevil/daemon/controllers/lidcontroller.h`
- **Purpose:** API for lid state queries and change signal.
- **Important symbols/config:** `isLidClosed()`, `isLidPresent()`, signal `lidClosedChanged(bool)`.
- **Dependencies:** Qt object, UPower interface header.
- **Integration role:** Clean controller facade for lid-related consumers.
- **Risks:** Default false values before initialization can be ambiguous if queried too early.
- **Study notes:** Simple state container; logic is entirely event-driven.

## FILE: `sources/desktop/powerdevil/daemon/controllers/screenbrightnesscontroller.cpp`
- **Purpose:** Central orchestrator merging multiple brightness detectors, per-display state, dimming, and legacy API behavior.
- **Important symbols/config:**
  - Detector priority order: KWin -> Backlight -> DDCutil.
  - Display IDs prefixed (`kwin:`, `backlight:`, `ddc:`).
  - Maintains `DisplayInfo` with logic/range/dimming/tracking error/zombie flag.
  - Legacy compatibility: first supported detector drives legacy display list + bulk set behavior.
  - Dimming limits merged by minimum ratio; remembers state across reconnect via `DisplayMatch`.
- **Dependencies:** detectors, `DisplayFilter/DisplayMatch`, `PowerDevil::ScreenBrightnessLogic`, KScreen config monitor, Wayland external brightness controller.
- **Integration role:** Main brightness control API for daemon and clients, including signals for UI/policy.
- **Risks:** High state complexity (hotplug, replacement, remembered dimming, external changes) is prone to edge-case regressions; pointer/zombie handling is delicate.
- **Study notes:** External changes reset `dimmingRatio` to 1.0 and tracking error to avoid compounding drift.

## FILE: `sources/desktop/powerdevil/daemon/controllers/screenbrightnesscontroller.h`
- **Purpose:** Public multi-display brightness controller interface.
- **Important symbols/config:**
  - Full per-display API + legacy no-displayId API.
  - `IndicatorHint` propagated with signals.
  - Dimming API via named limits.
  - Signals for detection lifecycle, display add/remove, brightness changes.
- **Dependencies:** KScreen types, brightness abstractions, display matching/filtering, brightness logic.
- **Integration role:** Core contract used by daemon modules and external-facing integrations.
- **Risks:** API surface is broad; callers must handle changing display IDs and asynchronous topology updates.
- **Study notes:** `displayIds(const DisplayFilter&)` enables policy-scoped operations without exposing matching internals.

## FILE: `sources/desktop/powerdevil/daemon/controllers/suspendcontroller.cpp`
- **Purpose:** Suspend/hibernate capability facade + suspend/resume notifications + Linux wakeup-source attribution.
- **Important symbols/config:**
  - Tries `login1`, fallback `ConsoleKit2`.
  - Emits `aboutToSuspend`/`resumeFromSuspend` via `PrepareForSleep(bool)`.
  - Linux-only wakeup snapshot diff on `/sys/class/wakeup`.
  - Classifies wakeup sources using udev subsystem/driver heuristics.
- **Dependencies:** Qt DBus, `SessionManagement`, UdevQt client, Linux sysfs.
- **Integration role:** Power state transition controller for policy engines.
- **Risks:** Wakeup classification is heuristic and may miss/overclassify drivers; non-Linux paths lack wakeup-source detail.
- **Study notes:** Wakeup device list stores sysfs `device` paths of sources whose count increased.

## FILE: `sources/desktop/powerdevil/daemon/controllers/suspendcontroller.h`
- **Purpose:** Declarations for suspend controller and wakeup source API.
- **Important symbols/config:** `WakeupSource` flags enum + `Q_DECLARE_FLAGS`; suspend/hibernate capability methods.
- **Dependencies:** Qt DBus/QPointer, `sessionmanagement.h`, `udevqtclient.h`.
- **Integration role:** Type-safe interface for suspend actions and telemetry.
- **Risks:** `m_udevClient` availability depends on platform path; callers should tolerate unknown wakeup info.
- **Study notes:** Exposes both aggregate wakeup type flags and raw wakeup device list.

## FILE: `sources/desktop/powerdevil/daemon/controllers/udevqt.h`
- **Purpose:** Convenience umbrella header for UdevQt client/device APIs.
- **Important symbols/config:** Includes `udevqtclient.h` and `udevqtdevice.h`.
- **Dependencies:** Local UdevQt wrappers.
- **Integration role:** Simplifies includes where both client and device are needed.
- **Risks:** Minimal; mainly compile-time include coupling.
- **Study notes:** No logic; packaging-only file.

## FILE: `sources/desktop/powerdevil/daemon/controllers/udevqt_p.h`
- **Purpose:** Internal/private declarations for UdevQt implementation details and libudev interop.
- **Important symbols/config:**
  - `DevicePrivate`, `ClientPrivate`.
  - Monitor listening modes and helper `listFromListEntry`.
  - Includes libudev with `LIBUDEV_I_KNOW_THE_API_IS_SUBJECT_TO_CHANGE`.
- **Dependencies:** libudev C API, Qt socket notifier forward declarations.
- **Integration role:** Shared private layer backing `udevqtclient.cpp` and `udevqtdevice.cpp`.
- **Risks:** Private ABI not stable; direct libudev handling requires careful ref/unref ownership.
- **Study notes:** Property decoding helper handles escaped `\\` and `\xNN`.

## FILE: `sources/desktop/powerdevil/daemon/controllers/udevqtclient.cpp`
- **Purpose:** Udev monitor/enumeration wrapper implementation with Qt signals.
- **Important symbols/config:**
  - Creates netlink monitor, applies subsystem/devtype filters.
  - Emits typed signals for udev actions (`add/remove/change/online/offline`).
  - Provides query helpers (by property/subsystem/device file/sysfs path).
- **Dependencies:** libudev, Qt socket notifier, `UdevQt::Device`.
- **Integration role:** Event and lookup backend used by brightness/suspend code.
- **Risks:** Unhandled/unknown action only logged; monitor replacement must avoid fd notifier leaks (managed explicitly).
- **Study notes:** Empty watched subsystem list means “watch everything” when monitor exists.

## FILE: `sources/desktop/powerdevil/daemon/controllers/udevqtclient.h`
- **Purpose:** Public Qt-facing Udev client API.
- **Important symbols/config:** `watchedSubsystems` property; device query methods; signals for device lifecycle events.
- **Dependencies:** Qt core types, `udevqtdevice.h`.
- **Integration role:** Consumer-facing wrapper around internal libudev machinery.
- **Risks:** Copy-heavy `DeviceList` return API may be costly for very large enumerations.
- **Study notes:** Uses private-slot pattern (`Q_PRIVATE_SLOT`) to route notifier callbacks.

## FILE: `sources/desktop/powerdevil/daemon/controllers/udevqtdevice.cpp`
- **Purpose:** Udev device wrapper implementation with safe copying and property accessors.
- **Important symbols/config:**
  - `DevicePrivate` manages `udev_device*` refcount.
  - Accessors for subsystem/type/name/sysfs path/driver/devnode/properties.
  - `decodedDeviceProperty()` decodes escaped udev strings.
- **Dependencies:** libudev, Qt string/variant/container types.
- **Integration role:** Value-like device object emitted by UdevQt client signals and queries.
- **Risks:** Many libudev getters can return null; code generally maps to empty Qt values but callers must handle empties.
- **Study notes:** `sysfsNumber()` returns `-1` on parse failure, giving a clear sentinel.

## FILE: `sources/desktop/powerdevil/daemon/controllers/udevqtdevice.h`
- **Purpose:** Public declaration of `UdevQt::Device` value wrapper.
- **Important symbols/config:** Copy ctor/assignment, rich metadata/property access methods, `DeviceList` typedef.
- **Dependencies:** Qt core types.
- **Integration role:** Common device representation used throughout controllers.
- **Risks:** “Property as QVariant” API can blur typing expectations; actual udev values are string-like.
- **Study notes:** Constructor from private impl is hidden; only client/friend classes can instantiate from raw udev pointers.

