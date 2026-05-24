# Research: sources/desktop/kwin/src/kcms/effects/effectsfilterproxymodel.cpp

Source group: `group-011267-46e96f8e98de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/kcms/effects/CMakeLists.txt`
- **Purpose:** Builds and installs the Desktop Effects KCM module (`kcm_kwin_effects`) and its KNewStuff config file.
- **Important symbols/config:** `TRANSLATION_DOMAIN="kcm_kwin_effects"`, source list `kcm_kwin_effects_PART_SRCS`, `kcmutils_add_qml_kcm(...)`, install of `kwineffect.knsrc` to `${KDE_INSTALL_KNSRCDIR}`.
- **Dependencies:** Qt (`DBus`, `Quick`), KF6 (`KCMUtils`, `I18n`, `KCMUtilsQuick`, `XmlGui`), and local `kcmkwincommon`.
- **Integration role:** Declares this KCM as a QML-based KDE control module and wires packaging/runtime deps.
- **Risks:** `KF6::KCMUtils` is linked twice (likely harmless but noisy); dependency drift here can break plugin loading.
- **Study notes:** Entry point for build/link troubleshooting and install-path verification.

### FILE: `sources/desktop/kwin/src/kcms/effects/Messages.sh`
- **Purpose:** Extracts translatable strings from `*.cpp` and `*.qml` into `kcm_kwin_effects.pot`.
- **Important symbols/config:** `$XGETTEXT`, `find . -name \*.cpp -o -name \*.qml`, output `$podir/kcm_kwin_effects.pot`.
- **Dependencies:** KDE i18n tooling environment variables and gettext toolchain.
- **Integration role:** Keeps translation catalog in sync with UI/source changes.
- **Risks:** `find` expression precedence can be fragile if extended; relies on environment-provided tooling.
- **Study notes:** Useful when adding UI strings or debugging missing translations.

### FILE: `sources/desktop/kwin/src/kcms/effects/desktopeffectsdata.cpp`
- **Purpose:** Implements `DesktopEffectsData` state provider for KCM data lifecycle/default-state checks.
- **Important symbols/config:** `m_model = new EffectsModel(this)`, reconnecting `loaded` signal, exclusion lists via `setExcludeExclusiveGroups(...)` and `setExcludeEffects(...)`, immediate `m_model->load()`.
- **Dependencies:** `KCModuleData`, local `EffectsModel`.
- **Integration role:** Supplies backend data object registered in plugin factory and used by KCM framework for state/default semantics.
- **Risks:** Explicit `disconnect(this, &KCModuleData::aboutToLoad, ...)` changes default lifecycle behavior; exclusion list must stay consistent with sibling modules (`kcm_animations`).
- **Study notes:** Compare exclusion policy with `kcm.cpp`; there is a mismatch (`fadingpopups` here vs `slidingnotifications` additionally in KCM).

### FILE: `sources/desktop/kwin/src/kcms/effects/desktopeffectsdata.h`
- **Purpose:** Declares `DesktopEffectsData` as a `KCModuleData` subclass.
- **Important symbols/config:** override `isDefaults()`, private `EffectsModel *m_model`.
- **Dependencies:** Qt `QObject`, KDE `KCModuleData`, forward-declared `EffectsModel`.
- **Integration role:** Defines the data component API consumed by plugin registration.
- **Risks:** Raw pointer ownership is implicit but safe via parented QObject construction.
- **Study notes:** Minimal interface; behavior is concentrated in `.cpp`.

### FILE: `sources/desktop/kwin/src/kcms/effects/effectsfilterproxymodel.cpp`
- **Purpose:** Filters effects list by text query and support status for UI presentation.
- **Important symbols/config:** properties `m_query`, `m_excludeUnsupported` (default true), `filterAcceptsRow(...)` checks `NameRole`, `DescriptionRole`, `CategoryRole`, and `SupportedRole`.
- **Dependencies:** `QSortFilterProxyModel`, local `EffectsModel` role enum contract.
- **Integration role:** Exposed to QML to provide searchable/filterable view of effects model.
- **Risks:** Depends on source model providing expected roles; if role names/ids change, filter silently degrades.
- **Study notes:** Case-insensitive substring matching across three fields; unsupported effects hidden by default.

### FILE: `sources/desktop/kwin/src/kcms/effects/effectsfilterproxymodel.h`
- **Purpose:** Declares proxy model API and QML-facing properties.
- **Important symbols/config:** `Q_PROPERTY` for `sourceModel`, `query`, `excludeUnsupported`; `queryChanged` and `excludeUnsupportedChanged` signals.
- **Dependencies:** Qt model/view framework.
- **Integration role:** QML-bindable adapter between raw effects model and UI filtering controls.
- **Risks:** No custom sort behavior, only filter override; callers may assume sorted output.
- **Study notes:** `Q_DISABLE_COPY` prevents accidental copies of model objects.

### FILE: `sources/desktop/kwin/src/kcms/effects/kcm.cpp`
- **Purpose:** Implements the Desktop Effects KCM controller (`DesktopEffectsKCM`).
- **Important symbols/config:** plugin factory macro registers both `DesktopEffectsKCM` and `DesktopEffectsData`; registers QML type `EffectsFilterProxyModel`; manages KCM buttons/state (`Apply|Default|Help`, `needsSave`, `representsDefaults`); model actions `load/save/defaults/configure`.
- **Dependencies:** `KQuickConfigModule`, `KPluginFactory`, `KLocalizedString`, local `EffectsModel`, `DesktopEffectsData`, proxy model.
- **Integration role:** Main runtime bridge between System Settings UI, QML, and effect model operations.
- **Risks:** Exclusion list differs from `DesktopEffectsData` (`slidingnotifications` present only here), creating potential state/UI inconsistency. Reload-on-GHNS uses `KeepDirty`, so conflict handling depends on `EffectsModel` internals.
- **Study notes:** `configure(pluginId, context)` delegates plugin-specific config dialogs via model index lookup.

### FILE: `sources/desktop/kwin/src/kcms/effects/kcm.h`
- **Purpose:** Declares KCM class interface and QML-exposed `effectsModel`.
- **Important symbols/config:** `Q_PROPERTY(QAbstractItemModel *effectsModel CONSTANT)`, slots `load/save/defaults`, GHNS hook, plugin configure API.
- **Dependencies:** `KQuickConfigModule`, Qt model and `QQuickItem` usage via method signature.
- **Integration role:** Public contract for QML/System Settings host.
- **Risks:** Constant property assumes model lifetime stability (satisfied by constructor allocation).
- **Study notes:** Save/default lifecycle funnels through `EffectsModel`.

### FILE: `sources/desktop/kwin/src/kcms/effects/kcm_kwin_effects.json`
- **Purpose:** Metadata manifest for KDE plugin discovery, categorization, localization, and platform gating.
- **Important symbols/config:** `KPlugin` block (name/description/translations), `X-DocPath`, extensive `X-KDE-Keywords` (localized search terms), `X-KDE-OnlyShowOnQtPlatforms: ["wayland"]`, parent category `windowmanagement`, weight `30`.
- **Dependencies:** KDE plugin metadata parser and System Settings indexing/search.
- **Integration role:** Controls how/where the module appears in settings and help/search systems.
- **Risks:** Very large localized keyword surface can accumulate stale terms; platform restriction means module visibility differs by backend.
- **Study notes:** Key file for UX discoverability and module placement, not runtime effect logic.

### FILE: `sources/desktop/kwin/src/kcms/effects/kwineffect.knsrc`
- **Purpose:** KNewStuff configuration enabling downloadable KWin effects content.
- **Important symbols/config:** `ProvidersUrl=https://autoconfig.kde.org/ocs/providers.xml`, `Categories=KWin Effects Plasma 6`, `ContentWarning=Executables`, `KPackageStructure=KWin/Effect`, `Uncompress=kpackage`.
- **Dependencies:** KDE KNewStuff/OCS infrastructure and KPackage.
- **Integration role:** Connects the KCM to remote effect content catalogs and package install flow.
- **Risks:** Remote provider availability/trust and executable content warning imply security/review considerations.
- **Study notes:** Installed by CMake into KDE knsrc directory; essential for “Get New Effects” style workflows.

