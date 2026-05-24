# Research: sources/desktop/powerdevil/daemon/chargethreshold_helper_actions.actions

Source group: `group-013217-56adabae4b91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/powerdevil/daemon/CMakeLists.txt`
- **Purpose:** Build definition for daemon-side PowerDevil components (core shared lib, daemon executable, privileged helpers).
- **Key symbols/config:** `powerdevilcore` (SOVERSION 2), `powerdevil` (`org_kde_powerdevil` output), KAuth helpers (`chargethresholdhelper`, `discretegpuhelper`, `backlighthelper`, Linux-only `wakeupsourcehelper`), generated DBus adaptors/interfaces, generated KConfig classes, Wayland protocol client code.
- **Dependencies:** Qt6 (`Core`, `DBus`, `WaylandClient`), KDE Frameworks modules, Plasma activities, XCB/DPMS optional paths, `udev`, optional `ddcutil`.
- **Integration role:** Central wiring point that decides platform-specific source selection (Linux/OpenBSD/FreeBSD), installs autostart `.desktop`, systemd user unit, and helper policy/action metadata.
- **Risks/study notes:** Feature availability depends heavily on build-time flags (`XCB_FOUND`, `DDCUTIL_FOUND`, OS checks). Keep DBus XML and helper action files in sync with compiled helper slots.

### FILE: `sources/desktop/powerdevil/daemon/Messages.sh`
- **Purpose:** i18n extraction script.
- **Key symbols/config:** `EXTRACTRC` over `*.ui/*.rc/*.kcfg`; `XGETTEXT` over `*.cpp/*.h`; output `powerdevil.pot`.
- **Dependencies:** KDE translation tooling environment variables (`$EXTRACTRC`, `$XGETTEXT`, `$podir`).
- **Integration role:** Produces translation template from both UI/resource and C++ sources.
- **Risks/study notes:** Uses `find` in current subtree; if run from wrong dir, extraction scope changes.

### FILE: `sources/desktop/powerdevil/daemon/brightnessosdwidget.cpp`
- **Purpose:** Emits brightness OSD events to Plasma Shell over DBus.
- **Key symbols/config:** `BrightnessOSDWidget::show(int, BrightnessControlType)`, methods `brightnessChanged` vs `keyboardBrightnessChanged`.
- **Dependencies:** `QDBusMessage`, session bus, `org.kde.plasmashell` `/org/kde/osdService`.
- **Integration role:** Lightweight UI feedback bridge used by brightness-changing paths.
- **Risks/study notes:** Fire-and-forget (`asyncCall`), no error handling if plasmashell service/path is missing.

### FILE: `sources/desktop/powerdevil/daemon/brightnessosdwidget.h`
- **Purpose:** Exported API declaration for brightness OSD trigger.
- **Key symbols/config:** `POWERDEVILCORE_EXPORT void show(...)`, default type `Screen`.
- **Dependencies:** `powerdevilcore_export.h`, `powerdevilenums.h`.
- **Integration role:** Public header for internal/shared callers of the core library.
- **Risks/study notes:** API is tiny; behavior details live entirely in `.cpp`.

### FILE: `sources/desktop/powerdevil/daemon/chargethreshold_helper_actions.actions`
- **Purpose:** KAuth action policy metadata + localized strings for battery charge threshold/conservation helpers.
- **Key symbols/config:** Actions: `getthreshold`, `setthreshold`, `getconservationmode`, `setconservationmode`; policies (`yes` or `auth_admin`), persistence for admin actions.
- **Dependencies:** KAuth policy/action framework.
- **Integration role:** Security contract between UI/core KAuth calls and root helper execution.
- **Risks/study notes:** Policy strictness differs by action; changing helper behavior requires matching action IDs and permission intent.

### FILE: `sources/desktop/powerdevil/daemon/chargethresholdhelper.h`
- **Purpose:** KAuth helper class interface for battery threshold/conservation operations.
- **Key symbols/config:** Slots returning `ActionReply`: `getthreshold`, `setthreshold`, `getconservationmode`, `setconservationmode`.
- **Dependencies:** `QObject`, `KAuth/ActionReply`.
- **Integration role:** Shared ABI between OS-specific helper implementations and KAuth entrypoint.
- **Risks/study notes:** Slot names must match KAuth action names used in policy file and callers.

### FILE: `sources/desktop/powerdevil/daemon/chargethresholdhelper_linux.cpp`
- **Purpose:** Linux privileged helper writing/reading battery threshold and Lenovo conservation-mode sysfs nodes.
- **Key symbols/config:** Sysfs paths under `/sys/class/power_supply`, Lenovo path `/sys/bus/platform/drivers/ideapad_acpi/.../conservation_mode`; charge types `Standard`/`Custom`.
- **Dependencies:** Qt file APIs, KAuth helper runtime, kernel sysfs ABI.
- **Integration role:** Backend for KAuth actions consumed by `Core::readChargeThreshold()` and UI-level threshold control.
- **Risks/study notes:**  
  - Multi-battery logic takes min stop threshold and applies writes to all discovered batteries.  
  - Read path requires writable file handle (intentional capability gate), can hide read-only firmware values.  
  - Partial-write failure can leave mixed battery state; no rollback.  
  - Conservation mode is vendor-specific (Lenovo ideapad path).

### FILE: `sources/desktop/powerdevil/daemon/chargethresholdhelper_openbsd.cpp`
- **Purpose:** OpenBSD backend for threshold helper via `sysctl`.
- **Key symbols/config:** Uses `HW_BATTERY_CHARGEMODE`, `HW_BATTERY_CHARGESTART`, `HW_BATTERY_CHARGESTOP`; conservation mode always unsupported.
- **Dependencies:** OpenBSD `sysctl` API, KAuth.
- **Integration role:** OS-specific implementation selected at build time.
- **Risks/study notes:** No conservation mode support by design; threshold support detection is kernel capability-based.

### FILE: `sources/desktop/powerdevil/daemon/config-powerdevil.h.cmake`
- **Purpose:** Template for generated compile-time feature header.
- **Key symbols/config:** `#cmakedefine01 HAVE_XCB`.
- **Dependencies:** CMake configure step.
- **Integration role:** Gates X11/XCB code paths (e.g., KWin helper effect).
- **Risks/study notes:** Runtime checks still exist; compile-time false removes related code entirely.

### FILE: `sources/desktop/powerdevil/daemon/discretegpu_helper_actions.actions`
- **Purpose:** KAuth policy metadata for discrete GPU presence check helper.
- **Key symbols/config:** Action `org.kde.powerdevil.discretegpuhelper.hasdualgpu`, policy `yes`.
- **Dependencies:** KAuth action system.
- **Integration role:** Authorizes helper invocation from `Core` startup probe.
- **Risks/study notes:** Policy is permissive (`yes`), but helper itself is read-only.

### FILE: `sources/desktop/powerdevil/daemon/discretegpuhelper.cpp`
- **Purpose:** KAuth helper checking whether switcheroo dual-GPU interface exists.
- **Key symbols/config:** `SWITCHEROO_SYSFS_PATH` = `/sys/kernel/debug/vgaswitcheroo/switch`; slot `hasdualgpu`.
- **Dependencies:** QFile existence check, KAuth helper main.
- **Integration role:** Sets `Core::m_hasDualGpu` asynchronously at startup.
- **Risks/study notes:** Depends on debugfs node visibility; may false-negative on systems without mounted/debug-enabled switcheroo.

### FILE: `sources/desktop/powerdevil/daemon/discretegpuhelper.h`
- **Purpose:** Helper interface declaration for discrete GPU probe.
- **Key symbols/config:** Slot `ActionReply hasdualgpu(const QVariantMap&)`.
- **Dependencies:** KAuth headers, QObject.
- **Integration role:** Contract for `KAUTH_HELPER_MAIN`.
- **Risks/study notes:** Minimal surface; action name coupling is external.

### FILE: `sources/desktop/powerdevil/daemon/kwinkscreenhelpereffect.cpp`
- **Purpose:** X11-native event filter controlling/observing KWin KScreen fade effect via root window property.
- **Key symbols/config:** `_KDE_KWIN_KSCREEN_SUPPORT` atom, state machine (`Normal/FadingOut/FadedOut/FadingIn`), abort timer 11s.
- **Dependencies:** XCB + `QX11Info` private API, native event filter, compile-time `HAVE_XCB`.
- **Integration role:** Used to synchronize display-transition effects around brightness/display operations.
- **Risks/study notes:** X11-only; relies on KWin property protocol and private Qt X11 extras header. Fallback emits `fadedOut()` immediately when unsupported.

### FILE: `sources/desktop/powerdevil/daemon/kwinkscreenhelpereffect.h`
- **Purpose:** Public class definition for KWin helper effect bridge.
- **Key symbols/config:** `start()`, `stop()`, `stateChanged`, `fadedOut`, native event filter override.
- **Dependencies:** `config-powerdevil.h`, optional XCB types.
- **Integration role:** Exposed from `powerdevilcore` for controller/action use.
- **Risks/study notes:** Behavior is stateful; callers should always pair `start()` with eventual `stop()`/destruction.

### FILE: `sources/desktop/powerdevil/daemon/plasma-powerdevil.service.in`
- **Purpose:** systemd user unit template for daemon startup.
- **Key symbols/config:** DBus-activated service (`Type=dbus`, `BusName=org.kde.Solid.PowerManagement`), restart policy, optional `CAP_WAKE_ALARM`.
- **Dependencies:** systemd user session, configured install path.
- **Integration role:** Primary process lifecycle unit in Plasma sessions.
- **Risks/study notes:** Capability comment indicates scheduled wake alarms may require explicit privileges on some platforms.

### FILE: `sources/desktop/powerdevil/daemon/powerdevil.desktop.cmake`
- **Purpose:** Autostart desktop entry template.
- **Key symbols/config:** `Exec=@KDE_INSTALL_FULL_LIBEXECDIR@/org_kde_powerdevil`, `OnlyShowIn=KDE`, `NoDisplay=true`, `X-systemd-skip=true`.
- **Dependencies:** Desktop autostart spec, CMake substitution.
- **Integration role:** Session autostart fallback/metadata alongside systemd unit approach.
- **Risks/study notes:** Dual startup pathways (desktop file + systemd) require coordination to avoid duplicate instances.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilaction.cpp`
- **Purpose:** Base action runtime behavior (timeout registration, policy-guarded triggering).
- **Key symbols/config:** `trigger()` bypass via `Explicit=true`; otherwise `PolicyAgent::requirePolicyCheck`.
- **Dependencies:** `Core`, `PolicyAgent`, Qt object model.
- **Integration role:** Common superclass for plugin actions loaded by `Core`.
- **Risks/study notes:** Policy bypass is intentional for explicit user actions; automated triggers must set args correctly.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilaction.h`
- **Purpose:** API contract for PowerDevil action plugins.
- **Key symbols/config:** Pure virtual `loadAction`, overridable lifecycle hooks (`onProfileLoad`, `onIdleTimeout`, etc.), runtime support flag `isSupported`.
- **Dependencies:** Plugin metadata conventions (`X-KDE-PowerDevil-Action-ID`, optional runtime requirement flag).
- **Integration role:** Defines how `Core` discovers, loads, and drives modular actions.
- **Risks/study notes:** Constructor side effects are discouraged since config UIs may instantiate for support checks only.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilapp.cpp`
- **Purpose:** Daemon executable entrypoint and high-level DBus service bootstrap.
- **Key symbols/config:** Conflict check against other PM services; creates `Core`; registers adaptors/services (`org.kde.Solid.PowerManagement`, policy agent, screen brightness).
- **Dependencies:** Qt GUI app, KDBusService uniqueness/replace, KCrash, KAboutData, optional `ddcutil` error tags.
- **Integration role:** Owns process lifecycle and DBus publication after `Core::coreReady`.
- **Risks/study notes:** Startup aborts if external power manager detected; DBus registration split across session/system bus.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilapp.h`
- **Purpose:** `QGuiApplication` subclass declaration for daemon.
- **Key symbols/config:** `init()`, private slot `onCoreReady()`, `m_core` pointer.
- **Dependencies:** Qt app framework, `PowerDevil::Core`.
- **Integration role:** Thin glue header for app bootstrap.
- **Risks/study notes:** Core intentionally not parented to app to avoid teardown crash ordering.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilbrightnesslogic.cpp`
- **Purpose:** Generic discrete brightness math implementation.
- **Key symbols/config:** Ratio conversion, step adjustment actions, visible-change guard when `valueMax > 100`.
- **Dependencies:** C++ math/clamp/round, derived `calculateSteps`.
- **Integration role:** Shared algorithm layer for screen and keyboard brightness logic classes.
- **Risks/study notes:** Assumes initialized `valueMin/valueMax/steps`; invalid ranges would propagate bad calculations.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilbrightnesslogic.h`
- **Purpose:** Abstract brightness logic interface and state model.
- **Key symbols/config:** `BrightnessInfo`, `StepAdjustmentAction`, pure virtual `calculateSteps(int)`.
- **Dependencies:** None beyond C++/Qt basic types in consumers.
- **Integration role:** Contract for controller-side brightness behavior consistency.
- **Risks/study notes:** Step semantics intentionally user-visible (percent-like), so derived logic should preserve predictability.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilcore.cpp`
- **Purpose:** Central orchestrator for power policy, profiles, actions, controllers, notifications, wake scheduling, and helper integration.
- **Key symbols/config:**  
  - Startup: probes dual GPU + battery threshold/conservation via KAuth.  
  - Controller init chain and `coreReady`.  
  - Dynamic action plugin pool (`refreshActions`), profile switching (`AC/Battery/LowBattery`).  
  - Inhibition/session handling via `PolicyAgent`.  
  - Battery notifications and critical timer action dispatch.  
  - Linux timerfd scheduled wakeup DBus API.
- **Dependencies:** Solid device stack, KIdleTime, KNotification, Plasma Activities, KAuth, DBus, controller classes, optional Linux `timerfd`.
- **Integration role:** Main runtime brain used by both native KDE DBus API and freedesktop compatibility surfaces.
- **Risks/study notes:**  
  - High coupling makes regression surface broad (battery/profile/inhibition interactions).  
  - Many async DBus/KAuth flows; error paths mostly log-only.  
  - Battery percent is summed across supplies; verify behavior on multi-battery systems.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilcore.h`
- **Purpose:** Public/DBus-facing interface for `Core`.
- **Key symbols/config:** DBus class info `org.kde.Solid.PowerManagement`, slots for profile/status/wakeup, signals for thresholds/conservation/support changes.
- **Dependencies:** Controller headers, QDBusContext, Qt containers, notifications/timers.
- **Integration role:** Defines callable runtime API used by adaptors and other components.
- **Risks/study notes:** Header exposes broad mutable surface; `friend class Action` ties action internals to core timeout bookkeeping.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilenums.cpp`
- **Purpose:** Translation unit to generate metaobject code for namespace enums.
- **Key symbols/config:** Includes `moc_powerdevilenums.cpp`.
- **Dependencies:** Qt MOC.
- **Integration role:** Ensures enum metadata is available for DBus/QML/introspection.
- **Risks/study notes:** No runtime logic; build artifact anchor only.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilenums.h`
- **Purpose:** Central enum namespace for power actions, sleep modes, brightness control types.
- **Key symbols/config:** `PowerButtonAction`, `SleepMode`, `BrightnessControlType`; `Q_NAMESPACE_EXPORT`, `Q_ENUM_NS`.
- **Dependencies:** Qt metaobject system.
- **Integration role:** Shared typed constants across config, DBus, and runtime decisions.
- **Risks/study notes:** `PowerButtonAction` values are non-contiguous/legacy-aware; migration code depends on historical value `4`.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilfdoconnector.cpp`
- **Purpose:** freedesktop.org power management compatibility bridge.
- **Key symbols/config:** Exposes `org.freedesktop.PowerManagement` + `...Inhibit`, maps suspend/hibernate calls to `SuspendSession` action, inhibition APIs to `PolicyAgent`.
- **Dependencies:** DBus adaptors, `Core`, `PolicyAgent`, battery controller.
- **Integration role:** Allows non-KDE clients expecting fd.o PM interfaces to interact with PowerDevil.
- **Risks/study notes:** Compatibility layer may diverge from modern semantics; method behavior depends on `SuspendSession` action availability.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilfdoconnector.h`
- **Purpose:** FDO connector interface declaration.
- **Key symbols/config:** Query methods (`CanSuspend*`, `GetPowerSaveStatus`), inhibit methods, change signals.
- **Dependencies:** `QDBusContext`, controller/policy headers, enums.
- **Integration role:** DBus-exposed object API definition.
- **Risks/study notes:** Dual `Q_CLASSINFO` interfaces on one object; adaptor generation must match method names/signatures.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilkeyboardbrightnesslogic.cpp`
- **Purpose:** Keyboard-specific step-count heuristic.
- **Key symbols/config:** Prefers ~5 steps, with divisibility-based fallbacks.
- **Dependencies:** Inherits `BrightnessLogic`.
- **Integration role:** Ensures keyboard brightness increments feel coarse but predictable.
- **Risks/study notes:** Non-divisible maxima intentionally approximate; UI percentages may appear uneven on uncommon ranges.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilkeyboardbrightnesslogic.h`
- **Purpose:** Declaration of keyboard brightness logic specialization.
- **Key symbols/config:** Overrides `calculateSteps`.
- **Dependencies:** `powerdevilbrightnesslogic.h`.
- **Integration role:** Type-level separation from screen brightness behavior.
- **Risks/study notes:** No extra state; all behavior in override.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilmigrateconfig.cpp`
- **Purpose:** One-time migration from Plasma 5-era config layout/keys to Plasma 6 settings models.
- **Key symbols/config:** Migration markers in `[Migration]`; converts activity special behavior, profile groups, old action values, old units (ms->sec), lock-screen timeout handoff.
- **Dependencies:** `KSharedConfig`, `KConfigGroup`, generated `ActivitySettings`/`ProfileSettings`, enums.
- **Integration role:** Called during core initialization before active profile behavior.
- **Risks/study notes:**  
  - Transformation logic maps legacy enum value `4` (old hybrid suspend).  
  - Unit conversions differ by group (`DPMSControl` already seconds).  
  - Migration is write-destructive in target files; backup/compat behavior is implicit.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilmigrateconfig.h`
- **Purpose:** Exported migration function declaration.
- **Key symbols/config:** `migrateConfig(bool isMobile, bool isVM, bool canSuspend)`.
- **Dependencies:** export header for tests.
- **Integration role:** Entrypoint used by `Core` after controller capability detection.
- **Risks/study notes:** Signature requires accurate runtime capability inputs to choose defaults/mappings.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilpolicyagent.cpp`
- **Purpose:** Global singleton policy/inhibition manager integrating session state, screen lock state, app inhibitions, and logind inhibitions.
- **Key symbols/config:**  
  - Watches `org.freedesktop.login1` and ConsoleKit sessions.  
  - `AddInhibition` delayed enforcement (5s), optional user-configured blocking (`blockedInhibitions`).  
  - Syncs with logind `ListInhibitors`; emits DBus properties manually.  
  - Maintains systemd inhibition FD for button/lid handling takeover.
- **Dependencies:** Extensive DBus (custom marshaling types), KIdleTime, global settings, service watchers.
- **Integration role:** Gatekeeper used by actions/core/fdo connector for “can perform power action now?” decisions.
- **Risks/study notes:**  
  - Complex state machine across pending/requested/active inhibitions.  
  - Timing window from delayed enforcement can surprise clients.  
  - Mixed systemd/ConsoleKit paths increase legacy complexity.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilpolicyagent.h`
- **Purpose:** Policy agent API, data structures, constants, and DBus surface.
- **Key symbols/config:** `RequiredPolicy` flags, `PolicyAgentInhibition`, `LogindInhibition`, DBus properties (`RequestedInhibitions`, `ActiveInhibitions`), logind/ConsoleKit constants.
- **Dependencies:** Qt DBus + config + watchers.
- **Integration role:** Shared contract for policy-aware components and DBus clients.
- **Risks/study notes:** Contains both deprecated and new APIs (`ListInhibitions` vs properties); consumers need to prefer property-based interface.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilpowermanagement.cpp`
- **Purpose:** Client-side singleton wrapper around fd.o power service availability/capabilities and suspend calls.
- **Key symbols/config:** Watches `org.freedesktop.PowerManagement`; caches `CanSuspend/CanHibernate/...`; methods dispatch DBus calls; virtualization check via systemd property.
- **Dependencies:** Qt DBus, service watcher.
- **Integration role:** Utility for components needing power capability queries independent of direct core internals.
- **Risks/study notes:** `hybridSuspend()` currently stubbed; virtualization detection fails closed to “not VM” on DBus errors.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilpowermanagement.h`
- **Purpose:** Header for PowerManagement singleton and Qt properties.
- **Key symbols/config:** Read-only properties for suspend capability, slots for suspend operations.
- **Dependencies:** QObject, export header.
- **Integration role:** Exposes reactive capability state to other runtime/UI consumers.
- **Risks/study notes:** API includes hybrid suspend call despite missing implementation detail in `.cpp`.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilscreenbrightnessagent.cpp`
- **Purpose:** DBus service for display brightness control with per-display child objects, global shortcuts, and OSD signaling.
- **Key symbols/config:**  
  - Root interface `org.kde.ScreenBrightness` and child `org.kde.ScreenBrightness.Display`.  
  - Methods `AdjustBrightnessRatio/Step` (+context variants).  
  - Dynamic display object registry and DBus property-change signals.  
  - Keyboard shortcuts for coarse/small increments.
- **Dependencies:** `ScreenBrightnessController`, DBus, KGlobalAccel, KScreen output metadata.
- **Integration role:** Main external control surface for brightness changes and event reporting to clients/UI.
- **Risks/study notes:** DBus display names are synthetic, not stable IDs; consumers should track add/remove signals, not assume persistence.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilscreenbrightnessagent.h`
- **Purpose:** Declarations for `ScreenBrightnessAgent` and per-display DBus objects.
- **Key symbols/config:** Properties (`DisplaysDBusNames`, `Brightness`, `MaxBrightness`), flags for suppressing indicators, step action enum.
- **Dependencies:** DBus context, controller hint enum, brightness logic types.
- **Integration role:** Formal API contract for generated adaptors and clients.
- **Risks/study notes:** `SetBrightness` and adjust methods expect caller-scaled values excluding `minBrightness`; mapping handled internally.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilscreenbrightnesslogic.cpp`
- **Purpose:** Screen-specific step-count heuristic emphasizing ~20 visible steps.
- **Key symbols/config:** Returns 20 in many common ranges; fallback to 10 or divisibility-based alternatives for low/awkward maxima.
- **Dependencies:** Inherits `BrightnessLogic`.
- **Integration role:** Balances smoothness and UI percentage readability for screen brightness.
- **Risks/study notes:** Rare maxima (21/23/29/31) intentionally accept ~2% irregularities.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilscreenbrightnesslogic.h`
- **Purpose:** Declaration of screen brightness logic specialization.
- **Key symbols/config:** `calculateSteps` override only.
- **Dependencies:** base brightness logic.
- **Integration role:** Distinct policy from keyboard logic.
- **Risks/study notes:** Heuristic tuning here directly changes user-facing key-step feel.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilsettingsdefaults.cpp`
- **Purpose:** Central default-value policy for global/profile settings.
- **Key symbols/config:** Defaults vary by profile (`AC/Battery/LowBattery`), mobile vs desktop, VM vs bare metal, suspend capabilities.
- **Dependencies:** enums (`PowerButtonAction`), Qt string comparisons.
- **Integration role:** Baseline config behavior used when settings absent or migrated.
- **Risks/study notes:** Defaults encode product decisions (e.g., auto-suspend on AC when possible, no auto-suspend in VM); downstream UX depends on these assumptions.

### FILE: `sources/desktop/powerdevil/daemon/powerdevilsettingsdefaults.h`
- **Purpose:** Public interface for default-setting calculators.
- **Key symbols/config:** `GlobalDefaults` and `ProfileDefaults` static methods.
- **Dependencies:** QString, export header.
- **Integration role:** Shared source of truth for default policy values.
- **Risks/study notes:** API is stable-looking; changing signatures impacts generated settings code/tests.

### FILE: `sources/desktop/powerdevil/daemon/upowerdevice.cpp`
- **Purpose:** Lightweight wrapper for a UPower device DBus object tracking charging-related properties.
- **Key symbols/config:** Watches `org.freedesktop.UPower.Device` `PropertiesChanged`, initial `GetAll`, updates energy/state/type/presence fields.
- **Dependencies:** system bus DBus calls, Qt variant parsing, logging category.
- **Integration role:** Normalizes UPower updates into local state + `propertiesChanged()` signal for higher-level battery logic.
- **Risks/study notes:** Constructor waits for initial async reply (`waitForFinished`), so object creation can block; unknown enum values map to `Unknown` states.

