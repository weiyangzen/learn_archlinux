# Research: sources/desktop/plasma-desktop/kcms/spellchecking/spellcheckingskeleton.cpp

Source group: `group-011914-89e013324cea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/spellchecking/CMakeLists.txt`
- **Purpose:** Builds and installs the Spell Check KCM plugin (`kcmspellchecking`) for Plasma System Settings.
- **Important symbols/configuration:** `kcm_spellchecking_SRCS`, `add_library(... MODULE ...)`, `kcmutils_generate_desktop_file(...)`, install destination `${KDE_INSTALL_PLUGINDIR}/plasma/kcms/systemsettings_qwidgets`.
- **Dependencies:** `KF6::KCMUtils`, `KF6::SonnetCore`, `KF6::SonnetUi`.
- **Integration role:** Defines this directory as a loadable KCM module with metadata/desktop integration.
- **Risks:** Install path and plugin name must match JSON/plugin factory expectations; mismatch would make KCM undiscoverable.
- **Study notes:** Module target name is `kcmspellchecking`; cross-check with factory JSON filename and plugin metadata.

## `sources/desktop/plasma-desktop/kcms/spellchecking/kcmspellchecking.json`
- **Purpose:** KPlugin metadata for the Spell Check KCM (name, description, icon, category, search keywords, docs link).
- **Important symbols/configuration:** `KPlugin` block, `X-DocPath`, `X-KDE-Keywords` (extensive i18n), `X-KDE-System-Settings-Parent-Category=regionalsettings`, `X-KDE-Weight=20`.
- **Dependencies:** KDE plugin loader/System Settings UI uses these keys for discovery, categorization, and search.
- **Integration role:** User-facing identity and placement in System Settings navigation/search.
- **Risks:** Metadata drift (wrong category/keywords/doc path) hurts discoverability; localization data is large and easy to regress.
- **Study notes:** This file is mostly UX/integration metadata rather than runtime behavior.

## `sources/desktop/plasma-desktop/kcms/spellchecking/spellchecking.cpp`
- **Purpose:** Implements `SonnetSpellCheckingModule` (KCM UI behavior, load/save/defaults, dirty/default state handling).
- **Important symbols/configuration:**
  - `K_PLUGIN_FACTORY_WITH_JSON(... "kcmspellchecking.json" ...)` registers `SonnetSpellCheckingModule` and `SpellCheckingData`.
  - Constructor creates `Sonnet::ConfigView`, sets “no backend” visibility via `skeleton()->clients().isEmpty()`, wires `configChanged -> stateChanged`.
  - `stateChanged()` manually compares unmanaged fields (`ignoreList`, `preferredLanguages`, `defaultLanguage`) against current/default values; normalizes lists by dedupe+sort.
  - `save()` forces `skeleton()->save()` when `addConfig`-managed fields didn’t change.
- **Dependencies:** Qt widgets/layout; KDE `KCModule` + `KConfigDialogManager`; Sonnet `ConfigView`/`Settings`; local `SpellCheckingData`/`SpellCheckingSkeleton`.
- **Integration role:** Bridge between Sonnet UI widget and KDE config lifecycle.
- **Risks:** Managed/unmanaged split is subtle; missing manual save/state logic would drop changes in list/language fields.
- **Study notes:** Key design pattern here is augmenting `addConfig(...)` with explicit handling for properties not auto-managed by `KConfigDialogManager`.

## `sources/desktop/plasma-desktop/kcms/spellchecking/spellchecking.h`
- **Purpose:** Declares KCM class interface and owned collaborators.
- **Important symbols/configuration:** `SonnetSpellCheckingModule : KCModule`, overrides `save/load/defaults`, private `stateChanged()`, `skeleton()` accessor.
- **Dependencies:** `KCModule`, forward declarations for Sonnet/KDE config classes and local data/skeleton classes.
- **Integration role:** Public contract for plugin implementation registered in factory.
- **Risks:** `m_settings` member is declared but not used in the provided implementation (possible stale field/maintenance smell).
- **Study notes:** Ownership appears centered on `SpellCheckingData` (`m_data`) and config manager (`m_managedConfig`).

## `sources/desktop/plasma-desktop/kcms/spellchecking/spellcheckingdata.cpp`
- **Purpose:** Implements `KCModuleData` wrapper that owns the settings skeleton and defines default-state logic.
- **Important symbols/configuration:** `autoRegisterSkeletons()`, `settings()`, `isDefaults()` override with normalized list comparisons + default language check.
- **Dependencies:** `KCModuleData`, `SpellCheckingSkeleton`, Sonnet default getters.
- **Integration role:** Supplies model/config backend to KCM and participates in KDE default/change tracking.
- **Risks:** Default evaluation depends on sorting/deduping; if semantics of duplicates/order become meaningful, this logic may mask differences.
- **Study notes:** `isDefaults()` extends base behavior rather than replacing it (`KCModuleData::isDefaults()` first).

## `sources/desktop/plasma-desktop/kcms/spellchecking/spellcheckingdata.h`
- **Purpose:** Declares `SpellCheckingData` data backend class for the KCM.
- **Important symbols/configuration:** `SpellCheckingData : KCModuleData`, `settings()`, `isDefaults()` override, `m_settings` pointer.
- **Dependencies:** local `kcmoduledata.h`, forward-declared `SpellCheckingSkeleton`.
- **Integration role:** Typed access point from KCM to configuration skeleton.
- **Risks:** Minimal; mostly structural.
- **Study notes:** Core behavior is in `.cpp`; header is straightforward glue.

## `sources/desktop/plasma-desktop/kcms/spellchecking/spellcheckingskeleton.cpp`
- **Purpose:** Implements config skeleton that maps Sonnet settings into KDE skeleton lifecycle (`usrRead`/`usrSave`).
- **Important symbols/configuration:**
  - In ctor, wraps `Sonnet::Settings` and registers managed items via `KPropertySkeletonItem` (`skipUppercase`, `autodetectLanguage`, `backgroundCheckerEnabled`, `checkerEnabledByDefault`, `skipRunTogether`).
  - `usrRead()` and `usrSave()` manually sync unmanaged fields: ignore list, preferred languages, default language.
  - `clients()` forwards backend availability info.
- **Dependencies:** `KCoreConfigSkeleton`, Sonnet `Settings`, `KPropertySkeletonItem`.
- **Integration role:** Central persistence adapter between KCM and Sonnet configuration store.
- **Risks:** `Sonnet::Settings::defauktSkipRunTogether()` spelling looks suspicious; verify API name to avoid compile/runtime breakage.
- **Study notes:** Clear split: some properties are skeleton-managed items; others are cached members synced in `usrRead/usrSave`.

## `sources/desktop/plasma-desktop/kcms/spellchecking/spellcheckingskeleton.h`
- **Purpose:** Declares the skeleton interface and stored fields for spell-check config.
- **Important symbols/configuration:** overrides `usrSave()`/`usrRead()`, getters/setters for `preferredLanguages`, `ignoreList`, `defaultLanguage`, and `clients()`.
- **Dependencies:** `KCoreConfigSkeleton`, forward-declared Sonnet classes.
- **Integration role:** Defines the data contract used by both `SpellCheckingData` and `SonnetSpellCheckingModule`.
- **Risks:** None obvious in header alone; correctness depends on `.cpp` synchronization logic.
- **Study notes:** API intentionally exposes both managed and unmanaged setting groups to higher layers.

