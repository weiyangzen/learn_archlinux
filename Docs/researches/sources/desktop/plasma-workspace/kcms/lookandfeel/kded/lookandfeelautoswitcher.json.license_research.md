# Research: sources/desktop/plasma-workspace/kcms/lookandfeel/kded/lookandfeelautoswitcher.json.license

Source group: `group-012582-f43c08da56fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/lookandfeel/kded/CMakeLists.txt`
- **Purpose**: Builds and registers a KDED plugin `lookandfeelautoswitcher` under `kf6/kded`.
- **Important symbols/config**:
  - `kcoreaddons_add_plugin(...)` defines plugin target and install namespace.
  - `target_sources(...)` includes `idletimeout.cpp` and `lookandfeelautoswitcher.cpp`.
  - `ecm_qt_declare_logging_category(...)` creates logging category `org.kde.plasma.lookandfeelautoswitcher` with default severity `Warning`.
  - Two `kconfig_target_kcfg_file(...)` calls generate config/state classes:
    - `LookAndFeelSettings` from `../lookandfeelsettings.kcfg`.
    - `LookAndFeelAutoSwitcherState` from `lookandfeelautoswitcherstate.kcfg`.
- **Dependencies**: Qt Core, KDE Config/CoreAddons/DBusAddons/IdleTime, `PW::KLookAndFeel`, `KNightTime`.
- **Integration role**: Connects runtime logic to generated config classes and KDE scheduling/theme subsystems.
- **Risks**:
  - Tight coupling to external libs (`KNightTime`, look-and-feel manager) can break build if API changes.
  - Default logging severity `Warning` may hide useful debug traces unless runtime logging is enabled.
- **Study notes**: Check generated headers for `LookAndFeelSettings` and `LookAndFeelAutoSwitcherState` to understand available keys and persistence behavior.

### `sources/desktop/plasma-workspace/kcms/lookandfeel/kded/idletimeout.cpp`
- **Purpose**: Thin QObject wrapper around `KIdleTime` idle-timeout notifier.
- **Important symbols/config**:
  - Constructor subscribes to `KIdleTime::timeoutReached` and emits local `timeout()` only for its own notifier ID.
  - `addIdleTimeout(interval)` registers timeout; destructor removes it.
- **Dependencies**: `KIdleTime` singleton.
- **Integration role**: Used by auto-switcher to defer theme changes until user is idle.
- **Risks**:
  - Relies on singleton lifecycle; assumes `KIdleTime::instance()` valid in destructor.
  - If notifier ID were invalid/uninitialized, remove call could be unsafe (header doesn’t show explicit init default).
- **Study notes**: Verify how `interval` unit conversion behaves (`std::chrono::milliseconds` -> KIdleTime API) and whether repeated creation/destruction has overhead.

### `sources/desktop/plasma-workspace/kcms/lookandfeel/kded/idletimeout.h`
- **Purpose**: Declares `IdleTimeout` helper class with a single `timeout()` signal.
- **Important symbols/config**:
  - `explicit IdleTimeout(std::chrono::milliseconds interval, QObject *parent = nullptr);`
  - `int m_notifierId;` tracks registration ID in `KIdleTime`.
- **Dependencies**: Qt `QObject`; chrono type appears in signature.
- **Integration role**: Encapsulates idle notification so main module can swap strategy (`now` vs `on idle`) with `unique_ptr`.
- **Risks**:
  - Header uses `std::chrono::milliseconds` but doesn’t include `<chrono>` directly; build depends on transitive includes.
- **Study notes**: Confirm if project style prefers explicit `<chrono>` include in headers for self-sufficiency.

### `sources/desktop/plasma-workspace/kcms/lookandfeel/kded/lookandfeelautoswitcher.cpp`
- **Purpose**: Main KDED module implementing automatic light/dark global theme switching by schedule, optionally only while idle.
- **Important symbols/config**:
  - `K_PLUGIN_CLASS_WITH_JSON(..., "lookandfeelautoswitcher.json")` registers plugin metadata.
  - Watches settings via `KConfigWatcher`; `changesConfig()` filters keys under group `"KDE"`:
    - `AutomaticLookAndFeel`
    - `DefaultLightLookAndFeel`
    - `DefaultDarkLookAndFeel`
  - `reconfigure()` toggles subsystem objects based on `automaticLookAndFeel()`.
  - Uses `KSystemClockSkewNotifier` to react to clock jumps.
  - Uses `KDarkLightScheduleProvider` with serialized state persisted in `LookAndFeelAutoSwitcherState`.
  - `reschedule()` computes previous/next transitions and arms single-shot `QTimer`.
  - `updateNow()` applies immediately; `updateIdle()` defers via `IdleTimeout`.
  - `applyLookAndFeel()` updates settings and calls `KLookAndFeelManager::save(...)` with `AppearanceSettings`.
- **Dependencies**: KDE plugin infra, KPackage loader, config/state generated classes, `KNightTime` schedule primitives, Qt timer/datetime.
- **Integration role**: Central orchestration point among config, schedule provider, system clock skew, idle detection, and global theme application.
- **Risks**:
  - Uses `m_previousTransition->...` in `lookAndFeelAtDateTime()`; correctness depends on `reschedule()` always running first.
  - Schedule/provider edge cases (invalid serialized state, missing transitions) are not visibly guarded here.
  - `applyLookAndFeel()` writes setting then applies package; partial failure behavior is unclear.
  - Idle mode can delay updates indefinitely if user never enters idle.
- **Study notes**:
  - Trace generated setting defaults from `lookandfeelsettings.kcfg` (not in this item).
  - Validate transition semantics (`Upcoming/InProgress/Passed`) against KNightTime docs to confirm mapping morning/evening -> light/dark is intentional.
  - Check whether `KLookAndFeelManager::save` is the canonical API for applying theme side effects in current Plasma.

### `sources/desktop/plasma-workspace/kcms/lookandfeel/kded/lookandfeelautoswitcher.h`
- **Purpose**: Interface/state declaration for the KDED auto-switcher module.
- **Important symbols/config**:
  - Private lifecycle/control methods: `reconfigure`, `reschedule*`, `update*`, `applyLookAndFeel`.
  - Holds `unique_ptr` members for settings, state, provider, skew monitor, timer, idle timeout.
  - Holds `std::optional<KDarkLightTransition>` for cached previous/next transitions.
- **Dependencies**: KDED module base, config watcher, dark/light scheduler, system clock skew notifier, Qt timer.
- **Integration role**: Declares explicit ownership and modular responsibilities for runtime components.
- **Risks**:
  - Optional transition members require call-order discipline before dereference.
  - No explicit thread model in header; assumes Qt event-loop single-thread usage.
- **Study notes**: Review constructor and signal wiring for ownership/lifetime guarantees of watcher/timer/provider objects.

### `sources/desktop/plasma-workspace/kcms/lookandfeel/kded/lookandfeelautoswitcher.json`
- **Purpose**: Plugin metadata and localization for KDED auto-load module.
- **Important symbols/config**:
  - `KPlugin.Name` and `KPlugin.Description` localized across many languages.
  - `"X-KDE-Kded-autoload": true` enables automatic startup.
- **Dependencies**: KDE plugin loader reads this JSON via macro binding in C++.
- **Integration role**: Controls discoverability, translated UX text, and boot-time activation.
- **Risks**:
  - Autoload means any logic regressions affect all sessions by default.
  - Metadata/name drift from behavior can confuse users and diagnostics.
- **Study notes**: If behavior changes (e.g., conditions other than time-of-day), metadata should be updated to remain accurate.

### `sources/desktop/plasma-workspace/kcms/lookandfeel/kded/lookandfeelautoswitcher.json.license`
- **Purpose**: Declares SPDX metadata licensing for JSON plugin metadata file.
- **Important symbols/config**:
  - `SPDX-License-Identifier: CC0-1.0`
  - `SPDX-FileCopyrightText: None`
- **Dependencies**: None at runtime; compliance artifact.
- **Integration role**: Keeps non-code metadata license-clear for distribution.
- **Risks**: Minimal technical risk; compliance risk if it diverges from project policy.
- **Study notes**: Standard KDE licensing sidecar pattern for metadata files.

### `sources/desktop/plasma-workspace/kcms/lookandfeel/kded/lookandfeelautoswitcherstate.kcfg`
- **Purpose**: Defines persistent state config schema for auto-switcher internals.
- **Important symbols/config**:
  - Writes to `lookandfeelautoswitcherstaterc` with `stateConfig="true"`.
  - Group `DarkLightCycle`, entry `SerializedSchedule` (`String`, default empty).
- **Dependencies**: Consumed via generated class `LookAndFeelAutoSwitcherState` (from CMake).
- **Integration role**: Persists scheduler/provider state across restarts to avoid recomputing from scratch and to preserve provider context.
- **Risks**:
  - Opaque serialized string format can become incompatible across provider version changes.
  - Empty default requires robust fallback handling in schedule provider constructor.
- **Study notes**: Inspect `KDarkLightScheduleProvider::state()`/constructor contract to understand migration and validation behavior.

