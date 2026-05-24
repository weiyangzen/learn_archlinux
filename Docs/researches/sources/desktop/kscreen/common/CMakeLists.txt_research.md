# Research: sources/desktop/kscreen/common/CMakeLists.txt

Source group: `group-010813-7a26a27bd2f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kscreen/common/CMakeLists.txt`
- **Purpose:** Builds `kscreen_common` as an object library containing shared display/config logic for kscreen components.
- **Important symbols/config:** `qt_extract_metatypes`, `ecm_qt_declare_logging_category` (exports `KSCREEN_KDED` in `kscreen_daemon_debug.h`), PIC enabled, public include path one level up.
- **Dependencies:** `Qt::Core`, `KF6::Screen`, `KF6::CoreAddons`, `KF6::I18n`.
- **Integration role:** Central build node for reusable common code linked into daemons/tools.
- **Risks:** Object-library usage requires consumers to link consistent Qt/KF versions; public include of `..` broadens header visibility.
- **Study notes:** Track where `kscreen_common` is consumed to understand runtime ownership and logging flow.

### FILE: `sources/desktop/kscreen/common/Messages.sh`
- **Purpose:** Extracts translatable strings into `kscreen_common.pot`.
- **Important symbols/config:** Uses `$XGETTEXT` over `*.cpp` and `*.qml`; output to `$podir/kscreen_common.pot`.
- **Dependencies:** GNU `find`, gettext tooling, KDE i18n pipeline variables.
- **Integration role:** Localization maintenance script for this module.
- **Risks:** `find` expression lacks parentheses; operator precedence can produce surprising file sets in some shells/environments.
- **Study notes:** Verify extraction coverage for headers/macros if strings are moved out of `.cpp/.qml`.

### FILE: `sources/desktop/kscreen/common/control.cpp`
- **Purpose:** Persists and watches “control” JSON state for display config-level and per-output settings (overscan, VRR, RGB range, replication source).
- **Important symbols/config:** Key strings (`overscan`, `vrrpolicy`, `rgbrange`, `replicate-hash/name`, `outputs`, metadata name); base `Control`, plus `ControlConfig` and `ControlOutput`.
- **Dependencies:** `KDirWatch`, Qt JSON/file APIs, `Globals::dirPath`, `KScreen::Config/Output`.
- **Integration role:** Bridges runtime `KScreen` objects with durable per-setup and per-output control files under `.../kscreen/control/...`.
- **Risks:**  
  - `ControlConfig::activateWatcher()` watches output control files but not the config control file itself.  
  - ID de-dup relies on output hash + connector name metadata; stale metadata can misassociate settings.  
  - Limited error reporting (many TODOs, mostly silent failures).
- **Study notes:** Distinguish ID usage: control paths primarily use `hashMd5()`, while other config logic may use `hash()`.

### FILE: `sources/desktop/kscreen/common/control.h`
- **Purpose:** Declares control persistence/watch API and specialization for config-wide vs output-specific control.
- **Important symbols/config:** `Control::writeFile/activateWatcher/readFile`, `ControlConfig::get/set*` APIs, templated `get/set` helpers, `changed()` signal.
- **Dependencies:** `QObject`, `QVariantMap`, `KDirWatch` forward decl, `KScreen` types.
- **Integration role:** Public interface for other common/daemon code to query and mutate retained output policies.
- **Risks:** Template helpers couple config list updates with per-output control updates; misuse could desync if one path changes.
- **Study notes:** Useful starting point for call-graph tracing into persistence behavior.

### FILE: `sources/desktop/kscreen/common/globals.cpp`
- **Purpose:** Provides base storage/discovery paths for kscreen data.
- **Important symbols/config:** `Globals::dirPath()` -> writable `GenericDataLocation/kscreen/`; `Globals::findFile()` via `QStandardPaths::locate`.
- **Dependencies:** `QStandardPaths`, `QStringBuilder`.
- **Integration role:** Shared path resolver used by output/control persistence logic.
- **Risks:** Behavior depends on Qt path resolution order and environment; can pick preset/system file before local expectations.
- **Study notes:** Confirm actual runtime path in target distro/session (`XDG_DATA_HOME`, etc.).

### FILE: `sources/desktop/kscreen/common/globals.h`
- **Purpose:** Declares global path helpers with brief contract.
- **Important symbols/config:** `dirPath()`, `findFile(filePath)`.
- **Dependencies:** Qt `QString`.
- **Integration role:** Minimal shared API boundary for filesystem location policy.
- **Risks:** Comment indicates fallback to presets, but exact search precedence is delegated to Qt and not explicit here.
- **Study notes:** Minor typo in docs (“abosolute”, “if on exists”) suggests docs are informal vs authoritative.

### FILE: `sources/desktop/kscreen/common/osdaction.cpp`
- **Purpose:** Implements predefined OSD display-switch actions and applies them by creating a modified config operation.
- **Important symbols/config:** `availableActions()` labels/icons; `applyAction(config, action)`; action enum branches (`SwitchTo*`, `Clone`, `ExtendLeft/Right`).
- **Dependencies:** `KLocalizedString`, `KScreen::Config/Output/Mode/SetConfigOperation`, shared `Output::readGlobal` fallback.
- **Integration role:** User-facing quick-switch behavior for 2-display setups (panel/external preference, clone/extend logic).
- **Risks:**  
  - Hard requirement of exactly 2 connected outputs returns `nullptr` otherwise.  
  - Wayland/Xorg split behavior (`PerOutputScaling`) can diverge in edge cases.  
  - Clone on Xorg fails fast when no common resolution exists.
- **Study notes:** Good file to compare policy differences between legacy mode-setting and replication-source flow.

### FILE: `sources/desktop/kscreen/common/osdaction.h`
- **Purpose:** Declares OSD action model exposed as Qt gadget properties for UI consumption.
- **Important symbols/config:** `struct OsdAction` with `Q_GADGET`, `Q_PROPERTY`, `enum Action`, static list/apply methods.
- **Dependencies:** Qt metaobject system, forward-declared `KScreen` classes.
- **Integration role:** Data contract between UI chooser and backend config application.
- **Risks:** `applyAction` raw pointer return (`SetConfigOperation*`) implies caller ownership expectations must be consistent.
- **Study notes:** Enum/property mapping is key if actions are consumed from QML.

### FILE: `sources/desktop/kscreen/common/output.cpp`
- **Purpose:** Reads/writes global output state and applies persisted per-output/per-config data to runtime `KScreen::Config`.
- **Important symbols/config:** `Output::GlobalConfig`, `fromInfo`, `readInGlobalPartFromInfo`, `getGlobalData`, `readInOutputs`, `writeGlobalPart`, `writeGlobal`, `adjustPositions` (currently disabled).
- **Dependencies:** `Globals`, `ControlConfig`, Qt JSON/file/logging, `KScreen::Output/Mode/Edid/Config`, `Utils::biggestMode`.
- **Integration role:** Core persistence translator between JSON config artifacts and live display topology/mode settings.
- **Risks:**  
  - Multiple identity schemes (`hash()` vs `hashMd5()+name`) require careful consistency.  
  - Corrupted/missing mode info falls back through several heuristics; can disable outputs if no modes.  
  - `adjustPositions` logic is complex and disabled (`#if 0`), indicating unresolved regression path.
- **Study notes:** Priorities and replication restoration happen in `readInOutputs`; this is a high-impact startup/config-apply path.

### FILE: `sources/desktop/kscreen/common/output.h`
- **Purpose:** Declares static utility-style API for output persistence and restoration.
- **Important symbols/config:** `readInOutputs`, `writeGlobal`, `writeGlobalPart`, `readGlobal`, private helpers for global/local read paths.
- **Dependencies:** `ControlConfig`, `Globals`, `KScreen` types, `std::optional`.
- **Integration role:** Header contract used by daemon/common code for serialization and config reconstruction.
- **Risks:** Static-only design centralizes behavior but makes incremental state/testing seams narrower.
- **Study notes:** `GlobalConfig` optional fields clearly document partial-read semantics.

### FILE: `sources/desktop/kscreen/common/utils.cpp`
- **Purpose:** Small helpers for user-visible output names, size formatting, and selecting largest/best mode.
- **Important symbols/config:** `outputName(...)`, `sizeToString`, `biggestMode`.
- **Dependencies:** `KScreen::Output/Edid/Mode`, `KLocalizedString`.
- **Integration role:** Shared utility for UI text and fallback mode selection in configuration recovery paths.
- **Risks:** `biggestMode` assumes non-empty list (`Q_ASSERT`); in release builds caller still must guarantee non-empty to avoid null behavior downstream.
- **Study notes:** Naming logic intentionally favors human-readable vendor/model/serial but falls back safely to connector name.

### FILE: `sources/desktop/kscreen/common/utils.h`
- **Purpose:** Declares common utility functions used across kscreen common code.
- **Important symbols/config:** Overloads for `outputName` by raw pointer/shared pointer, plus `sizeToString` and `biggestMode`.
- **Dependencies:** Qt core types and `KScreen` output/mode types.
- **Integration role:** Lightweight reusable helper API; avoids duplicating naming/mode-choice logic.
- **Risks:** API exposes optional display-identifying details (serial/connector), so callers must choose privacy/UX tradeoff explicitly.
- **Study notes:** Good low-risk entry point for understanding display-labeling behavior used in UX.

