# Research: sources/desktop/powerdevil/daemon/actions/bundled/org.kde.Solid.PowerManagement.Actions.KeyboardBrightnessControl.xml

Source group: `group-013220-f6ff0980be4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/CMakeLists.txt`
- Purpose: Defines how bundled PowerDevil action plugins are built, linked, and DBus glue code is generated.
- Important symbols/configuration: `add_powerdevil_bundled_action()`, `target_dbus_files()`, plugin names (`powerdevil_<name>action`), `INSTALL_NAMESPACE "powerdevil/action"`, DBus adaptor/interface generation via `qt_add_dbus_adaptor`/`qt_add_dbus_interface`.
- Dependencies: `powerdevilcore`, `powerdevil_log_static`, KF6 libs (`CoreAddons`, `I18n`, optional `GlobalAccel`, `KIO*`, `ScreenDpms`), Qt DBus codegen.
- Integration role: Central build wiring for all bundled action modules and their DBus-exposed APIs.
- Risks: Build/link fragility if target names or XML/header/class triplets drift; duplicated `handlebuttonevents` sources are shared across two plugin targets.
- Study notes: Track which actions expose legacy vs newer DBus APIs by seeing which targets call `target_dbus_files`.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/brightnesscontrol.cpp`
- Purpose: Implements legacy single-value screen brightness DBus action.
- Important symbols/configuration: `BrightnessControlAdaptor`, `onBrightnessChangedFromController`, `setBrightness*`, `increase/decrease*`, `knownSafeBrightnessMin`.
- Dependencies: `PowerDevil::Action`, `ScreenBrightnessController`, generated DBus adaptor, plugin JSON.
- Integration role: Compatibility bridge for older clients (`org.kde.Solid.PowerManagement.Actions.BrightnessControl`) while controller logic lives elsewhere.
- Risks: Marked legacy/deprecated behavior; does not load profile behavior (`loadAction` returns `false`), so callers expecting profile-based effects from this action are wrong.
- Study notes: Compare with `ScreenBrightnessControl` for modern per-display profile behavior.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/brightnesscontrol.h`
- Purpose: Declares legacy brightness DBus-facing action class.
- Important symbols/configuration: DBus interface class info, getters/signals for brightness range, slots for brightness mutation.
- Dependencies: `powerdevilaction`, `powerdevilbrightnesslogic`, `ScreenBrightnessController::IndicatorHint`.
- Integration role: API contract for generated adaptor and plugin loading.
- Risks: Explicit TODO to remove in KF7 or earlier; long-term consumers should migrate.
- Study notes: Signal granularity (`brightnessChanged`, max/min changed) is key for old UIs.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/dimdisplay.cpp`
- Purpose: Dims display (and keyboard backlight) after idle timeout and restores on wake/profile changes.
- Important symbols/configuration: `DIMMING_ID`, dim ratio `0.3`, `m_dimOnIdleTime`, policy gating via `ChangeScreenSettings`.
- Dependencies: `PolicyAgent`, `ScreenBrightnessController`, `KeyboardBrightnessController`, `ProfileSettings`, `QTimer`.
- Integration role: Intermediate idle-stage visual dimming before full screen-off actions like DPMS.
- Risks: Keyboard brightness race-avoidance is heuristic (`m_oldKeyboardBrightness > 0`); dim ratio is fixed constant.
- Study notes: Behavior on profile reload is nuanced (may restore or preserve dimmed state depending on profile flags).

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/dimdisplay.h`
- Purpose: Declares dim-on-idle action state and lifecycle overrides.
- Important symbols/configuration: `onWakeupFromIdle`, `onIdleTimeout`, `onUnavailablePoliciesChanged`, `m_dimmed`, `m_inhibitScreen`.
- Dependencies: `PowerDevil::Action`, `PolicyAgent` types.
- Integration role: Captures runtime state used by dimming workflow.
- Risks: State correctness depends on synchronized policy and idle events.
- Study notes: Minimal interface; most behavior complexity is in `.cpp`.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/dpms.cpp`
- Purpose: Handles display power state transitions (DPMS off/on/toggle), including idle, lockscreen, suspend/resume, and shortcuts.
- Important symbols/configuration: minimum timeouts (`30s`, `10s`, `100ms`), `registerStandardIdleTimeout`, `lockScreen`, `triggerImpl` type dispatch.
- Dependencies: `KScreen::Dpms`, `PolicyAgent`, `SuspendController`, `KGlobalAccel`, `Kirigami TabletModeWatcher`, `QDBus`, KWin helper effect (X11 path).
- Integration role: Core screen power-saving action; invoked directly and by `HandleButtonEvents`.
- Risks: Many state flags (`m_isActivatingLock`, `m_isAboutToSuspend`, inhibition) can create edge-case timing bugs; lock timing relies on KWin effect duration config.
- Study notes: Wayland vs X11 paths differ significantly (compositor fade vs helper effect).

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/dpms.h`
- Purpose: Declares DPMS action API and state machine fields.
- Important symbols/configuration: signals `startFade/stopFade`, timeout members for unlocked/locked/activating-lock phases, `lockScreen()`.
- Dependencies: `PowerDevil::Action`, forward `KScreen::Dpms`.
- Integration role: Defines external trigger interface and internal idle handling contracts.
- Risks: Default sentinel timeout `-1` means “created but not loaded”; misuse can skip scheduling.
- Study notes: `triggerImpl` supports multiple DPMS modes via `"Type"` argument.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/handlebuttonevents.cpp`
- Purpose: Central handler for lid/power/sleep/hibernate button events and related global shortcuts.
- Important symbols/configuration: `processAction`, `triggerAction`, `checkOutputs`, wakeup timers (`10s`, `2s`) and wakeup fallback idle (`30s`).
- Dependencies: `LidController`, `SuspendController`, `KScreen` config APIs, `KGlobalAccel`, `KIdleTime`, tablet mode watcher, generated DBus adaptor.
- Integration role: Orchestrator that maps hardware/button events to other actions (`DPMSControl`, `SuspendSession`).
- Risks: Hotplug and lid logic is timing-sensitive; behavior depends on async screen config availability; wakeup-source logic may re-suspend unexpectedly if activity detection misses.
- Study notes: External-monitor suppression and delayed hot-unplug workaround are bug-fix driven (not purely policy-driven).

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/handlebuttonevents.h`
- Purpose: Declares button/lid event action and exported DBus methods/signals.
- Important symbols/configuration: DBus interface class info, `triggersLidActionChanged`, action enums for lid/power/powerdown/sleep/hibernate.
- Dependencies: `powerdevilaction`, `powerdevilenums`, `KScreen::ConfigPtr`, `QTimer`, `std::optional`.
- Integration role: Runtime state holder for event-to-action routing.
- Risks: Multiple optionals (`m_externalMonitorPresent`, `m_oldKeyboardBrightness`) require careful initialization paths.
- Study notes: `isSupported()` intentionally always true because keyboard shortcuts are part of scope.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/keyboardbrightnesscontrol.cpp`
- Purpose: Controls keyboard backlight via DBus, profile load logic, and global brightness keys.
- Important symbols/configuration: adaptor wiring, key bindings (`KeyboardBrightnessUp/Down/OnOff`), OSD updates via `BrightnessOSDWidget`.
- Dependencies: `KeyboardBrightnessController`, `SuspendController`, `KGlobalAccel`, generated DBus adaptor, profile settings.
- Integration role: User-facing keyboard backlight action with both interactive and profile-driven behavior.
- Risks: Conservative-profile transition heuristic may surprise users expecting strict profile target application.
- Study notes: Resume handler restores previous nonzero brightness silently.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/keyboardbrightnesscontrol.h`
- Purpose: Declares keyboard brightness action DBus/API surface.
- Important symbols/configuration: DBus interface class info, change signals, step/max getters, silent vs OSD-setting slots.
- Dependencies: `powerdevilaction`, `powerdevilkeyboardbrightnesslogic`.
- Integration role: Contract for adaptor-generated interface and plugin behavior.
- Risks: `m_defaultValue`/`m_lastKeyboardBrightness` default `-1` depends on later initialization.
- Study notes: Percent conversion helper is internal and guards against zero max brightness.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/org.freedesktop.DBus.Properties.xml`
- Purpose: DBus introspection spec for standard Properties interface.
- Important symbols/configuration: `Get`, `Set`, `GetAll`, `PropertiesChanged`; Qt type annotation for `a{sv}` as `QVariantMap`.
- Dependencies: Used by Qt DBus codegen (`qt_add_dbus_interface`) for PowerProfile.
- Integration role: Enables typed proxy wrapper for generic property operations.
- Risks: Any mismatch with service behavior impacts property parsing.
- Study notes: Shared freedesktop contract, not PowerDevil-specific logic.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/org.freedesktop.UPower.PowerProfiles.xml`
- Purpose: DBus introspection for power-profiles-daemon API.
- Important symbols/configuration: `HoldProfile`, `ReleaseProfile`, `ProfileReleased`, properties (`ActiveProfile`, `Profiles`, `ActiveProfileHolds`, etc.).
- Dependencies: Generated interface consumed in `powerprofile.cpp`.
- Integration role: Upstream system service contract that PowerDevil wraps/exposes.
- Risks: External daemon version differences can affect available properties/actions.
- Study notes: Includes deprecation note for `PerformanceInhibited`.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/org.kde.Solid.PowerManagement.Actions.BrightnessControl.xml`
- Purpose: Legacy KDE DBus API for screen brightness control.
- Important symbols/configuration: set/get brightness methods, max/min/safe-min/steps, change signals.
- Dependencies: Used by adaptor generation for `BrightnessControl`.
- Integration role: Backward-compatibility interface for old clients.
- Risks: Single-value model does not represent multi-display reality.
- Study notes: Keep in sync with corresponding C++ slots/signals.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/org.kde.Solid.PowerManagement.Actions.HandleButtonEvents.xml`
- Purpose: DBus API for querying lid action behavior.
- Important symbols/configuration: methods `lidAction`, `triggersLidAction`; signal `triggersLidActionChanged`.
- Dependencies: Adaptor for `HandleButtonEvents`.
- Integration role: Lets external components inspect dynamic lid-action suppression state.
- Risks: Exposes only coarse state, not full decision context.
- Study notes: Useful for UIs reflecting “lid action currently active/inhibited”.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/org.kde.Solid.PowerManagement.Actions.KeyboardBrightnessControl.xml`
- Purpose: DBus contract for keyboard brightness operations.
- Important symbols/configuration: set/get brightness + max + steps, changed signals.
- Dependencies: Adaptor for `KeyboardBrightnessControl`.
- Integration role: External control path for keyboard backlight.
- Risks: Percent/value semantics are implementation-defined by controller.
- Study notes: No explicit min property; assumes controller handles bounds.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/org.kde.Solid.PowerManagement.Actions.PowerProfile.xml`
- Purpose: KDE-facing DBus wrapper API for power profile management.
- Important symbols/configuration: configured/current profile getters, choices, holds, set/hold/release methods, change signals.
- Dependencies: Adaptor on top of `PowerProfile` class.
- Integration role: Stable DE-facing interface decoupled from raw freedesktop service details.
- Risks: Must track both KDE and freedesktop semantics consistently.
- Study notes: Uses Qt DBus type annotations for `QList<QVariantMap>`.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/org.kde.Solid.PowerManagement.Actions.SuspendSession.xml`
- Purpose: DBus API for suspend/hibernate triggers and lifecycle signals.
- Important symbols/configuration: methods `suspendToRam`, `suspendToDisk`, `suspendHybrid`; signals `aboutToSuspend`, `resumingFromSuspend`.
- Dependencies: Adaptor for `SuspendSession`.
- Integration role: External entry point for session suspension actions.
- Risks: No argument validation in XML layer; logic is in C++ backend.
- Study notes: Signals are useful for coordination with other components.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/powerdevilbrightnesscontrolaction.json`
- Purpose: Plugin metadata for legacy screen brightness action.
- Important symbols/configuration: action ID `BrightnessControl`, DBus interface registration flag, runtime requirement flag.
- Dependencies: KPlugin metadata loader.
- Integration role: Enables discovery/loading and translated UI strings.
- Risks: Metadata drift from implementation ID/interface can break loading/UI.
- Study notes: Includes extensive localization; functional keys are the `X-KDE-*` entries.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/powerdevildimdisplayaction.json`
- Purpose: Plugin metadata for dim-on-idle action.
- Important symbols/configuration: action ID `DimDisplay`, runtime requirement flag.
- Dependencies: KPlugin metadata system.
- Integration role: Registers action for profile/action engine.
- Risks: No DBus registration flag (intentional); external API not expected here.
- Study notes: Pure metadata, behavior entirely in C++.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/powerdevildpmsaction.json`
- Purpose: Plugin metadata for DPMS action.
- Important symbols/configuration: action ID `DPMSControl`, `ForceInstantLoad=true`, runtime requirement.
- Dependencies: KPlugin.
- Integration role: Marks DPMS as eagerly loaded core action.
- Risks: Instant-load increases startup coupling to backend availability.
- Study notes: ID is used by other actions (`HandleButtonEvents`) when triggering.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/powerdevilhandlebuttonevents_plugin.cpp`
- Purpose: Thin plugin entrypoint for `HandleButtonEvents`.
- Important symbols/configuration: `K_PLUGIN_CLASS_WITH_JSON(..., "powerdevilhandlebuttoneventsaction.json")`.
- Dependencies: `KPluginFactory`, `handlebuttonevents.h`.
- Integration role: Required factory glue to instantiate action plugin.
- Risks: Minimal; mostly build-time wiring.
- Study notes: Separate from shared source because `handlebuttonevents` code is also compiled into `powerprofile` plugin target.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/powerdevilhandlebuttoneventsaction.json`
- Purpose: Plugin metadata for button-events handling action.
- Important symbols/configuration: action ID `HandleButtonEvents`, runtime requirement, DBus registration flag.
- Dependencies: KPlugin metadata.
- Integration role: Discovery and translated naming for this action.
- Risks: ID mismatch would break action lookup from config/core.
- Study notes: DBus flag aligns with adaptor presence in C++.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/powerdevilkeyboardbrightnesscontrolaction.json`
- Purpose: Plugin metadata for keyboard backlight control.
- Important symbols/configuration: action ID `KeyboardBrightnessControl`, runtime requirement, DBus registration.
- Dependencies: KPlugin metadata loader.
- Integration role: Makes action available and localizable in DE.
- Risks: Same standard metadata-consistency risk.
- Study notes: Mirrors legacy brightness plugin structure.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/powerdevilpowerprofileaction.json`
- Purpose: Plugin metadata for power profile action.
- Important symbols/configuration: action ID `PowerProfile`, runtime requirement, DBus registration.
- Dependencies: KPlugin metadata.
- Integration role: Registers profile action that wraps power-profiles-daemon.
- Risks: If runtime requirement not met (daemon unavailable), action support logic must gate usage.
- Study notes: UI naming intentionally generic while backend is freedesktop UPower service.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/powerdevilrunscriptaction.json`
- Purpose: Plugin metadata for custom script execution action.
- Important symbols/configuration: action ID `RunScript`; no DBus registration flag.
- Dependencies: KPlugin metadata.
- Integration role: Enables declarative profile hooks executing user commands.
- Risks: Script execution is security-sensitive by design; behavior depends on profile config content.
- Study notes: Simpler metadata than most core actions.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/powerdevilscreenbrightnesscontrolaction.json`
- Purpose: Plugin metadata for newer per-display screen brightness action.
- Important symbols/configuration: action ID `ScreenBrightnessControl`, runtime requirement, DBus registration.
- Dependencies: KPlugin metadata.
- Integration role: Modern counterpart to legacy `BrightnessControl`.
- Risks: Potential conceptual confusion because name/description overlap with legacy plugin.
- Study notes: Action ID difference is key for migration tracking.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/powerdevilsuspendsessionaction.json`
- Purpose: Plugin metadata for session suspend action.
- Important symbols/configuration: action ID `SuspendSession`, DBus registration.
- Dependencies: KPlugin metadata.
- Integration role: Declares suspend/hibernate/shutdown action module.
- Risks: Missing runtime requirement flag here compared to some others may reflect different loading assumptions.
- Study notes: Often triggered indirectly by `HandleButtonEvents`.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/powerprofile.cpp`
- Purpose: Integrates KDE power profile action with `power-profiles-daemon` over system DBus and exposes KDE DBus API.
- Important symbols/configuration: DBus interfaces (`OrgFreedesktopUPowerPowerProfilesInterface`, `OrgFreedesktopDBusPropertiesInterface`), properties map keys, hold tracking (`m_holdMap`, `m_holdWatcher`), shortcut for profile cycling.
- Dependencies: QtDBus, generated interfaces/adaptor, KGlobalAccel, profile settings.
- Integration role: Translation layer between desktop policy/config and system profile daemon, plus indicator signaling to plasmashell OSD.
- Risks: Async DBus error handling complexity; hold-cookie lifecycle cleanup must be exact; profile parsing skips placeholder driver.
- Study notes: `setProfile` supports delayed DBus reply semantics and optional OSD visibility.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/powerprofile.h`
- Purpose: Declares power profile action API, DBus context usage, and state.
- Important symbols/configuration: properties (`profileChoices`, `configuredProfile`, `currentProfile`), hold/release methods, `ProfileIndicatorVisibility`.
- Dependencies: `PowerDevil::Action`, `QDBusContext`, generated interface forward decls.
- Integration role: Public contract for profile management and signal emission.
- Risks: State mirrors external daemon; stale state possible if property-change events are missed.
- Study notes: Mixes policy-configured target profile with current effective profile.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/runscript.cpp`
- Purpose: Executes configured shell commands on profile load/unload and idle timeout.
- Important symbols/configuration: `m_profileLoadCommand`, `m_profileUnloadCommand`, `m_idleTimeoutCommand`, `runCommand` using `QProcess::splitCommand` + `startDetached`.
- Dependencies: `ProfileSettings`, `QProcess`, `PolicyAgent`.
- Integration role: Extensibility hook for user/admin custom automation.
- Risks: Detached execution gives limited control/observability; command parsing/quoting pitfalls; no explicit sandboxing.
- Study notes: Action is disabled when all three commands are empty.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/runscript.h`
- Purpose: Declares RunScript action lifecycle hooks and stored commands.
- Important symbols/configuration: overrides `onProfileLoad`, `onProfileUnload`, `onIdleTimeout`, `loadAction`.
- Dependencies: `powerdevilaction`, enums header.
- Integration role: Small state container for script command strings.
- Risks: Minimal structural complexity; security risk is behavioral, not type-level.
- Study notes: No DBus-facing API here.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/screenbrightnesscontrol.cpp`
- Purpose: Implements modern per-internal-display profile-based brightness action.
- Important symbols/configuration: `m_configuredBrightnessRatio`, battery-profile support detection, conservative-profile transition check, per-display `setBrightness(..., "profile_brightness", SuppressIndicator)`.
- Dependencies: `ScreenBrightnessController`, `Solid::Battery/Device`, `ProfileSettings`.
- Integration role: Replaces old profile-brightness responsibility formerly in legacy brightness action.
- Risks: Applies only to internal displays and only when battery-like power supply exists; behavior may differ from user expectations on desktops/external monitors.
- Study notes: Handles hotplug by applying configured ratio on `displayAdded`.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/screenbrightnesscontrol.h`
- Purpose: Declares modern screen brightness profile action.
- Important symbols/configuration: overrides `onProfileLoad/unload`, `isSupported`, slot `displayAdded`.
- Dependencies: `PowerDevil::Action`, `QDBusContext`.
- Integration role: Encapsulates ratio-based brightness policy state.
- Risks: Optional ratio must be set before profile-load application paths.
- Study notes: `QDBusContext` inheritance suggests DBus-aware invocation support, though current file focuses on internal logic.

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/suspendsession.cpp`
- Purpose: Handles auto/manual suspend/hibernate/shutdown/lock actions with fade and policy checks.
- Important symbols/configuration: idle-time dual timeouts (`m_idleTime-5s` fade, `m_idleTime` action), `m_sleepMode`, `m_autoSuspendAction`, DBus adaptor methods.
- Dependencies: `SuspendController`, `PolicyAgent`, `KWinKScreenHelperEffect`, `KIdleTime`, `SessionManagement`, Linux-only KAuth wakeup-count helper.
- Integration role: Main session interruption executor, also emits suspend lifecycle signals for other components.
- Risks: Multiple guard conditions around shutdown/suspend races; Linux wakeup-count helper failure handling is non-blocking.
- Study notes: `triggerImpl` multiplexes several action types beyond just suspend (shutdown/prompt/lock).

### FILE: `sources/desktop/powerdevil/daemon/actions/bundled/suspendsession.h`
- Purpose: Declares suspend-session action interface and runtime state.
- Important symbols/configuration: DBus interface class info, slots `suspendToRam/Disk/Hybrid`, signals `aboutToSuspend/resumingFromSuspend`.
- Dependencies: `powerdevilaction`, `powerdevilenums`, `QScopedPointer`.
- Integration role: DBus/API contract for suspend orchestration action.
- Risks: `m_autoSuspendAction` has no explicit initializer here, so correctness depends on `loadAction` before use.
- Study notes: `triggerSuspendSession` private slot funnels enum-based triggers into shared implementation.

