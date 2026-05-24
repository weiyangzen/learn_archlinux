# Research: sources/desktop/plasma-desktop/kcms/runners/plasmasearch/kcm_plasmasearch.json

Source group: `group-011907-65ceb78146bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/kcms/runners/plasmasearch/CMakeLists.txt`
- **Purpose:** Builds the `kcm_plasmasearch` QML KCM plugin from `kcm.cpp`.
- **Important symbols/config:** `kcmutils_add_qml_kcm(kcm_plasmasearch SOURCES kcm.cpp)`.
- **Dependencies:** KDE Frameworks (`CoreAddons`, `KCMUtils`, `KCMUtilsQuick`, `Runner`, `I18n`) + `Qt::DBus`.
- **Integration role:** Declares this module as a System Settings KCM with KRunner and DBus integration.
- **Risks:** Build/runtime coupling to DBus and KRunner APIs; ABI/API shifts in KF6 would directly impact this module.
- **Study notes:** This file confirms module boundaries and required link targets; functional behavior is all in `kcm.cpp/.h`.

### FILE: `sources/desktop/plasma-desktop/kcms/runners/plasmasearch/kcm.cpp`
- **Purpose:** Implements the Plasma Search KCM backend: load/save/defaults, runner plugin listing, favorites ordering, and opening nested plugin KCMs.
- **Important symbols/config:**
  - `KRunnerData : KCModuleData` provides `isDefaults()` state check using `krunnerrc` (`[Plugins]` + `[Favorites]`).
  - `SearchConfigModule` constructor sets up model/config and DBus metatypes.
  - `reloadPlugins()` partitions runner metadata into favorites vs normal categories.
  - `save()` writes favorites and emits `org.kde.kconfig.notify` DBus `ConfigChanged` for `/krunnerrc`.
  - `showKCM()` opens child KCM and emits runner-scoped config change after commit.
- **Dependencies:** `KPluginModel`, `KQuickManagedConfigModule`, `KRunner::RunnerManager`, `KSharedConfig/KConfigGroup`, `KCMultiDialog`, Qt DBus types and session bus.
- **Integration role:** Bridge between UI model and persistent KRunner config, plus cross-component invalidation via DBus notify signals.
- **Risks:**
  - `isDefaults()` uses `pluginData.isEnabled(cfgGroup) != pluginData.isEnabledByDefault()` inside `all_of`; this looks logically inverted for a “defaults” check and may report incorrect default state.
  - Duplicate `qDBusRegisterMetaType<...>()` calls in constructor (harmless but noisy/redundant).
  - `showKCM()` emits runner change with `krunnerPluginData.pluginId()`; if empty/default, emitted payload may be ambiguous.
  - Favorite move logic clamps out-of-range drops to end; ensure UI expectations match this snap-back behavior.
- **Study notes:** Focus on config semantics in `isDefaults()` and DBus notify contract (`/krunnerrc`, `org.kde.kconfig.notify`, `ConfigChanged`) since these are correctness-critical.

### FILE: `sources/desktop/plasma-desktop/kcms/runners/plasmasearch/kcm.h`
- **Purpose:** Declares `SearchConfigModule` API and state for plugin management/favorites.
- **Important symbols/config:**
  - QML-facing properties: `model`, `favoriteCategory`.
  - `defaultFavoriteIds()` hardcodes initial favorites (`krunner_sessions`, `krunner_powerdevil`, `krunner_services`, `krunner_systemsettings`).
  - Slots: `load/save/defaults/reloadPlugins`, favorites mutation, KCM launching helpers.
  - `checkNeedsSave()` compares model dirty state and favorite ordering changes.
- **Dependencies:** KCM infrastructure (`KQuickManagedConfigModule`), plugin metadata/model (`KPluginModel`, `KPluginMetaData`), config (`KSharedConfig`), i18n.
- **Integration role:** Defines the QML/backend contract and preserves favorites order as first-class state.
- **Risks:**
  - `m_krunnerSettingsDialog` appears declared but unused in shown code (possible stale member).
  - `setDefaultIndicatorVisible(QWidget*, bool)` is private and not visibly used here; may be dead code unless referenced from moc/QML hookups.
- **Study notes:** This header is the source of module behavior guarantees to QML; default favorites list is a policy decision worth tracking across releases.

### FILE: `sources/desktop/plasma-desktop/kcms/runners/plasmasearch/kcm_plasmasearch.json`
- **Purpose:** KPlugin metadata for System Settings discovery, naming, i18n text, search keywords, category, and ordering weight.
- **Important symbols/config:**
  - `KPlugin` block: `Name`, `Description`, `Icon`, `BugReportUrl` with many locale translations.
  - `X-KDE-Keywords*`: broad localized search indexing terms.
  - `X-KDE-System-Settings-Parent-Category: "search"`, `X-KDE-Weight: 20`.
- **Dependencies:** Consumed by KDE plugin/KCM discovery and System Settings indexing.
- **Integration role:** Controls user-facing discoverability and categorization rather than runtime logic.
- **Risks:**
  - Localization quality risk: e.g., Russian `Description` text appears unrelated (“Настройка даты и времени”), suggesting possible translation error.
  - Keyword list size/quality directly affects discoverability and could introduce noisy matches.
- **Study notes:** Treat this as UX/discovery configuration; validate suspicious locale strings during localization QA rather than code debugging.

