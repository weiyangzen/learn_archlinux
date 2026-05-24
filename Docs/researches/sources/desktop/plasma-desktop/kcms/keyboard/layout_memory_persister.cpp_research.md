# Research: sources/desktop/plasma-desktop/kcms/keyboard/layout_memory_persister.cpp

Source group: `group-011876-ee6ba24d6ac0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/keyboard/CMakeLists.txt`
- **Purpose:** Build orchestration for keyboard KCM, KDED daemon plugin, declarative QML module, and tests.
- **Important symbols/configuration:** `HAVE_XINPUT` option, `kded_keyboard` plugin target, `kcm_keyboard` QML KCM target, generated config (`config-keyboard.h`), generated KConfig classes.
- **Dependencies:** Qt (Concurrent/Widgets/Xml/GuiPrivate), KF6 modules, X11/XCB/XKB, `xkbregistry`, optional `X11::Xi`.
- **Integration role:** Central wiring point connecting daemon, UI, QML module, logging category export, and subdir `tastenbrett`.
- **Risks:** `if (X11_Xinput_FOUND)` block logs “not found” message while setting `HAVE_XINPUT ON` (message condition appears inverted/confusing).

### `sources/desktop/plasma-desktop/kcms/keyboard/Messages.sh`
- **Purpose:** Extract i18n strings into `kcm_keyboard.pot`.
- **Important symbols/configuration:** Uses `$XGETTEXT` over `*.cpp` and `*.qml`.
- **Dependencies:** gettext tooling and KDE translation pipeline variables (`$podir`).
- **Integration role:** Localization maintenance hook for this module.
- **Risks:** Simple `find` expression may include unintended paths if run from broader cwd.

### `sources/desktop/plasma-desktop/kcms/keyboard/README`
- **Purpose:** High-level architecture and rationale for replacing legacy keyboard components.
- **Important symbols/configuration:** Describes KDED responsibilities, DBus API (`org.kde.KXKB/kxkb` in doc), KCM/UI split, and hotplug behavior.
- **Dependencies:** X server state, global shortcuts, tray/icon integration, ISO/xkeyboard data sources.
- **Integration role:** Design intent reference for daemon/KCM/appet/widget ecosystem.
- **Risks:** Documentation appears older than current code naming (potential drift).

### `sources/desktop/plasma-desktop/kcms/keyboard/TODO`
- **Purpose:** Backlog of test, UX, performance, cleanup, and packaging tasks.
- **Important symbols/configuration:** Notes on XInput decoupling, caching, DBus client refactor, docs updates.
- **Dependencies:** Internal modules (`rules`, `iso_codes`, applet/tray), external packaging.
- **Integration role:** Signals known technical debt and planned improvements.
- **Risks:** Several long-standing TODOs in core behavior and cleanup areas.

### `sources/desktop/plasma-desktop/kcms/keyboard/bindings.cpp`
- **Purpose:** Defines global actions/shortcuts for layout switching.
- **Important symbols/configuration:** `KeyboardLayoutActionCollection`, default shortcuts `Meta+Alt+K/L`, per-layout shortcut actions with `layoutIndex` in `QAction::data`.
- **Dependencies:** `KActionCollection`, `KGlobalAccel`, `LayoutUnit`, `Flags`.
- **Integration role:** Shared shortcut/action layer used by KCM and daemon.
- **Risks:** Relies on action order (`action(0)`, `action(1)`); typo in method name `createLayoutShortcutActon` persists API-wide.

### `sources/desktop/plasma-desktop/kcms/keyboard/bindings.h`
- **Purpose:** Interface for keyboard action collection.
- **Important symbols/configuration:** Methods for toggle/last-used/layout shortcut load/save/reset.
- **Dependencies:** `KActionCollection`, forward-declared `LayoutUnit`.
- **Integration role:** Contract consumed by `ShortcutHelper` and `KeyboardDaemon`.
- **Risks:** Public typo `Acton` and action-order assumptions leak into API stability.

### `sources/desktop/plasma-desktop/kcms/keyboard/config-keyboard.h.cmake`
- **Purpose:** Generated compile-time feature header.
- **Important symbols/configuration:** `#cmakedefine01 HAVE_XINPUT`.
- **Dependencies:** CMake configure step.
- **Integration role:** Gates XInput code paths in `xinput_helper.cpp`.
- **Risks:** Build-time detection correctness depends on CMake logic quality.

### `sources/desktop/plasma-desktop/kcms/keyboard/flags.cpp`
- **Purpose:** Provides layout icon generation and short/long layout text.
- **Important symbols/configuration:** `KCountryFlagEmojiIconEngine`, icon cache `iconMap`, `getLongText()` via `Rules`.
- **Dependencies:** XKB rules metadata, `KeyboardConfig`, `LayoutUnit`.
- **Integration role:** User-facing labels/icons in KCM/OSD/actions.
- **Risks:** `getCountryFromLayoutName()` mostly passthrough (layout code != country code edge cases).

### `sources/desktop/plasma-desktop/kcms/keyboard/flags.h`
- **Purpose:** `Flags` QObject API exposed to C++/QML.
- **Important symbols/configuration:** `Q_INVOKABLE getIcon`, static text helpers.
- **Dependencies:** Qt icon/object stack, `LayoutUnit`/`KeyboardConfig`.
- **Integration role:** Shared presentation utility for keyboard layouts.
- **Risks:** Internal icon cache has unbounded growth by layout key (small in practice).

### `sources/desktop/plasma-desktop/kcms/keyboard/iso_codes.cpp`
- **Purpose:** Lazy-loads ISO code entries from XML in `iso-codes` data.
- **Important symbols/configuration:** `IsoCodesPrivate::buildIsoEntryList`, constants for ISO639-3 attributes.
- **Dependencies:** `QStandardPaths`, `QXmlStreamReader`, installed `xml/iso-codes`.
- **Integration role:** Metadata provider for language/code lookups.
- **Risks:** Linear search in `getEntry`; failure modes only logged (no structured error propagation).

### `sources/desktop/plasma-desktop/kcms/keyboard/iso_codes.h`
- **Purpose:** Types and API for ISO entry lookup.
- **Important symbols/configuration:** `IsoCodeEntry` map type, `getEntryList()`, `getEntry()`.
- **Dependencies:** Qt containers/strings.
- **Integration role:** Abstraction over iso-codes dataset.
- **Risks:** Raw pointer return from `getEntry()` tied to internal list lifetime.

### `sources/desktop/plasma-desktop/kcms/keyboard/kcm_keyboard.cpp`
- **Purpose:** Main KCM controller for keyboard settings in QML System Settings.
- **Important symbols/configuration:** `KeyboardSettingsData`, `KeyboardConfig`, `UserLayoutModel`, `ShortcutHelper`, `XkbOptionsModel`; `save/load/defaults`.
- **Dependencies:** KCM framework, DBus, global accel, X11 helper, preview launcher.
- **Integration role:** Mediates UI models, config persistence, and shortcut/xkb option synchronization.
- **Risks:** `configureLayoutsChanged` appends current layouts without obvious dedup/clear; `isDefaults()` logic uses OR and mixed comparisons (review for intent).

### `sources/desktop/plasma-desktop/kcms/keyboard/kcm_keyboard.h`
- **Purpose:** Public KCM class definition and QML-exposed properties.
- **Important symbols/configuration:** Q_PROPERTY exports for settings/models, `hasAccentSupport`, `requestPreview`.
- **Dependencies:** `KQuickManagedConfigModule`.
- **Integration role:** QML boundary for keyboard settings page.
- **Risks:** None obvious beyond correctness of overridden `isDefaults/isSaveNeeded` semantics.

### `sources/desktop/plasma-desktop/kcms/keyboard/kcm_keyboard.json`
- **Purpose:** Plugin metadata for the KCM (name, description, keywords, category).
- **Important symbols/configuration:** `KPlugin`, `OnlyShowIn`, `X-DocPath`, extensive localized keywords.
- **Dependencies:** KDE plugin metadata loader/search indexing.
- **Integration role:** Discoverability and registration in System Settings.
- **Risks:** Very large keyword tables are maintenance-heavy; translation drift possible.

### `sources/desktop/plasma-desktop/kcms/keyboard/kcmmain.cpp`
- **Purpose:** KPlugin factory entry point.
- **Important symbols/configuration:** `K_PLUGIN_FACTORY_WITH_JSON(..., "kcm_keyboard.json", registerPlugin<KCMKeyboard>(); registerPlugin<KeyboardSettingsData>();)`.
- **Dependencies:** KDE plugin factory macros.
- **Integration role:** Runtime construction of KCM and generated settings data class.
- **Risks:** Minimal; tightly macro-driven.

### `sources/desktop/plasma-desktop/kcms/keyboard/kded_keyboard.json`
- **Purpose:** KDED plugin metadata for keyboard daemon.
- **Important symbols/configuration:** Autoload enabled, load-on-demand false, phase 2, Qt platform restricted to `xcb`.
- **Dependencies:** KDED plugin manager/session startup.
- **Integration role:** Ensures daemon starts automatically on X11 sessions.
- **Risks:** Explicit `xcb` platform restriction means no Wayland daemon behavior via this plugin.

### `sources/desktop/plasma-desktop/kcms/keyboard/keyboard_config.cpp`
- **Purpose:** Core in-memory config model for layouts, switching policy, and save/load/defaults.
- **Important symbols/configuration:** `switchingPolicyNames` map, `NO_LOOPING=-1`, layout serialization lists.
- **Dependencies:** `KeyboardSettings`, `LayoutUnit`, `X11Helper`, `xkb_rules`.
- **Integration role:** Shared config object between KCM and daemon logic.
- **Risks:** `policyFromString()` dereferences `find_if` result without fallback if string is unknown.

### `sources/desktop/plasma-desktop/kcms/keyboard/keyboard_config.h`
- **Purpose:** API definition for keyboard config model.
- **Important symbols/configuration:** `SwitchingPolicy` enum, layout accessors, save/load/defaults slots.
- **Dependencies:** Qt object model.
- **Integration role:** Contract for both KCM and KDED components.
- **Risks:** Header declares `defaultLayouts()/extraLayouts()` names not shown in cpp (actual methods are `getDefaultLayouts/getExtraLayouts`), worth consistency check.

### `sources/desktop/plasma-desktop/kcms/keyboard/keyboard_daemon.cpp`
- **Purpose:** KDED daemon implementing runtime keyboard management and DBus API.
- **Important symbols/configuration:** DBus service `org.kde.keyboard` object `/Layouts`; shortcut registration; XInput/XKB event listeners; layout memory restore/save.
- **Dependencies:** KDED, DBus, global accel, X11/XInput/XKB helpers, config watcher.
- **Integration role:** Runtime authority for layout switching, hotplug reconfiguration, and emitting layout signals.
- **Risks:** Complex index remapping for looped/extra layouts is error-prone; service/API naming differs from README’s legacy names.

### `sources/desktop/plasma-desktop/kcms/keyboard/keyboard_daemon.h`
- **Purpose:** Daemon class declaration with DBus-scriptable slots/signals.
- **Important symbols/configuration:** `Q_CLASSINFO("D-Bus Interface", "org.kde.KeyboardLayouts")`, scripted switch/get/set methods.
- **Dependencies:** `KDEDModule`, `KConfigWatcher`, helper classes.
- **Integration role:** DBus-facing interface boundary.
- **Risks:** Statefulness (`lastUsedLayout`, `layoutMemory`) means ordering/race issues must be handled carefully.

### `sources/desktop/plasma-desktop/kcms/keyboard/keyboard_hardware.cpp`
- **Purpose:** Applies keyboard hardware settings (repeat mode/rate, NumLock) from `kcminputrc`.
- **Important symbols/configuration:** defaults `RepeatDelay=600`, `RepeatRate=25.0`; tri-state NumLock handling.
- **Dependencies:** X11/XKB, `KModifierKeyInfo`, `KSharedConfig`.
- **Integration role:** Called by daemon during keyboard configuration.
- **Risks:** X11-specific and uses private Qt X11 APIs; no Wayland path.

### `sources/desktop/plasma-desktop/kcms/keyboard/keyboard_hardware.h`
- **Purpose:** Declares `init_keyboard_hardware()`.
- **Integration role:** Lightweight bridge between daemon and hardware init implementation.
- **Risks:** Minimal.

### `sources/desktop/plasma-desktop/kcms/keyboard/keyboardmiscsettings.kcfg`
- **Purpose:** KConfigXT schema for keyboard repeat/NumLock hardware settings (`kcminputrc`).
- **Important symbols/configuration:** `keyboardRepeat`, `numLock`, `repeatDelay`, `repeatRate`; defaults and min/max constraints.
- **Dependencies:** KConfigXT generation, runtime env (`QT_IM_MODULE`) for default mode.
- **Integration role:** Backing store for KCM misc settings.
- **Risks:** Tooltip for `repeatDelay` contains duplicated sentence.

### `sources/desktop/plasma-desktop/kcms/keyboard/keyboardmiscsettings.kcfgc`
- **Purpose:** KConfigXT codegen config for `KeyboardMiscSettings`.
- **Important symbols/configuration:** `GenerateProperties=true`, selected notifier list.
- **Dependencies:** KConfigXT build step.
- **Integration role:** Produces typed settings class used by KCM.
- **Risks:** Notifier list is selective; missing notifier declarations could hide change signals.

### `sources/desktop/plasma-desktop/kcms/keyboard/keyboardmodel.cpp`
- **Purpose:** Flat list model of keyboard hardware models (vendor + description + name).
- **Important symbols/configuration:** Roles `DescriptionRole`, `NameRole`; data sourced from `Rules::self().modelInfos`.
- **Dependencies:** `xkb_rules`, `KLocalizedString`.
- **Integration role:** QML model for selecting keyboard model.
- **Risks:** Model snapshots `Rules::self()` static data; no dynamic refresh path.

### `sources/desktop/plasma-desktop/kcms/keyboard/keyboardmodel.h`
- **Purpose:** QML-exposed list model class declaration.
- **Important symbols/configuration:** `QML_ELEMENT`, roles enum.
- **Dependencies:** Qt model/QML registration.
- **Integration role:** UI data source contract.
- **Risks:** Minimal.

### `sources/desktop/plasma-desktop/kcms/keyboard/keyboardsettings.kcfg`
- **Purpose:** Primary layout settings schema in `kxkbrc`.
- **Important symbols/configuration:** `layoutList`, `variantList`, `displayNames`, `layoutLoopCount`, `keyboardModel`, `xkbOptions`, `switchMode`, `configureLayouts`.
- **Dependencies:** KConfigXT, setxkbmap-compatible string-list formatting constraints.
- **Integration role:** Canonical persisted state for daemon and KCM layout behavior.
- **Risks:** Single-empty-string serialization caveat is critical and handled manually elsewhere.

### `sources/desktop/plasma-desktop/kcms/keyboard/keyboardsettings.kcfgc`
- **Purpose:** KConfigXT codegen config for `KeyboardSettings`.
- **Important symbols/configuration:** `Mutators`, `DefaultValueGetters`, `GenerateProperties`, `Notifiers=true`.
- **Dependencies:** KConfigXT generation.
- **Integration role:** Generates strongly-typed settings wrapper used widely.
- **Risks:** Minimal.

### `sources/desktop/plasma-desktop/kcms/keyboard/layout_memory.cpp`
- **Purpose:** Tracks per-window/per-app/per-desktop layout state and restores on focus/desktop changes.
- **Important symbols/configuration:** `layoutMap` keyed by context string, policy-dependent listeners, map reset behavior on external layout-map changes.
- **Dependencies:** KX11Extras/KWindowInfo, `KeyboardConfig`, X11/XKB helpers.
- **Integration role:** Implements non-global switching policies at runtime.
- **Risks:** Heuristic clearing/rebuilding of map can drop state after external modifications; window-type filtering may miss edge cases.

### `sources/desktop/plasma-desktop/kcms/keyboard/layout_memory.h`
- **Purpose:** Declaration for layout memory manager.
- **Important symbols/configuration:** slots for layout/window/desktop changes, friend `LayoutMemoryPersister`.
- **Dependencies:** `KeyboardConfig`, `LayoutSet`.
- **Integration role:** Shared mutable state between daemon runtime and persister.
- **Risks:** Direct friendship exposes internals; keying by QString for WId/application contexts is fragile by design.

### `sources/desktop/plasma-desktop/kcms/keyboard/layout_memory_persister.cpp`
- **Purpose:** Serialize/deserialize layout memory to XML session file.
- **Important symbols/configuration:** XML schema (`LayoutMap`, version `1.0`, `SwitchMode`, item attrs), file path `/keyboard/session/layout_memory.xml`.
- **Dependencies:** `QStandardPaths`, DOM writer + stream reader, `KeyboardConfig`.
- **Integration role:** Persists global/app/desktop memory across sessions (except window mode).
- **Risks:** Strict XML/schema validation rejects mismatched switch mode/version; uses DOM despite TODO; partial write failures remove file.

### `sources/desktop/plasma-desktop/kcms/keyboard/layout_memory_persister.h`
- **Purpose:** Persister interface.
- **Important symbols/configuration:** `save/restore`, file-specific helpers, `globalLayout`.
- **Dependencies:** `LayoutMemory`, `LayoutUnit`.
- **Integration role:** Used in daemon ctor/dtor for session continuity.
- **Risks:** Persistence disabled in window mode by design (documented behavior tradeoff).

### `sources/desktop/plasma-desktop/kcms/keyboard/layoutmodel.cpp`
- **Purpose:** Flat layout+variant catalog model for selection/search UI.
- **Important symbols/configuration:** Precomputed `m_data` rows from `Rules::self().layoutInfos`; roles for short name/description/variant.
- **Dependencies:** `xkb_rules`.
- **Integration role:** Source model for layout pickers and `LayoutSearchModel`.
- **Risks:** Typo in role name `DescripionRole` duplicated across code; static snapshot only.

### `sources/desktop/plasma-desktop/kcms/keyboard/layoutmodel.h`
- **Purpose:** QML list model declaration for layouts/variants.
- **Important symbols/configuration:** `Data` struct, role enum, `QML_ELEMENT`.
- **Dependencies:** Qt model/QML integration.
- **Integration role:** UI data contract for layout selection.
- **Risks:** Same `DescripionRole` typo baked into API.

### `sources/desktop/plasma-desktop/kcms/keyboard/layoutnames.cpp`
- **Purpose:** DBus marshalling for `LayoutNames`.
- **Important symbols/configuration:** `qDBusRegisterMetaType`, `operator<<`/`operator>>`.
- **Dependencies:** Qt DBus metatype system.
- **Integration role:** Enables daemon `QList<LayoutNames>` DBus transfer.
- **Risks:** Structure order must stay stable for compatibility.

### `sources/desktop/plasma-desktop/kcms/keyboard/layoutnames.h`
- **Purpose:** Defines DBus-transferred layout name struct.
- **Important symbols/configuration:** `shortName`, `displayName`, `longName`; metatype declaration.
- **Dependencies:** Qt metatype and DBus argument operators.
- **Integration role:** DBus payload type for layout lists.
- **Risks:** No versioning in struct shape.

### `sources/desktop/plasma-desktop/kcms/keyboard/layoutsearchmodel.cpp`
- **Purpose:** Proxy model adding fuzzy-match score role for layout search.
- **Important symbols/configuration:** Dynamic `m_searchScoreRole`, `KFuzzyMatcher::match`, concatenated full-name string.
- **Dependencies:** `QSortFilterProxyModel`, `KFuzzyMatcher`, `LayoutModel` roles.
- **Integration role:** Search/ranking layer atop `LayoutModel`.
- **Risks:** `filterAcceptsRow()` returns `true` before matching logic (dead code, no filtering currently).

### `sources/desktop/plasma-desktop/kcms/keyboard/layoutsearchmodel.h`
- **Purpose:** Search proxy class declaration with `searchString` property.
- **Important symbols/configuration:** `setSearchString(QStringView)`, overridden data/filter/roles.
- **Dependencies:** Qt proxy model.
- **Integration role:** Exposed to QML/consumers for search behavior.
- **Risks:** `m_searchScoreRole` depends on `sourceModelChanged`; invalid source timing could cause undefined role value until set.

### `sources/desktop/plasma-desktop/kcms/keyboard/shortcuthelper.cpp`
- **Purpose:** KCM helper around global shortcuts for toggle and last-used actions.
- **Important symbols/configuration:** defaults `Meta+Alt+K/L`, `load/save/defaults`, `isSaveNeeded/isDefaults`.
- **Dependencies:** `KGlobalAccel`, `KeyboardLayoutActionCollection`.
- **Integration role:** Bridges editable UI state to global accel backend.
- **Risks:** `isDefaults()` uses OR, so one default shortcut makes whole helper “defaults” (may be unintended).

### `sources/desktop/plasma-desktop/kcms/keyboard/shortcuthelper.h`
- **Purpose:** QObject API for shortcut state and persistence hooks.
- **Important symbols/configuration:** properties `alternativeShortcut`, `lastUsedShortcut`.
- **Dependencies:** Qt object/property system.
- **Integration role:** QML/C++ binding layer in KCM.
- **Risks:** Public method name typo `actionColletion()` propagated.

### `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett.cpp`
- **Purpose:** Locates and launches external keyboard preview tool.
- **Important symbols/configuration:** `path()`, `exists()`, `launch()` with `--model/--layout/--variant/--options`.
- **Dependencies:** `QStandardPaths`, `QProcess`, app environment paths.
- **Integration role:** Optional preview feature invoked from KCM.
- **Risks:** Uses `qDebug()` for args; no explicit error reporting when detached launch fails.

### `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett.h`
- **Purpose:** Static helper interface for preview executable.
- **Important symbols/configuration:** path/exists/launch static methods.
- **Integration role:** Keeps preview invocation isolated from KCM logic.
- **Risks:** Minimal.

### `sources/desktop/plasma-desktop/kcms/keyboard/types.h`
- **Purpose:** QML foreign-type registration for `Flags` and `LayoutSearchModel`.
- **Important symbols/configuration:** `QML_NAMED_ELEMENT`, `QML_SINGLETON`, `QML_FOREIGN`.
- **Dependencies:** Qt QML registration macros.
- **Integration role:** Declarative module export surface (`kcm_keyboard_declarative`).
- **Risks:** Registration naming collisions possible if duplicated elsewhere.

### `sources/desktop/plasma-desktop/kcms/keyboard/userlayoutmodel.cpp`
- **Purpose:** Editable model of user-selected layouts, variants, display names, and per-layout shortcuts.
- **Important symbols/configuration:** roles for layout/variant/name/display/shortcut; mutation methods `addLayout/remove/move/setSingleLayout`.
- **Dependencies:** `KeyboardConfig`, `Rules`, `LayoutUnit`.
- **Integration role:** Core mutable layout list model in KCM.
- **Risks:** `DisplayName` forcibly truncated to 3 chars; hidden UX constraint could surprise users.

### `sources/desktop/plasma-desktop/kcms/keyboard/userlayoutmodel.h`
- **Purpose:** Declaration of editable user layout model.
- **Important symbols/configuration:** invokable mutation methods for QML.
- **Dependencies:** Qt model.
- **Integration role:** UI edit surface for layout list.
- **Risks:** No explicit bounds checks on some invokable indices beyond model methods’ internal assumptions.

### `sources/desktop/plasma-desktop/kcms/keyboard/workspace_options.kcfgc`
- **Purpose:** Generates `WorkspaceOptions` wrapper from shared plasmasettings schema.
- **Important symbols/configuration:** `TranslationDomain=kcm_workspace`, `Mutators=osdKbdLayoutChangedEnabled`.
- **Dependencies:** External schema `../workspaceoptions/workspaceoptions_plasmasettings.kcfg`.
- **Integration role:** Connects keyboard KCM to workspace-level OSD option.
- **Risks:** Cross-module relative schema path coupling.

### `sources/desktop/plasma-desktop/kcms/keyboard/x11_helper.cpp`
- **Purpose:** Low-level X11/XKB operations: capability checks, group switch/get, layout list parsing, event notifier.
- **Important symbols/configuration:** `MAX_GROUP_COUNT=4`, `_XKB_RF_NAMES_PROP_ATOM` parsing, `XEventNotifier`, `LayoutUnit` parsing/formatting.
- **Dependencies:** X11/XKB/XCB, Qt X11 extras/private APIs.
- **Integration role:** Foundational backend for daemon, config model, and UI-derived runtime reads.
- **Risks:** X11-only path; parsing root-window property is brittle to malformed server data.

### `sources/desktop/plasma-desktop/kcms/keyboard/x11_helper.h`
- **Purpose:** Declares X11 helper, event notifier, and layout data structures (`LayoutUnit`, `LayoutSet`, `XkbConfig`).
- **Important symbols/configuration:** `LayoutUnit::MAX_LABEL_LENGTH`, `FetchType`, equality semantics ignoring display/shortcut.
- **Dependencies:** Qt, XCB/X11 headers (including keyword macro workaround).
- **Integration role:** Shared core types across most keyboard module files.
- **Risks:** `LayoutUnit::operator==` intentionally ignores display/shortcut; callers must account for that.

### `sources/desktop/plasma-desktop/kcms/keyboard/xinput_helper.cpp`
- **Purpose:** Extends event notifier with XInput device hotplug detection and debounced keyboard/pointer signals.
- **Important symbols/configuration:** `HAVE_XINPUT` compile gate, timers (500ms), device-type detection via `XListInputDevices`.
- **Dependencies:** XInput (optional), X11, Qt timers/event loop.
- **Integration role:** Triggers daemon reconfiguration when keyboards/pointers appear.
- **Risks:** Without XInput, warning says config may reset on hotplug; device-name heuristics (`isRealKeyboard`) are brittle.

### `sources/desktop/plasma-desktop/kcms/keyboard/xinput_helper.h`
- **Purpose:** XInput-aware notifier declaration.
- **Important symbols/configuration:** signals `newKeyboardDevice/newPointerDevice`, override hooks.
- **Dependencies:** `XEventNotifier`.
- **Integration role:** Consumed by daemon listener registration.
- **Risks:** Lifetime/state management of `Display*` and timers relies on correct start/stop lifecycle.

### `sources/desktop/plasma-desktop/kcms/keyboard/xkb_helper.cpp`
- **Purpose:** Executes `setxkbmap`/`xmodmap` to apply model/layout/option configuration.
- **Important symbols/configuration:** executable discovery caching, `runConfigLayoutCommand`, explicit `-option ""` reset behavior.
- **Dependencies:** External binaries `setxkbmap` and `xmodmap`, `KeyboardConfig`, X11 helper.
- **Integration role:** Command-level applicator used by daemon/layout memory flows.
- **Risks:** Runtime depends on external tools availability; command execution failures only logged and return bool.

### `sources/desktop/plasma-desktop/kcms/keyboard/xkb_helper.h`
- **Purpose:** Public static API for keyboard layout/config application.
- **Important symbols/configuration:** overloads for full config vs explicit layout list.
- **Integration role:** Thin abstraction over setxkbmap orchestration.
- **Risks:** Minimal.

### `sources/desktop/plasma-desktop/kcms/keyboard/xkb_rules.cpp`
- **Purpose:** Loads and post-processes XKB registry models/layouts/options and translates descriptions.
- **Important symbols/configuration:** singleton `Rules::self()`, rxkb log handler, `postProcess()`, language support helpers.
- **Dependencies:** `xkbcommon` registry (`rxkb_*`), KDE i18n (`xkeyboard-config` domain).
- **Integration role:** Canonical metadata source for layout/model/option UIs and labels.
- **Risks:** Singleton static snapshot means metadata not refreshed at runtime; translation assumptions tied to upstream escaping behavior.

### `sources/desktop/plasma-desktop/kcms/keyboard/xkb_rules.h`
- **Purpose:** Metadata structs and query helpers for XKB rules.
- **Important symbols/configuration:** `LayoutInfo/VariantInfo/ModelInfo/OptionGroupInfo/OptionInfo`, `findByName`.
- **Dependencies:** Qt containers and `std::optional`.
- **Integration role:** Shared typed model used across KCM and helper code.
- **Risks:** `findByName` takes list by value (copy cost) and returns copies in optionals.

### `sources/desktop/plasma-desktop/kcms/keyboard/xkboptionsmodel.cpp`
- **Purpose:** Tree model for XKB option groups/options with check/radio semantics and selection editing.
- **Important symbols/configuration:** parent/child indexing with `internalId` encoding, roles (`checked/name/description/type`), `populateWithCurrentXkbOptions`.
- **Dependencies:** `Rules`, `X11Helper`, `KWindowSystem`, regex matching.
- **Integration role:** Advanced options editor model in KCM.
- **Risks:** `navigateToGroup` distance/end check is weak (`index != -1`); parent/index encoding uses magic `100`, potentially brittle.

### `sources/desktop/plasma-desktop/kcms/keyboard/xkboptionsmodel.h`
- **Purpose:** Declaration of XKB options tree model API.
- **Important symbols/configuration:** invokables `getShortcutName`, `clearXkbGroup`, `navigateToGroup`; signal `navigateTo`.
- **Dependencies:** Qt item model.
- **Integration role:** QML-facing model contract for advanced keyboard options UI.
- **Risks:** Correctness depends heavily on synchronized role/index semantics from cpp.



