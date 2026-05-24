# Research: sources/desktop/kscreen/kcm/kwincompositing_setting.kcfgc

Source group: `group-010816-6eb48256d336`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/kcm/.gitignore`
- **Purpose:** Ignore local/editor and build artifacts for this KCM subdir.
- **Important symbols/configuration:** `*~`, `*.kdev4`, `build`.
- **Dependencies:** None.
- **Integration role:** Keeps repo clean for KDE developer workflows.
- **Risks:** Narrow ignore list; other generated files could still leak into commits.
- **Study notes:** Compare with top-level `.gitignore` to confirm coverage consistency.

### `sources/desktop/kscreen/kcm/CMakeLists.txt`
- **Purpose:** Build definition for the `kcm_kscreen` QML KCM plugin.
- **Important symbols/configuration:** `kcmutils_add_qml_kcm(kcm_kscreen)`, logging category `KSCREEN_KCM`, generated KConfig classes from `globalscalesettings.kcfgc` and `kwincompositing_setting.kcfgc`.
- **Dependencies:** `kscreen_common`, `Qt::DBus`, `KF6::{ConfigGui,CoreAddons,I18n,KCMUtilsQuick,Screen}`, `Plasma::PlasmaQuick`.
- **Integration role:** Wires source files, generated config code, and KDE frameworks into one plugin target.
- **Risks:** Build/link failures if generated KConfig classes or `kscreen_common` API drift.
- **Study notes:** Check installed plugin metadata and QML packaging from parent CMake for load path details.

### `sources/desktop/kscreen/kcm/Messages.sh`
- **Purpose:** Extract translatable strings for this module.
- **Important symbols/configuration:** `xgettext` over `*.cpp` and `*.qml`, output `kcm_kscreen.pot`.
- **Dependencies:** KDE translation tooling env (`$XGETTEXT`, `$podir`).
- **Integration role:** Feeds l10n pipeline for UI strings.
- **Risks:** Uses `find .` blanket scope; may include unintended files if tree layout changes.
- **Study notes:** Validate CI/packaging invokes this script in the expected working directory.

### `sources/desktop/kscreen/kcm/config_handler.cpp`
- **Purpose:** Stateful bridge between raw `KScreen::Config` objects and UI/model save logic.
- **Important symbols/configuration:** `setConfig`, `checkNeedsSave`, `checkSaveandTestCommon`, `prepareForSave`, `normalizeScreen`, `updateInitialData`.
- **Dependencies:** `KScreen::{Config,Output,ConfigMonitor,GetConfigOperation}`, `OutputModel`, `ControlConfig` (`common/control.h`), Qt signals/slots.
- **Integration role:** Owns current/initial/previous config snapshots, detects dirty state, triggers save/test behavior, proxies control-file writes (overscan/VRR/RGB/replication).
- **Risks:** Large manual field-by-field diff can miss new properties; one field (`replicationSource`) is checked twice; matching outputs by `hashMd5()` could be fragile under hardware/reporting changes.
- **Study notes:** Map each compared output attribute to backend support flags to verify save/test semantics are intentional.

### `sources/desktop/kscreen/kcm/config_handler.h`
- **Purpose:** Public interface and signals for config lifecycle, normalization, dirty detection, and control settings access.
- **Important symbols/configuration:** `revertConfig()`, `checkSaveandTestCommon(bool isSaveCheck)`, signals `needsSaveChecked`, `screenNormalizationUpdate`, `outputConnect`.
- **Dependencies:** `KScreen::Config`, `ControlConfig`, `OutputModel`.
- **Integration role:** Defines contract consumed by `KCMKScreen` and `OutputModel`.
- **Risks:** `revertConfig()` swaps `m_config` clone but relies on external re-wiring/reload flow; misuse could desync model if called out of expected sequence.
- **Study notes:** Track all call sites of `revertConfig()` and `setConfig()` to confirm model replacement ordering.

### `sources/desktop/kscreen/kcm/globalscalesettings.kcfg`
- **Purpose:** Declarative config schema for global display scaling in `kdeglobals`.
- **Important symbols/configuration:** Group `KScreen`; entries `ScaleFactor` (Double, default `1.0`), `XwaylandClientsScale` (Bool, default `true`).
- **Dependencies:** KDE KConfigXT generation.
- **Integration role:** Backing store for KCM global scale settings and Xwayland scaling toggle.
- **Risks:** Global settings affect multi-output behavior broadly; incorrect defaults could surprise existing sessions.
- **Study notes:** Verify migration behavior when older configs omit these keys.

### `sources/desktop/kscreen/kcm/globalscalesettings.kcfgc`
- **Purpose:** KConfigXT codegen instruction for `GlobalScaleSettings`.
- **Important symbols/configuration:** `Singleton=true`, `Mutators=true`, `GenerateProperties=true`, notifiers `xwaylandClientsScale,scaleFactor`.
- **Dependencies:** `kconfig_add_kcfg_files(...)` in CMake.
- **Integration role:** Produces strongly-typed settings API consumed in `kcm.cpp`.
- **Risks:** Notifier list must stay aligned with schema/property names.
- **Study notes:** Confirm generated class API matches signal names used in connections.

### `sources/desktop/kscreen/kcm/kcm.cpp`
- **Purpose:** Main KCM module implementation: load/save flow, backend sync, validation, global scale export, and DBus interactions.
- **Important symbols/configuration:** `K_PLUGIN_CLASS_WITH_JSON`, `load()`, `doSave()`, `checkConfig()`, `exportGlobalScale()`, `identifyOutputs()`, `revertSettings()`.
- **Dependencies:** `KQuickManagedConfigModule`, `ConfigHandler`, `OutputModel`, `GlobalScaleSettings`, `KWinCompositingSetting`, `KScreen` operations, Qt DBus/Process/Timer, KConfig.
- **Integration role:** Coordinates UI state with KScreen backend, persists settings, handles delayed reloads and revert-warning workflow.
- **Risks:** Uses nested event loop via `SetConfigOperation::exec()` (already partially guarded); `tearingSupported()` currently keys off `Feature::XwaylandScales` (looks semantically suspicious); shelling out to `xrdb` can fail silently or differ by environment.
- **Study notes:** Audit feature-flag mapping for tearing/HDR paths and confirm asynchronous reload timing assumptions (1000ms legacy delay) still hold on modern backends.

### `sources/desktop/kscreen/kcm/kcm.h`
- **Purpose:** Public Qt/KCM interface for display configuration module exposed to QML.
- **Important symbols/configuration:** Rich `Q_PROPERTY` surface (`outputModel`, scaling, tearing, support flags, etc.), invokables for identify/revert/reboot/HDR calibrator.
- **Dependencies:** `KQuickManagedConfigModule`, Qt meta-object system, `OutputModel`, `ConfigHandler`.
- **Integration role:** Defines UI-facing API contract and signal set for state updates/errors.
- **Risks:** Large property surface increases chance of stale NOTIFY wiring or semantic drift.
- **Study notes:** Cross-check each property’s getter/setter/change signal in `kcm.cpp` for full consistency.

### `sources/desktop/kscreen/kcm/kcm_kscreen.json`
- **Purpose:** KDE plugin metadata for System Settings entry.
- **Important symbols/configuration:** `KPlugin` name/description/translations, icon, form factors, parent category `display`, weight `40`, extensive localized keywords.
- **Dependencies:** KDE plugin discovery and System Settings indexing.
- **Integration role:** Controls discoverability, categorization, and localization of the KCM.
- **Risks:** Very large keyword matrix is maintenance-heavy and prone to inconsistency/duplication.
- **Study notes:** Validate metadata schema/version expectations against current KF6 plugin loader rules.

### `sources/desktop/kscreen/kcm/kwincompositing_setting.kcfg`
- **Purpose:** Declarative schema for KWin compositing option used by this KCM.
- **Important symbols/configuration:** `kwinrc` group `Compositing`, entry `AllowTearing` default `true`.
- **Dependencies:** KConfigXT generation and KWin config semantics.
- **Integration role:** Lets display KCM edit tearing-related compositor setting.
- **Risks:** Default and support checks must align with compositor/runtime capabilities.
- **Study notes:** Compare with KWin-side expected key behavior to avoid mismatched UI promises.

### `sources/desktop/kscreen/kcm/kwincompositing_setting.kcfgc`
- **Purpose:** KConfigXT codegen spec for `KWinCompositingSetting`.
- **Important symbols/configuration:** Singleton mutable generated-properties class.
- **Dependencies:** CMake `kconfig_add_kcfg_files`.
- **Integration role:** Typed settings accessor used in `kcm.cpp`.
- **Risks:** If schema/property names change, runtime connects in `kcm.cpp` may break.
- **Study notes:** Verify generated NOTIFY signal naming for `allowTearingChanged`.

### `sources/desktop/kscreen/kcm/output_model.cpp`
- **Purpose:** Core `QAbstractListModel` for per-output display state, editing, geometry snapping, replication, and capability exposure to QML.
- **Important symbols/configuration:** Role map (`OutputRoles`), mutators (`setEnabled`, `setResolution`, `setRefreshRate`, `setRotation`, replication setters), snapping helpers, `maintainSnapping`.
- **Dependencies:** `KScreen::{Output,Mode,Edid,Config}`, `ConfigHandler`, `common/utils.h`, Qt model APIs, C++20 ranges/algorithms.
- **Integration role:** Main editable model behind KCM UI; transforms user actions into `KScreen::Output` mutations and emits role-specific updates.
- **Risks:** High complexity and many interdependent geometry paths; behavior diverges for Wayland vs X11; replication logic uses index/id mapping that is explicitly noted as legacy-prone; subtle snapping thresholds may create edge-case layout surprises.
- **Study notes:** Prioritize tests around replication transitions, rotation+scale resizing, and two-screen snapping special case.

### `sources/desktop/kscreen/kcm/output_model.h`
- **Purpose:** Model interface and role definitions exposed to QML.
- **Important symbols/configuration:** `OutputRoles` enum (wide capability/settings surface), `normalizePositions()`, `positionsNormalized()`, internal `Output` struct with `posReset`.
- **Dependencies:** Qt model base, `KScreen` types, `ConfigHandler`.
- **Integration role:** Defines full contract for view/model binding and editing semantics.
- **Risks:** Role expansion over time can outpace UI/backend parity; internal state (`pos`, `posReset`, `moving`) requires careful synchronization.
- **Study notes:** Build a role-to-UI usage map (QML side) to identify dead roles and regression-sensitive ones.

