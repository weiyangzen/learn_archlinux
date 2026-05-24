# Research: sources/desktop/kwin/src/renderloopdrivenqanimationdriver.cpp

Source group: `group-011232-cfc236afc3e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/placement.cpp`
- **Purpose:** Implements KWin window placement and packing behavior (initial placement, smart overlap minimization, cascade avoidance, maximize decisions, keyboard move/resize snapping).
- **Key symbols/config:**
  - `Placement::place(...)` dispatches by `Window` type and `PlacementPolicy`.
  - Placement strategies: `placeSmart`, `placeCentered`, `placeAtRandom`, `placeUnderMouse`, `placeOnMainWindow`, `placeMaximizing`, `placePictureInPicture`.
  - `cascadeIfCovering()` avoids fully covering other windows by offsetting.
  - `Workspace::packPosition{Left,Right,Up,Down}` and `Window::grow/shrink*` implement edge/window snapping and incremental resize behavior.
- **Dependencies:** `Window`, `Workspace`, `VirtualDesktopManager`, `options`, cursor APIs, stacking order, client area computation.
- **Integration role:** Central runtime geometry policy point; used when mapping windows and when user triggers move/resize actions.
- **Risks:** Static random offsets (`px/py`) are process-global; heavy iteration over stacking order; many geometry int/float conversions; behavior depends on accurate `isIrrelevant()` filtering and output/desktop state.
- **Study notes:** Trace flow `WindowRules::checkPlacement` -> `Placement::place`; compare `placeSmart` overlap weighting (`keepAbove` multiplier) and `cascadeIfCovering` semantics.

## `sources/desktop/kwin/src/placement.h`
- **Purpose:** Public interface for placement algorithms.
- **Key symbols:** `Placement` class, `place(...)` overloads, `cascadeIfCovering`, `policyToString`.
- **Dependencies:** `options.h` (`PlacementPolicy`), `window.h` (`Window`, `PlacementCommand`).
- **Integration role:** Contract used by workspace/window management code for initial geometry decisions.
- **Risks:** API uses both `Rect` and `RectF`; callers must pass valid areas and handle `std::optional` no-op cases.

## `sources/desktop/kwin/src/placementtracker.cpp`
- **Purpose:** Tracks/restores per-window placement state keyed by context string (likely layout/session profile key).
- **Key symbols/config:**
  - `WindowData` snapshot includes output UUID, geometry, maximize/quick-tile/fullscreen states, restore geometries, interaction counter.
  - `restore(key)` restores only when user hasn’t intentionally changed state (or output disappeared).
  - `inhibit()/uninhibit()` suppress self-induced signal feedback during restore.
- **Dependencies:** `Workspace` outputs, `Window` state signals, output UUIDs.
- **Integration role:** Stateful placement continuity across environment changes.
- **Risks:** Raw `Window*` keys require robust add/remove lifecycle; false positives/negatives in “user changed” heuristics; custom tiling fallback logic is explicitly TODO-ish.
- **Study notes:** Check where `init(key)`/`restore(key)` are called to understand key semantics.

## `sources/desktop/kwin/src/placementtracker.h`
- **Purpose:** Declares `PlacementTracker` storage and restore API.
- **Key symbols:** `add/remove`, `restore/init`, inhibit controls, internal `WindowData`.
- **Dependencies:** Qt containers/signals, `RectF`, `MaximizeMode`, `QuickTileMode`.
- **Integration role:** Encapsulates per-key placement persistence logic.
- **Risks:** State map growth by key (`QHash<QString, QHash<Window*,...>>`) if keys are unbounded.

## `sources/desktop/kwin/src/plugin.cpp`
- **Purpose:** Minimal constructor definitions for plugin base classes.
- **Key symbols:** `Plugin::Plugin()`, `PluginFactory::PluginFactory()`.
- **Dependencies:** `plugin.h`, Qt MOC.
- **Integration role:** Links abstract plugin API into binary.

## `sources/desktop/kwin/src/plugin.h`
- **Purpose:** Defines ABI interface for binary compositor plugins.
- **Key symbols/config:** `Plugin`, abstract `PluginFactory::create()`, `PluginFactory_iid` with `KWIN_PLUGIN_VERSION_STRING`, `Q_DECLARE_INTERFACE`.
- **Dependencies:** Qt `QObject`, export macros, KWin plugin version config.
- **Integration role:** Contract consumed by `QPluginLoader`/`PluginManager`.
- **Risks:** Strict version/IID coupling; plugins must be rebuilt for each KWin release.

## `sources/desktop/kwin/src/pluginmanager.cpp`
- **Purpose:** Discovers, loads, unloads binary plugins from `kwin/plugins`.
- **Key symbols/config:**
  - Config group `"Plugins"` with `pluginId+"Enabled"` override; fallback metadata `EnabledByDefault`.
  - IID check against `PluginFactory_iid`.
  - Stores loaded instances in `m_plugins`.
- **Dependencies:** `KPluginMetaData`, `QPluginLoader`, `KConfig`, `PluginManagerDBusInterface`.
- **Integration role:** Runtime plugin lifecycle manager + DBus exposure.
- **Risks:** Plugin load failure handling is log-only; unloading erases instance but does not expose explicit plugin teardown protocol beyond destructor.

## `sources/desktop/kwin/src/pluginmanager.h`
- **Purpose:** Public `PluginManager` API.
- **Key symbols:** `loadedPlugins`, `availablePlugins`, slots `loadPlugin/unloadPlugin`.
- **Dependencies:** Qt object model, `KPluginMetaData`, `std::map<QString, std::unique_ptr<Plugin>>`.
- **Integration role:** Main entry for internal/DBus plugin control.

## `sources/desktop/kwin/src/pointer_input.cpp`
- **Purpose:** Core pointer input pipeline (motion/buttons/axis/gestures), pointer focus, confinement/locking, edge barriers, cursor source arbitration.
- **Key symbols/config:**
  - `PointerInputRedirection`: `processMotion*`, `processButton`, gesture handlers, `updatePosition`, `updatePointerConstraints`.
  - `PositionUpdateBlocker`: reentrancy guard with scheduled deferred motion.
  - Edge resistance from `options->edgeBarrier()` and `cornerBarrier()`.
  - Constraint handling for `ConfinedPointerV1` / `LockedPointerV1`, including cursor position hint restore.
  - `CursorImage` and `WaylandCursorImage` choose/render cursor source (server surface/shape, effects, DnD, move-resize, fallback).
- **Dependencies:** Wayland seat/pointer protocols, workspace outputs/screen edges, effects, decorations, input filter/spies, cursor subsystem.
- **Integration role:** High-traffic input hub connecting backend events to focus, Wayland protocol notifications, and KWin UX behavior.
- **Risks:** Complex state machine (focus/constraints/drag/lockscreen); ordering-sensitive updates; potential subtle bugs in confinement and edge barrier interactions; many signal connections and lifecycle coupling.
- **Study notes:** Follow sequence `processMotionInternal -> updatePosition -> update -> spy/filter dispatch`; separately trace constraint state transitions.

## `sources/desktop/kwin/src/pointer_input.h`
- **Purpose:** Interface for pointer input redirection and cursor image helpers.
- **Key symbols:** `PointerInputRedirection`, `WaylandCursorImage`, `CursorImage`, edge barrier enum, constraint toggles.
- **Dependencies:** `input.h`, `cursor.h`, cursor theme utilities, Wayland/decoration forward declarations.
- **Integration role:** Header-level contract for input subsystem and cursor rendering coordination.
- **Risks:** Large class surface increases coupling; many private state fields imply careful invariants.

## `sources/desktop/kwin/src/popup_input_filter.cpp`
- **Purpose:** Input filter enforcing popup grabs: redirects keyboard focus to active popup stack and dismisses popups on outside interaction.
- **Key symbols:** `m_popupWindows`, `handleWindowAdded`, `cancelPopups`, overrides for pointer/keyboard/touch/tablet.
- **Dependencies:** `InputEventFilter`, `Window`, `WaylandWindow`, `InternalWindow`, Wayland seat, Qt window system interface.
- **Integration role:** Security/UX boundary for transient popup modality.
- **Risks:** Focus correctness across internal vs Wayland windows; outside-click detection relies on app relationship and decoration hit-testing.

## `sources/desktop/kwin/src/popup_input_filter.h`
- **Purpose:** Declares popup grab filter.
- **Key symbols:** input event override methods and popup focus/cancel helpers.
- **Dependencies:** `input.h`, Qt object/list.
- **Integration role:** Registered in input filter chain (`InputFilterOrder::Popup` in cpp).

## `sources/desktop/kwin/src/renderloopdrivenqanimationdriver.cpp`
- **Purpose:** Drives Qt animation timeline from compositor render loop timestamps.
- **Key symbols:** `advanceToNextFrame()`, `elapsed()`, `stop()`; uses `m_offset` and `m_nextTime`.
- **Dependencies:** `QAnimationDriver`, `std::chrono`.
- **Integration role:** Synchronizes Qt internal animations to presentation timing.
- **Risks:** Assumes monotonic frame times; ignored frames when `nextFramePresentationTime` is not advancing.

## `sources/desktop/kwin/src/renderloopdrivenqanimationdriver.h`
- **Purpose:** Declares render-loop-driven animation driver.
- **Key symbols:** optional nanosecond timestamps; override contract for Qt animation system.
- **Dependencies:** Qt animation API, chrono.
- **Integration role:** Timing adapter between KWin render loop and Qt animation engine.

## `sources/desktop/kwin/src/resources.qrc`
- **Purpose:** Qt resource manifest for OpenGL/scene shader assets.
- **Key symbols/config:** Lists GLSL/vertex/fragment files under `/` prefix.
- **Dependencies:** Qt resource compiler.
- **Integration role:** Embeds shader sources into binary/runtime resource system.
- **Risks:** Missing/renamed shader file breaks runtime shader lookup.

## `sources/desktop/kwin/src/rootinfo_filter.cpp`
- **Purpose:** X11 client-message filter that forwards events to `RootInfo`.
- **Key symbols:** `RootInfoFilter::event()` collecting dirty NET protocol flags.
- **Dependencies:** X11 (`xcb`), `RootInfo`, NETWM info handling.
- **Integration role:** Thin adapter in X11 event dispatch path.
- **Risks:** Always returns `false` (non-consuming); assumes caller’s event routing handles that correctly.

## `sources/desktop/kwin/src/rootinfo_filter.h`
- **Purpose:** Declares X11-only root info filter.
- **Key symbols/config:** `#if !KWIN_BUILD_X11 #error`, inherits `X11EventFilter`.
- **Dependencies:** X11 build config, xcb event types.
- **Integration role:** Build-time gated X11 component.

## `sources/desktop/kwin/src/rulebooksettings.cpp`
- **Purpose:** Manages persistent rule settings list (`kwinrulesrc`) and conversion to runtime `Rules`.
- **Key symbols/config:**
  - Backward-compat migration from legacy `count` to `ruleGroupList`.
  - `rules()` returns enabled `Rules` instances.
  - `usrSave()` cleans deleted groups from config.
  - Insert/remove/move operations maintain ordered IDs and `mCount`.
- **Dependencies:** Generated `RuleBookSettingsBase`, `RuleSettings`, `Rules`, `KSharedConfig`, `QUuid`.
- **Integration role:** Storage layer between config and rule engine.
- **Risks:** Manual ownership (`qDeleteAll`); index validity assumptions; migration path writes config during read.

## `sources/desktop/kwin/src/rulebooksettings.h`
- **Purpose:** Declares rulebook settings manager API.
- **Key symbols:** CRUD/reorder helpers and save/read overrides.
- **Dependencies:** `rulebooksettingsbase.h`, `KSharedConfig`.
- **Integration role:** Used by `RuleBook` runtime loader/saver.

## `sources/desktop/kwin/src/rulebooksettingsbase.kcfg`
- **Purpose:** KConfigXT schema for global rulebook metadata.
- **Key symbols/config:** `General/count` (legacy), `General/ruleGroupList` (`rules` key).
- **Dependencies:** KConfigXT code generation.
- **Integration role:** Defines generated `RuleBookSettingsBase` properties used by `RuleBookSettings`.

## `sources/desktop/kwin/src/rulebooksettingsbase.kcfgc`
- **Purpose:** KConfigXT generation config for `RuleBookSettingsBase`.
- **Key symbols/config:** `ClassName=RuleBookSettingsBase`, mutable setters, parent in ctor.
- **Integration role:** Drives generated C++ base class API/shape.

## `sources/desktop/kwin/src/rules.cpp`
- **Purpose:** Implements window rules engine: rule matching, applying, persistence, update/remember semantics, and rulebook lifecycle.
- **Key symbols/config:**
  - `Rules`: read/write from `RuleSettings`, matchers (`wmclass`, role, title, machine, tag, transient parent, type).
  - Rule modes: `DontAffect`, `Force`, `Apply`, `Remember`, `ApplyNow`, `ForceTemporarily`.
  - Apply methods for placement/geometry/state/compositing/focus/layer/sync/tearing/capture exclusion.
  - `RuleBook`: load/save/edit/discardUsed/requestDiskStorage with timer batching.
  - `WindowRules`: composed rule evaluation (`check*` methods).
- **Dependencies:** ConfigXT-generated settings classes, `Window`, `Workspace`, outputs, virtual desktops, Wayland activation, process launching for KCM.
- **Integration role:** Core policy engine for per-window behavior overrides and persistence.
- **Risks:** Large macro-driven code is hard to audit; mixed legacy semantics; rule stop/precedence ordering is subtle; runtime updates can affect many window properties.
- **Study notes:** Start with `RuleBook::find()` and `WindowRules::check*()` call sites; then inspect `discardUsed()` for temporary rule lifecycle.

## `sources/desktop/kwin/src/rules.h`
- **Purpose:** Declares rule model, runtime evaluator (`WindowRules`), and manager (`RuleBook`).
- **Key symbols:** enums for matching and rule modes; extensive `check*` / `apply*` surface; inline rule gating helpers.
- **Dependencies:** `options.h`, `utils/common.h`, Qt containers/timer.
- **Integration role:** Public core header for rule interactions across window/workspace subsystems.
- **Risks:** Very broad API and many boolean/enum combinations increase misconfiguration chance.

## `sources/desktop/kwin/src/rulesettings.kcfg`
- **Purpose:** KConfigXT schema for per-rule settings group.
- **Key symbols/config:** Match fields and rule-type fields for placement, geometry, state, layer, sync/tearing, capture exclusion; enum bindings to `Rules` and `PlacementPolicy`.
- **Dependencies:** KConfigXT, enums from `rules.h` and NetWM defs.
- **Integration role:** Authoritative persistence schema consumed by generated `RuleSettings`.
- **Risks:** Backward compatibility complexity (`descriptionLegacy`, legacy keys); many int-encoded rule modes.

## `sources/desktop/kwin/src/rulesettings.kcfgc`
- **Purpose:** KConfigXT generation config for `RuleSettings`.
- **Key symbols/config:** includes `rules.h`, `netwm_def.h`; `UseEnumTypes=true`; mutators enabled.
- **Integration role:** Shapes generated rule settings API used heavily in `rules.cpp`.

## `sources/desktop/kwin/src/screenedge.cpp`
- **Purpose:** Implements screen edge and corner activation framework for actions, desktop switching, client reveal, and touch gestures.
- **Key symbols/config:**
  - `Edge`: reservation model, activation timing (`timeThreshold`, `reActivationThreshold`), pushback, blocking in fullscreen, callbacks.
  - `ScreenEdges`: edge topology creation across multi-output layout, config-driven actions, desktop switching reservations, pointer motion handling.
  - Config groups: `"ScreenEdges"`, `"Windows"`, `"ElectricBorders"`, `"TouchEdges"`.
- **Dependencies:** `Workspace`, outputs, virtual desktops, `PointerInputRedirection`, Wayland seat drag state, effects, DBus action targets.
- **Integration role:** UX control plane for hot corners/edges and cross-desktop navigation.
- **Risks:** Complex geometry splitting in irregular multi-monitor layouts; reservation balancing required; pushback/warp behavior can feel inconsistent if thresholds misconfigured.
- **Study notes:** Inspect `recreateEdges()` plus `handlePointerMotion()` to understand runtime edge lifecycle.

## `sources/desktop/kwin/src/screenedge.h`
- **Purpose:** Declares edge objects, touch callback wrapper, and screen-edge manager APIs/properties.
- **Key symbols:** `Edge`, `ScreenEdges`, `TouchCallback`, numerous inline helpers and Q_PROPERTY exports.
- **Dependencies:** `core/rect`, effect globals, config watcher/shared config, Qt object model.
- **Integration role:** External scripts/effects interact via reserve/unreserve APIs.

## `sources/desktop/kwin/src/screenedgegestures.cpp`
- **Purpose:** Touch gesture recognition for screen edges.
- **Key symbols:** `ScreenEdgeGestureRecognizer::{touchDown,touchMotion,touchUp,touchCancel}`, activation threshold `s_activationDistance=44`, one active touch ID model.
- **Dependencies:** gesture objects from `screenedge.h`/Qt signals.
- **Integration role:** Backing recognizer used by `Edge` touch activation path.
- **Risks:** No multi-touch edge gesture support; gesture cancellation on removal must be carefully ordered (handled in `removeGesture`).

## `sources/desktop/kwin/src/screenedgegestures.h`
- **Purpose:** Declares gesture object and recognizer.
- **Key symbols:** `ScreenEdgeGesture` (direction+geometry), recognizer state fields (`m_touchId`, `m_currentGesture`, distance tracking).
- **Dependencies:** `RectF`, `SwipeDirection`, Qt object system.
- **Integration role:** Lightweight abstraction separating gesture recognition from edge policy/action logic.

## `sources/desktop/kwin/src/settings.kcfgc`
- **Purpose:** KConfigXT generation config for global `Settings` class from `kwin.kcfg`.
- **Key symbols/config:** includes `options.h` for enum types (`FocusPolicy`, `PlacementPolicy`), `UseEnumTypes=true`.
- **Integration role:** Generates typed runtime settings API used broadly (including placement/edge behavior).

