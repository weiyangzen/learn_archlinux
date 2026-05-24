# Research: sources/desktop/plasma-workspace/shell/scripting/scriptengine_v1.cpp

Source group: `group-013147-e385aad1f45c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/shell/scripting/appinterface.cpp`
- **Purpose:** Implements top-level scripting-facing environment info and controls (screens, theme, locale, lock state, plugin catalogs, battery presence).
- **Important symbols/config:** `AppInterface`, `screenGeometry()`, `activityIds()`, `panelIds()`, `known*Types()`, `lockCorona()`, `sleep()` (deprecated no-op), `PLASMA_DESKTOP_SCRIPTING_VERSION`.
- **Dependencies:** `ScriptEngine`, `Plasma::Corona/Containment/Theme/PluginLoader`, `Solid::Device/Battery`, Qt JS bridging (`QJSValue`).
- **Integration role:** Backing object for global script properties/functions exposed by `ScriptEngine::setupEngine()`.
- **Risks:** `QList<int>` stores IDs from `uint` (`FIXME` overflow risk); `sleep()` behavior changed to no-op (scripts expecting delay semantics may break); cached `m_knownWidgets` may stale if plugins change during runtime.
- **Study notes:** Battery detection intentionally requires both `PrimaryBattery` and `isPowerSupply()` to avoid false positives.

## `sources/desktop/plasma-workspace/shell/scripting/appinterface.h`
- **Purpose:** Declares JS-exposed application interface API as a `QObject` with many `Q_PROPERTY` values.
- **Important symbols/config:** `locked`, `hasBattery`, `screenCount`, `activityIds`, `panelIds`, `known*Types`, `theme`, locale/language fields; slots `screenGeometry`, `lockCorona`, `sleep`.
- **Dependencies:** Forward-declared `ScriptEngine`, `Plasma::Theme`.
- **Integration role:** Contract used by `ScriptEngine` to surface shell/system state into JS global scope.
- **Risks:** `Q_PROPERTY(bool multiheadScreen READ multihead)` appears inconsistent with `multiheadScreen()` method signature (`int`) and likely a property wiring bug.
- **Study notes:** Emits `print(QString)` signal, connected by engine for script logging path.

## `sources/desktop/plasma-workspace/shell/scripting/applet.cpp`
- **Purpose:** Base wrapper for configurable Plasma applets/containments in scripting API, handling config groups and config write/reload lifecycle.
- **Important symbols/config:** `setCurrentConfigGroup`, `readConfig/writeConfig`, global config variants, `reloadConfigIfNeeded`, `setLocked/locked`; `Private::configDirty`, `inWallpaperConfig`.
- **Dependencies:** `Plasma::Applet/Containment/Corona`, `KConfigGroup`, `KConfigLoader`, `QQmlPropertyMap`.
- **Integration role:** Superclass for `Widget` and `Containment`; centralizes configuration I/O and post-write sync behavior.
- **Risks:** Wallpaper config path uses property-cast assumptions (`wallpaperGraphicsObject` -> `QQmlPropertyMap`); frequent writes rely on caller eventually triggering reload/destruction to flush behavior.
- **Study notes:** Config-scheme path updates `KConfigSkeletonItem` then save/read to refresh loaded state before emitting `configChanged()`.

## `sources/desktop/plasma-workspace/shell/scripting/applet.h`
- **Purpose:** Declares abstract script wrapper for applet-like entities with shared config APIs.
- **Important symbols/config:** Virtual `applet()`, config group navigation, global config APIs, `reloadConfig`, lock/version helpers.
- **Dependencies:** Qt object/JS types, `KConfigGroup`, forward `Plasma::Applet`.
- **Integration role:** Foundation type for scripting wrappers; derived classes supply actual target object via `applet()`.
- **Risks:** Base `applet()` returns `nullptr`; callers in derived classes must ensure validity checks to avoid null dereference.
- **Study notes:** Only `currentConfigGroup` is property-exposed here; richer properties are added in subclasses.

## `sources/desktop/plasma-workspace/shell/scripting/configgroup.cpp`
- **Purpose:** Standalone script-accessible config-file/group manipulator with delayed sync compression.
- **Important symbols/config:** `ConfigGroupPrivate`, `setFile`, `setConfig`, `setGroup`, `readConfigFile`, `writeEntry/readEntry/deleteEntry`, `sync`; timer interval `1500ms`.
- **Dependencies:** `KSharedConfig`, `KConfigGroup`, Qt timer/signals, parent-chain lookup for nested groups.
- **Integration role:** Backend for JS `ConfigFile(...)` constructor in v1 API.
- **Risks:** `groupListChanged` signal declared but not emitted here; deferred sync means crash/abort before timer flush can lose recent writes (mitigated by destructor sync).
- **Study notes:** Supports hierarchical config groups by using parent `ConfigGroup` object as base instead of reopening files.

## `sources/desktop/plasma-workspace/shell/scripting/configgroup.h`
- **Purpose:** Declares QObject wrapper exposing file/group/key/group-list and config read/write operations to JS/QML.
- **Important symbols/config:** Properties `file`, `group`, `keyList`, `groupList`; invokables `readEntry`, `writeEntry`, `deleteEntry`.
- **Dependencies:** `KSharedConfig`, `QJSValue`.
- **Integration role:** Public API surface used by scripting engine for arbitrary config access.
- **Risks:** API accepts generic `QJSValue` for writes, so type conversion relies on `QVariant` coercion semantics.
- **Study notes:** `sync()` is private slot; writes are intentionally buffered, not immediate disk flush each call.

## `sources/desktop/plasma-workspace/shell/scripting/containment.cpp`
- **Purpose:** Script wrapper for Plasma containments/desktops/panels with widget management, wallpaper settings, and screen assignment.
- **Important symbols/config:** `addWidget`, `widgets`, `widgetById`, `setScreen`, wallpaper plugin/mode fields, `formFactor`, `remove`.
- **Dependencies:** `Applet` base, `Plasma::Containment`, `ShellCorona`, `PlasmaQuick::AppletQuickItem`, `Widget` wrapper.
- **Integration role:** Primary JS object for desktop containers; also superclass for `Panel`.
- **Risks:** Destructor reapplies wallpaper plugin only on plugin/mode change and relies on deferred config reload; geometry-based `createApplet` path depends on a live QQuick item.
- **Study notes:** `addWidget` supports either plugin-id string creation or injecting existing `Widget` QObject.

## `sources/desktop/plasma-workspace/shell/scripting/containment.h`
- **Purpose:** Declares scripting-facing containment API and properties.
- **Important symbols/config:** Properties for config groups, wallpaper plugin/mode, lock, type/formFactor, widget IDs, screen, id; invokables for lookup/add/list widgets.
- **Dependencies:** Inherits `Applet`; forward `Plasma::Containment`, `ShellCorona`.
- **Integration role:** Typed interface used by engine wrapping and by layout/template scripts.
- **Risks:** Several properties marked with FIXME for missing notify semantics, so bindings may not update reactively.
- **Study notes:** `corona()` is protected helper for subclasses (notably `Panel`).

## `sources/desktop/plasma-workspace/shell/scripting/panel.cpp`
- **Purpose:** Specialized containment wrapper for panel-specific geometry/visibility/alignment/location/opacity behavior.
- **Important symbols/config:** `location`, `alignment`, `lengthMode`, `offset/length/min/max/height`, `hiding`, `floating`, `opacity`; `panelConfig()` vs `panelConfigDefaults()`.
- **Dependencies:** `Containment`, `PanelView`, `ShellCorona`, `QScreen`, `KConfigGroup`.
- **Integration role:** JS API for panel customization during layout scripting and deserialization.
- **Risks:** Screen bounds check uses `QGuiApplication::screens().size() < screenNum` (off-by-one risk for `.at(screenNum)` when equal); fallback config path differs by property and can diverge from live view state.
- **Study notes:** `setLocation()` flushes constraints to ensure QML `formFactor` bindings update before subsequent widget layout operations.

## `sources/desktop/plasma-workspace/shell/scripting/panel.h`
- **Purpose:** Declares panel scripting API properties and setters/getters for panel behavior.
- **Important symbols/config:** Extensive `Q_PROPERTY` set for panel layout/visibility; re-exposed inherited slots `remove`, `showConfigurationInterface`.
- **Dependencies:** Inherits `Containment`; forward `PanelView`, `ShellCorona`.
- **Integration role:** Type-safe script wrapper returned when containment is detected as panel.
- **Risks:** `m_corona` member is declared but unused in shown implementation; potential legacy artifact/confusion.
- **Study notes:** Slot wrappers are inline pass-through to base behavior.

## `sources/desktop/plasma-workspace/shell/scripting/scriptengine.cpp`
- **Purpose:** Core JS engine bootstrapper for Plasma scripting; binds C++ wrappers/APIs into global JS environment and evaluates scripts.
- **Important symbols/config:** `setupEngine()`, `evaluateScript()`, `wrap(Applet/Containment)`, `pendingUpdateScripts()`, `createContainment()`, `createContainmentWrapper()`, static `isPanel()`.
- **Dependencies:** `QJSEngine`, `AppInterface`, `ScriptEngine::V1`, `KLocalizedContext`, `Plasma::Corona/PluginLoader`, `ShellCorona`.
- **Integration role:** Central integration point between shell runtime and scripting APIs; exposes both property shim (`__AppInterface` proto hack) and v1 function set.
- **Risks:** Uses JS `evaluate("new Error('%1')")` string interpolation for errors; update-script bookkeeping writes “performed” immediately when discovered; prototype workaround indicates dependency on Qt bug behavior.
- **Study notes:** Defines JS-side `QRectF`, `ConfigFile`, `Panel` constructors manually for compatibility and simpler wrapper construction.

## `sources/desktop/plasma-workspace/shell/scripting/scriptengine.h`
- **Purpose:** Declares scripting engine public API, signals, and internal helper surface.
- **Important symbols/config:** `evaluateScript`, `errorString`, `pendingUpdateScripts`, `createContainment`, nested `V1`, constant `PLASMA_DESKTOP_SCRIPTING_VERSION = 20`.
- **Dependencies:** `QJSEngine`, `Plasma::Corona`, `shellcorona.h`, activities headers.
- **Integration role:** Host object instantiated by shell to run layout/update scripts and expose scripting API.
- **Risks:** Includes `shellcorona.h` directly in header, increasing compile coupling.
- **Study notes:** `defaultPanelScreen()` virtual (returns `1` in cpp) suggests possible downstream override hooks.

## `sources/desktop/plasma-workspace/shell/scripting/scriptengine_v1.cpp`
- **Purpose:** Implements API v1 callable surface (activities, desktops/panels lookup/creation, templates, app discovery, paths, immutability, serialized layout import).
- **Important symbols/config:** `getApiVersion`, `loadSerializedLayout`, `createActivity`, `loadTemplate`, `defaultApplication`, `configFile`, `createContainment`; helper macros `SCRIPT_ARRAY_FOREACH`/`SCRIPT_OBJECT_FOREACH`; `awaitFuture`.
- **Dependencies:** `KActivities` controller/consumer/info, `ShellCorona`, `Panel/Containment/Widget`, `KPackage`, `KApplicationTrader`, `KService`, `DefaultService`.
- **Integration role:** Backing object assigned to global JS functions in `ScriptEngine::setupEngine()`.
- **Risks:** `awaitFuture` busy-waits with `processEvents()` (reentrancy/perf risk); several APIs return `false` as `QJSValue` on failure causing mixed-type returns; `knownWallpaperPlugins()` currently ignores computed `constraint`.
- **Study notes:** `loadSerializedLayout` expects `serializationFormatVersion == 1`, scales geometry by `gridUnit()`, and configures both desktops and dynamically created panels/widgets.

## `sources/desktop/plasma-workspace/shell/scripting/scriptengine_v1.h`
- **Purpose:** Declares v1 scripting API contract and invokables exposed to JS global space.
- **Important symbols/config:** Methods for activities/desktops/panels, file/template/app helpers, immutability, constructors (`newPanel`, `configFile`), `gridUnit` property.
- **Dependencies:** `QObject`, `QJSValue`, `ScriptEngine`.
- **Integration role:** Versioned API object returned by `getApiVersion(1)` and referenced in engine setup.
- **Risks:** Typo in parameter name `defautPlugin` (ABI-safe but readability issue).
- **Study notes:** Signal `print(const QJSValue&)` exists but visible usage is minimal in shown code.

## `sources/desktop/plasma-workspace/shell/scripting/widget.cpp`
- **Purpose:** Wrapper for individual Plasma applets/widgets exposed to scripts, including config inheritance, metadata, shortcut/background hints, and geometry readout.
- **Important symbols/config:** `id`, `type`, `remove`, `globalShortcut`, `geometry`, `userBackgroundHints`; destructor triggers `reloadConfigIfNeeded`.
- **Dependencies:** `Applet` base, `Plasma::Applet/Containment`, `PlasmaQuick::AppletQuickItem`, `QMetaEnum`.
- **Integration role:** Returned by containment/widget APIs and used during layout deserialization for applet config writes.
- **Risks:** `index`/`setIndex`, `setGeometry`, and `showConfigurationInterface` are effectively stubs; typo method name `globalShorcut()` preserved in API surface.
- **Study notes:** `geometry()` maps applet item position to scene coordinates, returning JS object `{x,y,width,height}`.

## `sources/desktop/plasma-workspace/shell/scripting/widget.h`
- **Purpose:** Declares widget scripting API properties and mutators.
- **Important symbols/config:** Properties for type/version/id/config groups/index/geometry/current group/global shortcut/locked/background hints.
- **Dependencies:** Inherits `Applet`; forward `Plasma::Applet`.
- **Integration role:** Object model used by JS scripts when manipulating specific applets.
- **Risks:** Property `globalShortcut` maps to getter `globalShorcut` (typo baked into C++ API naming); geometry is JS object rather than typed `QRectF`, relying on convention.
- **Study notes:** API intentionally keeps compatibility with legacy JS rectangle wrapper used in engine bootstrap.

