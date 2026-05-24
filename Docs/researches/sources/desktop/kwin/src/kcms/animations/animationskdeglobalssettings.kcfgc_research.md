# Research: sources/desktop/kwin/src/kcms/animations/animationskdeglobalssettings.kcfgc

Source group: `group-011259-737013b9ed76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/kcms/animations/CMakeLists.txt`
- **Purpose:** Build and register the Animations KCM (Qt/QML module) for KWin.
- **Important symbols/configuration:** `TRANSLATION_DOMAIN="kcm_animations"`, source set `kcm_animations_PART_SRCS`, `kcmutils_add_qml_kcm(...)`, `kconfig_add_kcfg_files(... GENERATE_MOC)`.
- **Dependencies:** Qt (`DBus`, `Quick`), KDE Frameworks (`ConfigGui`, `KCMUtils`, `KCMUtilsQuick`, `I18n`, `Service`), internal `kcmkwincommon`.
- **Integration role:** Connects codegen (`.kcfgc`) and links runtime libs needed by KCM UI + settings persistence + service lookup.
- **Risks:** Build/link failures if generated `AnimationsGlobalsSettings` or `kcmkwincommon` API changes; translation domain mismatch would break i18n extraction/use.
- **Study notes:** `kconfig_add_kcfg_files` implies generated class is part of ABI surface used in both `kcm.cpp` and `animationsdata.cpp`.

### FILE: `sources/desktop/kwin/src/kcms/animations/Messages.sh`
- **Purpose:** Extract translatable strings into POT for this KCM.
- **Important symbols/configuration:** `$XGETTEXT find . -name *.cpp -o -name *.qml -o $podir/kcm_animations.pot`.
- **Dependencies:** gettext tooling and KDE l10n env vars (`XGETTEXT`, `podir`).
- **Integration role:** Localization pipeline hook.
- **Risks:** Depends on shell/glob/find behavior; if source extensions expand, extraction may miss strings unless script updated.
- **Study notes:** Covers both C++ and QML text sources.

### FILE: `sources/desktop/kwin/src/kcms/animations/animationsdata.cpp`
- **Purpose:** `KCModuleData` backend to represent load/default-state logic for animation settings.
- **Important symbols/configuration:** `AnimationsData`, `m_animationsGlobalsSettings`, `EffectsModel::load()`, multiple `EffectsSubsetModel` instances keyed by exclusive groups and a whitelist.
- **Dependencies:** `AnimationsGlobalsSettings` (generated from kcfg), `EffectsModel`, `EffectsSubsetModel`, `KCModuleData`.
- **Integration role:** Supplies “represents defaults” logic across global duration factor + grouped effect subsets; bridges async model loading to KCM data lifecycle by reconnecting `loaded`.
- **Risks:** Hard-coded effect IDs/groups can drift from effect metadata; duplicated subset taxonomy with `AnimationsKCM` can diverge if edited in one place only.
- **Study notes:** Explicitly disconnects inherited `aboutToLoad` behavior and routes `EffectsModel::loaded` to `KCModuleData::loaded`.

### FILE: `sources/desktop/kwin/src/kcms/animations/animationsdata.h`
- **Purpose:** Declares `AnimationsData` and owned settings/model subset pointers.
- **Important symbols/configuration:** `AnimationsData : KCModuleData`, override `isDefaults()`.
- **Dependencies:** Qt object model + forward declarations for settings/model classes.
- **Integration role:** Type registered in plugin factory (`kcm.cpp`) to participate in KCM data flow.
- **Risks:** Raw-pointer members rely on QObject parent ownership; safe here but sensitive to constructor changes.
- **Study notes:** No save/load API here; role is mainly default-state aggregation for module infrastructure.

### FILE: `sources/desktop/kwin/src/kcms/animations/animationskdeglobalssettings.kcfg`
- **Purpose:** Schema for global animation speed persisted in `kdeglobals`.
- **Important symbols/configuration:** group `KDE`, entry `AnimationDurationFactor` (`Double`, default `1.0`, label “Animation speed”).
- **Dependencies:** KDE KConfigXT schema tooling.
- **Integration role:** Defines source of truth for generated `AnimationsGlobalsSettings` used by KCM/data classes.
- **Risks:** Global file key affects broader desktop behavior; schema/key renames require migration handling elsewhere.
- **Study notes:** Single-setting schema, intentionally minimal.

### FILE: `sources/desktop/kwin/src/kcms/animations/animationskdeglobalssettings.kcfgc`
- **Purpose:** Codegen config for KConfigXT class generation.
- **Important symbols/configuration:** `ClassName=AnimationsGlobalsSettings`, `Mutators=true`, `DefaultValueGetters=true`, `GenerateProperties=true`, `ParentInConstructor=true`, notifier `animationDurationFactor`, namespace `KWin`.
- **Dependencies:** `kconfig_add_kcfg_files` build step.
- **Integration role:** Produces QObject-friendly settings class consumed by QML/KCM bindings.
- **Risks:** Changing class/namespace/property options is source-breaking for existing C++/QML references.
- **Study notes:** `GenerateProperties` + notifier enable reactive UI updates.

### FILE: `sources/desktop/kwin/src/kcms/animations/effectssubsetmodel.cpp`
- **Purpose:** `QSortFilterProxyModel` that exposes filtered subsets of `EffectsModel` and supports per-subset defaults checks/reset.
- **Important symbols/configuration:** constructors for `ExclusiveGroupMode` and `WhitelistMode`; `filterAcceptsRow()` based on `ExclusiveRole` or `ServiceNameRole`; whitelist ordering via `lessThan()`.
- **Dependencies:** `EffectsModel` roles/APIs (`defaults`, `isDefaults`, role constants).
- **Integration role:** Core adapter used by KCM to present category-specific animation effect lists.
- **Risks:** Filtering/sorting correctness depends on stable role names and service IDs; whitelist lookup is linear (`indexOf/contains`) but list is small.
- **Study notes:** `sort(0)` is only invoked in whitelist mode to preserve curated order from `QStringList`.

### FILE: `sources/desktop/kwin/src/kcms/animations/effectssubsetmodel.h`
- **Purpose:** Public API for subset model behavior.
- **Important symbols/configuration:** `Mode` enum (`ExclusiveGroupMode`, `WhitelistMode`), `defaults()`, `isDefaults()`, overridden `filterAcceptsRow`/`lessThan`.
- **Dependencies:** Qt model framework and `EffectsModel` include.
- **Integration role:** Contract used by `AnimationsKCM` and `AnimationsData` for grouped effect handling.
- **Risks:** Member `m_excludeUnsupported` is currently unused in provided implementation (potential dead code / incomplete feature).
- **Study notes:** Comment typo `exlusiveGroup` indicates low-risk documentation drift.

### FILE: `sources/desktop/kwin/src/kcms/animations/kcm.cpp`
- **Purpose:** Main KCM controller: exposes settings/models to QML, handles load/save/defaults, and launches related Effects KCM.
- **Important symbols/configuration:** `K_PLUGIN_FACTORY_WITH_JSON(...)`, QML type registration for settings/model classes, buttons `Apply|Default|Help`, `updateNeedsSave()`, DBus `notifyChange` signal on save, `QProcess::startDetached("systemsettings", "kcm_kwin_effects")`.
- **Dependencies:** Qt (`DBus`, `Quick`, `Process`), KDE plugin/service APIs, generated `AnimationsGlobalsSettings`, `EffectsModel`, `EffectsSubsetModel`.
- **Integration role:** Entry point binding plugin metadata (`kcm_animations.json`) to runtime behavior and UI state synchronization.
- **Risks:** Hard-coded DBus notify args (`SettingsChanged`, category numeric `0`) may be semantically brittle; subset definitions duplicated with `AnimationsData`; launching external `systemsettings` assumes availability.
- **Study notes:** `needsSave` derives from global settings `isSaveNeeded()` OR model `needsSave()`, and defaults state aggregates all subsets plus global setting.

### FILE: `sources/desktop/kwin/src/kcms/animations/kcm.h`
- **Purpose:** Declares `AnimationsKCM` interface and QML-exposed properties/actions.
- **Important symbols/configuration:** `Q_PROPERTY` entries for each subset model; `Q_INVOKABLE` methods `configure`, `effectsKCMData`, `launchEffectsKCM`; slot overrides `load/save/defaults`.
- **Dependencies:** `KQuickConfigModule`, forward-declared settings/model classes.
- **Integration role:** Defines the API surface consumed by QML UI and System Settings module framework.
- **Risks:** API evolution (property renames/signature changes) will break QML bindings; raw pointers depend on QObject parenting discipline.
- **Study notes:** Clean separation: getters expose long-lived model pointers, mutation flows through slots/invokables.

### FILE: `sources/desktop/kwin/src/kcms/animations/kcm_animations.json`
- **Purpose:** Plugin metadata, discoverability, categorization, and localization payload for the Animations KCM.
- **Important symbols/configuration:** `KPlugin` block (`Name`, `Description`, `Icon`, `FormFactors`, `BugReportUrl`), `X-KDE-Keywords` (+ many translations), `X-KDE-OnlyShowOnQtPlatforms: ["wayland"]`, parent category `appearance`, weight `40`.
- **Dependencies:** KDE plugin metadata loader and System Settings catalog/search indexing.
- **Integration role:** Controls where/how the KCM appears, searchable terms, and platform gating.
- **Risks:** Very large keyword translation surface is maintenance-heavy; metadata inconsistency can hurt search relevance or module visibility.
- **Study notes:** Wayland-only visibility is an explicit product decision; not just runtime capability check.

