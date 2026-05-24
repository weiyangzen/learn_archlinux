# Research: sources/desktop/kscreen/kded/org.freedesktop.DBus.Properties.xml

Source group: `group-010818-3562da1e9d46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kscreen/kded/CMakeLists.txt`
- **Purpose:** Builds the `kscreen` KDED plugin, wires sources, D-Bus codegen, linking, and plugin metadata generation.
- **Important symbols/config:** `kcoreaddons_add_plugin(kscreen INSTALL_NAMESPACE "kf6/kded")`, `WITH_X11` conditional linkage, `configure_file(.../kscreen.json.in -> kscreen.json)`.
- **Dependencies:** `Qt::Widgets/DBus/Quick`, `KF6::CoreAddons/Screen/DBusAddons/I18n/XmlGui`, local `kscreen_common`, optional X11/XCB libs.
- **Integration role:** Entry point for producing the runtime daemon module loaded by KDED.
- **Risks:** X11-specific features are compile-time gated; mismatched `WITH_X11` setting can silently drop touchscreen alignment support.
- **Study notes:** Two D-Bus XMLs are transformed into C++ interfaces and added to plugin sources (`freedesktop_interface`, `osdservice_interface`).

## FILE: `sources/desktop/kscreen/kded/Messages.sh`
- **Purpose:** Extracts translatable strings into `kscreen.pot`.
- **Important symbols/config:** `find . -name "*.cpp" -o -name "*.qml"`, output `$podir/kscreen.pot`.
- **Dependencies:** `xgettext` tooling and KDE i18n env vars (`$XGETTEXT`, `$podir`).
- **Integration role:** Localization pipeline helper for daemon + related QML text.
- **Risks:** Uses ``-L Java`` despite scanning C++/QML; can reduce extraction correctness depending on macros/syntax.
- **Study notes:** Keep aligned with actual source language settings in broader repo i18n scripts.

## FILE: `sources/desktop/kscreen/kded/README`
- **Purpose:** Functional design notes for display config persistence and auto-generation behavior.
- **Important symbols/config:** Config identity = sorted EDID hash; laptop/desktop policy and special key cycle (`Clone`, `Extend left`, `Extend right`).
- **Dependencies:** Assumes monitor detection, lid state, and KCM/OSD user path.
- **Integration role:** High-level product logic that maps directly to `Generator` + daemon policy.
- **Risks:** Appears partly historical (“should do”, “atm”); may diverge from actual implementation details.
- **Study notes:** Useful as intended-behavior reference when validating regressions in auto layout decisions.

## FILE: `sources/desktop/kscreen/kded/config.cpp`
- **Purpose:** Persistent config read/write and validation wrapper around `KScreen::Config`.
- **Important symbols/config:** `id()` uses `connectedOutputsHash()`, fixed override file `fixed-config`, lid-specific suffix `_lidOpened`, `ValidityFlag::RequireAtLeastOneEnabledScreen`.
- **Dependencies:** `common/output.h` serialization helpers, `Device` for lid logic, Qt JSON/FS APIs, KScreen config/screen/output APIs.
- **Integration role:** Storage layer used by daemon to restore known setups and save current state.
- **Risks:** `s_configsDirName` is empty (TODO), so storage path flattening may be intentional debt; JSON parse has minimal schema/error checks; fixed-config globally overrides per-hash file.
- **Study notes:** Recomputes screen size from output geometries after load; writes both per-output local state and global output metadata.

## FILE: `sources/desktop/kscreen/kded/config.h`
- **Purpose:** Interface for persisted config management plus control-change signaling.
- **Important symbols/config:** `readFile()/writeFile()`, `readOpenLidFile()/writeOpenLidFile()`, `setValidityFlags`, `controlChanged` signal, static dir/name fields.
- **Dependencies:** `KScreen::ConfigPtr`, `ControlConfig`, Qt object/signals.
- **Integration role:** Consumed by daemon as the owned “current config” abstraction.
- **Risks:** Ownership relies on singleton-ish surrounding flow; behavior depends on `ControlConfig` implementation not shown here.
- **Study notes:** Public API is intentionally narrow; raw private I/O helpers enforce hashed filename + lid suffix patterns.

## FILE: `sources/desktop/kscreen/kded/daemon.cpp`
- **Purpose:** Core KDED runtime that monitors hardware/config changes and applies/restores/generates display layouts.
- **Important symbols/config:** `K_PLUGIN_CLASS_WITH_JSON`, startup `GetConfigOperation`, change compression timer (10ms), delayed save timer (300ms), lid-close timer (1000ms), OSD D-Bus integration, optional X11 touchscreen matrix alignment.
- **Dependencies:** `Config`, `Generator`, `Device`, KScreen monitor/get/set operations, Qt timers/DBus, X11/XInput2 when enabled.
- **Integration role:** Orchestrator between hardware state, persisted state, generated policy, and user-facing OSD.
- **Risks:** Asynchronous flows are race-prone (hotplug vs apply/save); lid-close handling relies on timing heuristic around suspend; X11 path assumes single touchscreen and stops after first match.
- **Study notes:** Known config preferred over generated config; on mode mismatch it auto-corrects to preferred mode before save.

## FILE: `sources/desktop/kscreen/kded/daemon.h`
- **Purpose:** Declares KScreen KDED module orchestration API and internal state.
- **Important symbols/config:** `Q_CLASSINFO("D-Bus Interface", "org.kde.KScreen")`, apply/refresh/save/lid handlers, monitored config pointer, timers, OSD interface, startup flag.
- **Dependencies:** KDED module base, KScreen types, Qt signal/slot system, optional X11 method.
- **Integration role:** Contract for plugin instance lifecycle and event handlers connected in `.cpp`.
- **Risks:** `m_configDirty` semantics depend on code not visible here (potentially in `config-X11.h` hooks), making correctness non-obvious.
- **Study notes:** `Q_INVOKABLE getInitialConfig()` is queued from ctor to avoid doing async setup inline during construction.

## FILE: `sources/desktop/kscreen/kded/device.cpp`
- **Purpose:** Singleton that tracks device class (laptop) and lid state via D-Bus, and forwards suspend/resume signals.
- **Important symbols/config:** UPower properties (`LidIsPresent`, `LidIsClosed`) through generated `OrgFreedesktopDBusPropertiesInterface`; PowerDevil suspend session interface; `ready`, `lidClosedChanged`.
- **Dependencies:** system bus (UPower), session bus (PowerDevil), Qt DBus async watchers.
- **Integration role:** Hardware context provider for daemon/generator policy decisions.
- **Risks:** If UPower/PowerDevil missing, behavior degrades with warnings; repeated `fetchIsLaptop()` call path is slightly redundant and may add unnecessary DBus traffic.
- **Study notes:** Emits `lidClosedChanged` only after initial readiness to avoid startup noise.

## FILE: `sources/desktop/kscreen/kded/device.h`
- **Purpose:** Public singleton API and signal surface for hardware/lid/suspend state.
- **Important symbols/config:** `self()/destroy()`, `isReady/isLaptop/isLidClosed`, async slots for DBus replies.
- **Dependencies:** Qt `QObject`, DBus classes, generated freedesktop interface class.
- **Integration role:** Lightweight shared service object used by daemon and generator.
- **Risks:** Global singleton lifetime is manual; incorrect destruction order could matter in shutdown paths.
- **Study notes:** Clear separation between fetch methods and reply handlers helps testability by signal observation.

## FILE: `sources/desktop/kscreen/kded/generator.cpp`
- **Purpose:** Heuristic engine that builds “ideal” display layouts and handles display-switch actions.
- **Important symbols/config:** DPI targets (`desktop=96`, `laptop=125`, `mobile=136`), scale rounding to quarter steps, actions enum handling (`Clone`, `Extend*`, `TurnOff*`), laptop/docked/lid branches.
- **Dependencies:** `Device`, `common/output` persisted global per-output preferences, `common/utils` mode selection, KScreen output/mode/screen APIs.
- **Integration role:** Fallback/policy generator when no known config exists or for explicit switching behavior.
- **Risks:** `fallbackIfNeeded()` computes `newConfig` but returns `config` at end, which looks like a logic bug that can nullify fallback/clone attempts; heuristic assumptions (biggest-first, panel detection) may mis-handle atypical hardware.
- **Study notes:** Initializes output mode/rotation/scale from saved global metadata before placement; clone path finds common mode sizes then highest refresh.

## FILE: `sources/desktop/kscreen/kded/generator.h`
- **Purpose:** Declares layout generation and display-switch API plus test forcing hooks.
- **Important symbols/config:** `DisplaySwitchAction` enum values, `idealConfig`, `displaySwitch`, `bestScaleForOutput`, force flags (`forceLaptop`, `forceLidClosed`, etc.).
- **Dependencies:** Qt object/signals, KScreen config/output/mode types.
- **Integration role:** Central policy interface consumed by daemon and likely tests.
- **Risks:** Behavior is heavily stateful (`m_currentConfig` + force flags), so call ordering matters.
- **Study notes:** Private helpers mirror major policy branches (`laptop`, `singleOutput`, `extendToRight`, cloning utilities).

## FILE: `sources/desktop/kscreen/kded/kscreen.json.in`
- **Purpose:** KPlugin metadata template for the KDED module.
- **Important symbols/config:** `Name`, `Description` i18n catalog, `Version: @KSCREEN_VERSION@`, autoload enabled, load-on-demand disabled, `X-KDE-Kded-phase: 1`, platform restriction `["xcb"]`.
- **Dependencies:** CMake substitution for version; KDED plugin loader semantics.
- **Integration role:** Determines discoverability/loading behavior and user-visible plugin identity.
- **Risks:** Hard `xcb` platform gate excludes non-X11 Qt platforms even if some logic is platform-agnostic.
- **Study notes:** Localization coverage is extensive in metadata itself, separate from runtime translation strings.

## FILE: `sources/desktop/kscreen/kded/org.freedesktop.DBus.Properties.xml`
- **Purpose:** D-Bus introspection spec used to generate a typed interface for property reads.
- **Important symbols/config:** Interface `org.freedesktop.DBus.Properties`, method `Get(interface, propname) -> value`.
- **Dependencies:** Qt DBus code generation (`qt_add_dbus_interface`) and UPower property contract.
- **Integration role:** Enables `Device` to query UPower properties without manual message marshalling.
- **Risks:** Only `Get` is defined; no typed metadata or change signal contract here, so runtime still depends on external signal wiring.
- **Study notes:** Minimal but sufficient for current usage (`LidIsPresent`, `LidIsClosed`).

