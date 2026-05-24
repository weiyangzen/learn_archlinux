# Research: sources/desktop/kwin/src/scripting/documentation-effect-global.xml

Source group: `group-011444-86fec614e7e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/scripting/dbuscall.cpp`
- **Purpose:** Implements async QML-exposed D-Bus method invocation over the session bus.
- **Important symbols/config:** `DBusCall::call()`, `QDBusMessage::createMethodCall`, `QDBusPendingCallWatcher`, emits `finished(QVariantList)` / `failed()`.
- **Dependencies:** Qt D-Bus classes plus `dbusToVariant()` from `scriptingutils`.
- **Integration role:** Runtime backend for `DBusCall` QML type; converts complex D-Bus payloads into script-friendly variants before signaling.
- **Risks:** No local validation of service/path/interface/method; all failures collapse to generic `failed()` with no error payload.
- **Study notes:** Pair with `scripting.cpp::Script::callDBus()` to compare JS API vs QML object API behavior.

## FILE: `sources/desktop/kwin/src/scripting/dbuscall.h`
- **Purpose:** Declares QML type `DBusCall` with destination tuple + arguments and async trigger slot.
- **Important symbols/config:** Q_PROPERTY set for `service`, `path`, `dbusInterface`, `method`, `arguments`; signals `finished`, `failed`; macro-generated setters/getters.
- **Dependencies:** QObject/QVariant/QML metaobject exposure.
- **Integration role:** Declarative API used by QML scripts/effects to issue D-Bus calls.
- **Risks:** Macro-generated accessors reduce duplication but obscure debugger step-through and static analysis clarity.
- **Study notes:** Note naming split (`dbusInterface` property maps to `interface()` accessor) for QML binding correctness.

## FILE: `sources/desktop/kwin/src/scripting/desktopbackgrounditem.cpp`
- **Purpose:** Selects and displays desktop wallpaper window via `WindowThumbnailItem`.
- **Important symbols/config:** `updateWindow()`, `setOutputName()`, fallback desktop/activity resolution, candidate window selection heuristic by output size.
- **Dependencies:** `Workspace`, `VirtualDesktopManager`, `Window`, optional `Activities`.
- **Integration role:** QML convenience item for rendering current desktop background per output/desktop/activity.
- **Risks:** If `output` unset, only warning is logged and no content shown; selection among multiple desktop windows is heuristic.
- **Study notes:** Inspect callers that set `outputName`/`output`; behavior is undefined-looking unless component complete + valid output.

## FILE: `sources/desktop/kwin/src/scripting/desktopbackgrounditem.h`
- **Purpose:** Declares QML type `DesktopBackground` wrapping wallpaper selection dimensions.
- **Important symbols/config:** Properties `outputName`, `output`, `activity`, `desktop`; signal trio for change notifications.
- **Dependencies:** Inherits `WindowThumbnailItem`; depends on `LogicalOutput`, `VirtualDesktop`.
- **Integration role:** Declarative facade over dynamic desktop window lookup.
- **Risks:** Default-null output means easy misconfiguration with silent empty render except warning.
- **Study notes:** Documented fallback (“first desktop background”) is implemented via manager current desktop/current activity resolution in `.cpp`.

## FILE: `sources/desktop/kwin/src/scripting/documentation-effect-global.xml`
- **Purpose:** Doxygen-like source doc for global JavaScript APIs in scripted effects.
- **Important symbols/config:** Global properties (`effects`, `effect`, `Effect`, `KWin`, `QEasingCurve`) and methods (`animate`, `set`, `cancel`, shader APIs, edges/shortcuts).
- **Dependencies:** Consumed by external doc-generation tooling, not runtime C++.
- **Integration role:** API contract reference for effect authors.
- **Risks:** Can drift from actual C++ (`ScriptedEffect`) if not maintained in lockstep.
- **Study notes:** Cross-check `addFragmentShader`/`setUniform` argument names with `scriptedeffect.h/.cpp` for doc-code parity.

## FILE: `sources/desktop/kwin/src/scripting/documentation-global.xml`
- **Purpose:** Doxygen-like source doc for global JavaScript APIs in generic KWin scripts.
- **Important symbols/config:** Global `options`, `workspace`, `KWin`; methods like `readConfig`, `callDBus`, screen edge, shortcut, assertions, user actions.
- **Dependencies:** External documentation pipeline.
- **Integration role:** Defines expected top-level script API shape surfaced by `Script::run()`.
- **Risks:** Legacy docs mention QScript types; runtime now uses QJSEngine wrappers.
- **Study notes:** Validate against `scripting.cpp` injected globals and helper assertions.

## FILE: `sources/desktop/kwin/src/scripting/gesturehandler.cpp`
- **Purpose:** Runtime implementation for QML swipe and pinch gesture handlers.
- **Important symbols/config:** `componentComplete()` creates `SwipeGesture`/`PinchGesture`, registers with `input()->shortcuts()`, forwards `triggered/cancelled/progress`.
- **Dependencies:** `gestures.h`, global input subsystem, global shortcuts interface.
- **Integration role:** QML-level global gesture hooks for scripts/effects.
- **Risks:** No re-registration path after property changes post-completion; gesture object is configured once.
- **Study notes:** Device coverage differs: swipe supports touchpad+touchscreen; pinch only touchpad in current implementation.

## FILE: `sources/desktop/kwin/src/scripting/gesturehandler.h`
- **Purpose:** Declares QML types `SwipeGestureHandler` and `PinchGestureHandler`.
- **Important symbols/config:** Direction/Device enums, properties `direction`, `fingerCount`, `progress`, `deviceType`, signals `activated/cancelled`.
- **Dependencies:** QObject + `QQmlParserStatus`.
- **Integration role:** Declarative API surface for system-wide gesture recognition.
- **Risks:** Defaults may not match user expectation (`Swipe.Direction::Invalid`, `Pinch.Direction::Contracting`).
- **Study notes:** Enum values are intended to match backend gesture direction enums; changes there would require synchronized mapping review.

## FILE: `sources/desktop/kwin/src/scripting/org.kde.kwin.Script.xml`
- **Purpose:** D-Bus introspection definition for per-script object control.
- **Important symbols/config:** Interface `org.kde.kwin.Script` with `run` and `stop`.
- **Dependencies:** D-Bus adaptor generation/use (`ScriptAdaptor` in scripting layer).
- **Integration role:** Remote lifecycle control entrypoints for loaded scripts.
- **Risks:** Minimal interface; no explicit status/error methods in this contract.
- **Study notes:** Match with `AbstractScript` slots and D-Bus object registration path `/Scripting/Script{id}`.

## FILE: `sources/desktop/kwin/src/scripting/screenedgehandler.cpp`
- **Purpose:** Implements QML object that reserves/unreserves screen edges and emits activation.
- **Important symbols/config:** `setEnabled`, `setEdge`, `setMode`, `enableEdge/disableEdge`, pointer vs touch path.
- **Dependencies:** `Workspace::screenEdges()`, `QAction` for touch reservation.
- **Integration role:** Declarative edge trigger binding for scripts/effects.
- **Risks:** Edge reservation state depends on mode transitions; misuse can create hard-to-debug missing activations.
- **Study notes:** Pointer mode callback uses named slot string `"borderActivated"` (metaobject string-based call).

## FILE: `sources/desktop/kwin/src/scripting/screenedgehandler.h`
- **Purpose:** Declares `ScreenEdgeHandler` QML type.
- **Important symbols/config:** `Edge` enum aligned with `ElectricBorder`, `Mode` enum (`Pointer`/`Touch`), properties `enabled`, `edge`, `mode`.
- **Dependencies:** `effect/globals.h` for border types.
- **Integration role:** High-level trigger primitive for edge-based interaction.
- **Risks:** Enum includes `EDGE_COUNT` and `NoEdge`; user scripts can set nonsensical values if not validated externally.
- **Study notes:** Activation semantics differ by mode and are documented clearly in signal docs.

## FILE: `sources/desktop/kwin/src/scripting/scriptedeffect.cpp`
- **Purpose:** Core runtime for JavaScript-based visual effects, including animation DSL, edge/shortcut hooks, config, shader support.
- **Important symbols/config:** `ScriptedEffect::init/create`, `animate_helper`, `animationSettingsFromObject`, `addFragmentShader`, `setUniform`, `register*Edge`, `registerShortcut`, `readConfig`.
- **Dependencies:** `AnimationEffect`, `EffectsHandler`, `Workspace`, `QJSEngine`, KConfig/KGlobalAccel, OpenGL shader stack.
- **Integration role:** Bridges effect script JS code to compositor animation pipeline and input/screen-edge services.
- **Risks:** Heavy dynamic typing in JS object parsing; runtime errors only at execution time. OpenGL context requirements can fail and throw script errors. API/doc name mismatch risk (`fragmentShader` key in parser vs docs mentioning `shader` in places).
- **Study notes:** `animate_helper` inheritance/override rules for global vs per-animation settings are key for debugging effect behavior.

## FILE: `sources/desktop/kwin/src/scripting/scriptedeffect.h`
- **Purpose:** Declares scriptable effect API exported into JS global scope.
- **Important symbols/config:** Q_SCRIPTABLE methods for animation lifecycle, window grabbing, config reads, edges, shortcuts, shader APIs; enums `DataRole`, `EasingCurve`, `ShaderTrait`.
- **Dependencies:** Inherits `AnimationEffect`; uses `QJSEngine` and GL shader references.
- **Integration role:** Public contract for scripted effect authors and runtime internals.
- **Risks:** Large API surface with overloads increases behavioral compatibility burden.
- **Study notes:** Compare `documentation-effect-global.xml` to confirm exposed names and argument semantics.

## FILE: `sources/desktop/kwin/src/scripting/scriptedquicksceneeffect.cpp`
- **Purpose:** Implements QML scene-replacement effect wrapper with config map and visibility-driven lifecycle.
- **Important symbols/config:** `setMetaData`, `configuration`, `visible` property, delayed `setRunning(false)` via single-shot timer.
- **Dependencies:** `QuickSceneEffect`, KConfigLoader/KConfigPropertyMap, plugin metadata, QStandardPaths.
- **Integration role:** Newer QML-first effect path complementary to JS `ScriptedEffect`.
- **Risks:** `reconfigure()` assumes `m_configLoader` initialized by `setMetaData`; lifecycle ordering must be respected.
- **Study notes:** Visibility deactivation delay is intentional to avoid tearing down views while JS code is still executing.

## FILE: `sources/desktop/kwin/src/scripting/scriptedquicksceneeffect.h`
- **Purpose:** Declares QML type `SceneEffect`.
- **Important symbols/config:** Default `data` property (child objects), `configuration` property map, `visible` activation flag.
- **Dependencies:** Inherits `QuickSceneEffect`, KConfigPropertyMap.
- **Integration role:** Declarative foundation for full-scene compositor effects.
- **Risks:** Ownership of `data` children is manual via QQmlListProperty helpers; misuse could leak logical references.
- **Study notes:** `requestedEffectChainPosition()` is metadata-driven (`X-KDE-Ordering`).

## FILE: `sources/desktop/kwin/src/scripting/scripting.cpp`
- **Purpose:** Main scripting subsystem: loads/runs JS and declarative scripts, exposes globals/QML types, manages script lifecycle and D-Bus endpoints.
- **Important symbols/config:** `AbstractScript`, `Script`, `DeclarativeScript`, `Scripting`; `start/queryScriptsToLoad/loadScript`, JS globals injection, `callDBus`, screen-edge/shortcut/user-menu APIs.
- **Dependencies:** Workspace/input/options, QtQml/QJSEngine, D-Bus, KPackage/KConfig/KGlobalAccel.
- **Integration role:** Central orchestrator connecting plugin metadata/config to runnable script instances and API surfaces.
- **Risks:** Mixed async + lifecycle complexity (file load futures, D-Bus delayed replies, deleteLater); callback-heavy JS boundary errors are runtime-only.
- **Study notes:** `init()` is authoritative registry for `org.kde.kwin` QML module types; useful first stop for API discovery.

## FILE: `sources/desktop/kwin/src/scripting/scripting.h`
- **Purpose:** Public declarations for scripting subsystem classes and script-facing invokable methods.
- **Important symbols/config:** `LoadScriptList` type, script class APIs, `Scripting` singleton interface, workspace/QML engine accessors.
- **Dependencies:** Qt core/QML/D-Bus types plus KWin globals.
- **Integration role:** Header contract used across KWin components that manage or query scripts.
- **Risks:** Broad interface with many invokables makes behavioral regressions easy when refactoring.
- **Study notes:** `Script` and `ScriptedEffect` have overlapping capabilities but distinct lifecycles and API exposure paths.

## FILE: `sources/desktop/kwin/src/scripting/scripting_logging.cpp`
- **Purpose:** Defines scripting logging category.
- **Important symbols/config:** `Q_LOGGING_CATEGORY(KWIN_SCRIPTING, "kwin_scripting", QtWarningMsg)`.
- **Dependencies:** Qt logging framework.
- **Integration role:** Shared category for warnings/debug in scripting components.
- **Risks:** Default warning threshold may hide debug diagnostics unless runtime logging rules are adjusted.
- **Study notes:** Grep for `KWIN_SCRIPTING` to map error-reporting paths.

## FILE: `sources/desktop/kwin/src/scripting/scripting_logging.h`
- **Purpose:** Declares logging category symbol.
- **Important symbols/config:** `Q_DECLARE_LOGGING_CATEGORY(KWIN_SCRIPTING)`.
- **Dependencies:** `QLoggingCategory`.
- **Integration role:** Include point for all scripting-related logging call sites.
- **Risks:** None significant.
- **Study notes:** Keep include lightweight to avoid compile fanout.

## FILE: `sources/desktop/kwin/src/scripting/scriptingutils.cpp`
- **Purpose:** Converts D-Bus-specific QVariant payloads into plain Qt variants recursively.
- **Important symbols/config:** `dbusToVariant()`, handling `QDBusArgument` types (basic/variant/array/struct/map), object paths, signatures.
- **Dependencies:** Qt D-Bus types and scripting logging.
- **Integration role:** Shared normalization helper for script/QML D-Bus reply handling.
- **Risks:** Map keys are coerced to string (`key.toString()`), potentially losing non-string key fidelity.
- **Study notes:** Critical utility for avoiding opaque `QDBusArgument` leakage into JS/QML layers.

## FILE: `sources/desktop/kwin/src/scripting/scriptingutils.h`
- **Purpose:** Declares D-Bus variant conversion helper.
- **Important symbols/config:** `QVariant dbusToVariant(const QVariant &variant);`
- **Dependencies:** Qt QVariant.
- **Integration role:** Small shared API used by `DBusCall` and `Script::callDBus`.
- **Risks:** None in header.
- **Study notes:** Low-level helper worth unit tests for nested D-Bus containers.

## FILE: `sources/desktop/kwin/src/scripting/shortcuthandler.cpp`
- **Purpose:** Implements QML global shortcut registration helper.
- **Important symbols/config:** `componentComplete()` validates `name`/`text`, creates `QAction`, registers with `KGlobalAccel`.
- **Dependencies:** `KGlobalAccel`, `QAction`, logging category `KWIN_CORE`.
- **Integration role:** Declarative shortcut primitive for QML scripts/effects.
- **Risks:** `m_action` is never assigned in `componentComplete()`, so immutability guards in setters are ineffective and post-create text updates cannot reach action object.
- **Study notes:** This looks like a concrete defect candidate; check upstream for fix before relying on runtime mutability constraints.

## FILE: `sources/desktop/kwin/src/scripting/shortcuthandler.h`
- **Purpose:** Declares QML type `ShortcutHandler`.
- **Important symbols/config:** Properties `name`, `text`, `sequence`; signal `activated`; parser-status lifecycle.
- **Dependencies:** QObject, QQmlParserStatus, QKeySequence.
- **Integration role:** User-facing declarative API for global shortcut hooks.
- **Risks:** Contract says `name/sequence` immutable after construction; implementation currently may not enforce fully (see `.cpp`).
- **Study notes:** API docs are clear and useful for script authors; validate behavior against implementation bug above.

## FILE: `sources/desktop/kwin/src/scripting/tilemodel.cpp`
- **Purpose:** Tree model wrapper over tiling hierarchy (`Tile`/`CustomTile`).
- **Important symbols/config:** Standard model overrides, custom role `tile`, friend hooks `beginInsertTile/endInsertTile`, `beginRemoveTile/endRemoveTile`.
- **Dependencies:** KWin tile subsystem and Qt item model APIs.
- **Integration role:** Exposes tiling tree to QML/UI consumers.
- **Risks:** Manual cast-heavy model (`internalPointer` to `CustomTile*`) depends on strict tree integrity; invalid parent relationships can corrupt model behavior.
- **Study notes:** Insertion/removal helper methods are intended to be called from tile objects, not external model users.

## FILE: `sources/desktop/kwin/src/scripting/tilemodel.h`
- **Purpose:** Declares tiling tree model.
- **Important symbols/config:** `TileRole`, private mutation helpers, `m_rootTile` ownership note.
- **Dependencies:** `tiles/tile.h`, `QAbstractItemModel`.
- **Integration role:** API boundary for custom tiling UI/state management.
- **Risks:** Commented non-unique ownership requires careful lifecycle coordination with tile manager.
- **Study notes:** `friend class CustomTile` shows mutation pathway.

## FILE: `sources/desktop/kwin/src/scripting/virtualdesktopmodel.cpp`
- **Purpose:** List model over virtual desktops with create/remove operations.
- **Important symbols/config:** listens to `VirtualDesktopManager` add/remove/move; role `desktop`; property `maximum`.
- **Dependencies:** `VirtualDesktopManager`.
- **Integration role:** QML model for desktop switchers/config UIs.
- **Risks:** Uses x11 desktop number for insert position; assumes manager emits consistent ordering metadata.
- **Study notes:** `handleVirtualDesktopMoved` uses correct beginMoveRows destination adjustment pattern.

## FILE: `sources/desktop/kwin/src/scripting/virtualdesktopmodel.h`
- **Purpose:** Declares `VirtualDesktopModel` QML type.
- **Important symbols/config:** Role enum, slots `create()`/`remove()`, constant `maximum`.
- **Dependencies:** QAbstractListModel.
- **Integration role:** High-level CRUD + observation model for desktops in scripts/QML.
- **Risks:** Position-based removal API can race with concurrent desktop changes if caller caches stale index.
- **Study notes:** Prefer stable desktop object/id handling when scripting complex workflows.

## FILE: `sources/desktop/kwin/src/scripting/windowmodel.cpp`
- **Purpose:** Provides window list model and filter proxy model for scripts/QML.
- **Important symbols/config:** `WindowModel` roles (`window/output/desktop/activity`), live updates on add/remove/property changes; `WindowFilterModel` filter criteria (activity/desktop/output/type/text/minimized).
- **Dependencies:** Workspace, Window, Output, VirtualDesktop; Qt model/proxy model.
- **Integration role:** Core data source for scripted UIs interacting with window inventory.
- **Risks:** `windowTypeMask()` uses `else if`, so multi-category windows collapse to first matched type.
- **Study notes:** `filterAcceptsRow()` is the central logic for scripted window pickers; good candidate for targeted tests.

## FILE: `sources/desktop/kwin/src/scripting/windowmodel.h`
- **Purpose:** Declarations for `WindowModel` and `WindowFilterModel`.
- **Important symbols/config:** QML properties for filter dimensions, `WindowType` flag enum.
- **Dependencies:** Qt model classes, `virtualdesktops.h`.
- **Integration role:** Script-facing filtering abstraction on top of live workspace windows.
- **Risks:** Optional filters (`std::optional`) + pointer-based output/desktop filters need careful reset usage in QML.
- **Study notes:** `minimizedWindows` default true changes expected behavior unless explicitly turned off.

## FILE: `sources/desktop/kwin/src/scripting/windowthumbnailitem.cpp`
- **Purpose:** Renders live window thumbnails in QML, with OpenGL offscreen path and scene graph texture provider.
- **Important symbols/config:** `WindowThumbnailSource` cache keyed by `(QQuickWindow*, Window*)`, offscreen render + fence sync, `WindowThumbnailItem::updatePaintNode`, `paintedRect()` geometry mapping.
- **Dependencies:** Compositor/scene renderer, OpenGL (`GLTexture`, `GLFramebuffer`, sync fences), QQuick scene graph.
- **Integration role:** Visual primitive used by `WindowThumbnail` and higher-level items (e.g., desktop background thumbnail wrapper).
- **Risks:** Cross-context GL synchronization is delicate; one-frame latency is intentional. Resource cleanup relies on valid window/render-thread scheduling.
- **Study notes:** `useGlThumbnails()` disables GL path on software Qt Quick backend; behavior fallback should be checked elsewhere.

## FILE: `sources/desktop/kwin/src/scripting/windowthumbnailitem.h`
- **Purpose:** Declares thumbnail source/cache object and QML item type.
- **Important symbols/config:** Properties `wId`, `client`; texture provider overrides; private slot `invalidateSceneGraph()` (Qt SG lifecycle hook).
- **Dependencies:** QQuickItem + OpenGL sync type `GLsync`.
- **Integration role:** Script/QML-accessible window preview component.
- **Risks:** Ownership and thread-affinity constraints around texture provider require strict lifecycle ordering.
- **Study notes:** Inline comments explain why `invalidateSceneGraph` must remain as slot, important for maintainers.

## FILE: `sources/desktop/kwin/src/scripting/workspace_wrapper.cpp`
- **Purpose:** Implements script/QML workspace facade exposing windows, desktops, outputs, actions, and utility operations.
- **Important symbols/config:** Extensive signal forwarding in ctor; many slot wrappers delegating to `Workspace`/`VirtualDesktopManager`; APIs like `clientArea`, `windowAt`, `rootTile`, `constrain`, `isEffectActive`.
- **Dependencies:** Core workspace, desktops, outputs, cursor, tiles, activities, effects.
- **Integration role:** Primary bridge object behind global `workspace`/`Workspace` APIs in JS and QML scripting.
- **Risks:** Large delegation surface can hide null-argument misuse; several methods only warn and return defaults.
- **Study notes:** Macro-generated slot wrappers reduce boilerplate but can obscure exact backend call mapping during debugging.

## FILE: `sources/desktop/kwin/src/scripting/workspace_wrapper.h`
- **Purpose:** Declares `WorkspaceWrapper`, JS/QML specializations, and exported properties/signals/methods.
- **Important symbols/config:** Rich property set (`desktops`, `activeWindow`, screens, activities, cursor, virtual geometry), invokables (`windowAt`, tiling, constraints), many operational slots.
- **Dependencies:** QObject/QML list property + KWin domain classes.
- **Integration role:** Canonical scripting API contract for workspace interaction across both JS and declarative scripts.
- **Risks:** Backward-compat API breadth raises maintenance cost; deprecations (`tilingForScreen`) must be handled carefully for script compatibility.
- **Study notes:** Use this header as API index; map behavior details in `.cpp` when writing or auditing scripts.

