# Research: sources/desktop/kwin/src/effect/effecttogglablestate.cpp

Source group: `group-011251-bdd0cdb2c0ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/effect/anidata.cpp`
- **Purpose:** Implements small animation data utilities: debug printing, fullscreen effect lock RAII, and `AniData` lifecycle helpers.
- **Important symbols/config:** `FullScreenEffectLock` sets/reset `effects->setActiveFullScreenEffect(...)`; `AniData::isActive()` combines timeline completion with `TerminationFlags`; `attributeString()` + `debugInfo()` provide introspection.
- **Dependencies:** Global `effects` (`EffectsHandler`), `AnimationEffect::clock()`, `TimeLine`, Qt debug/string APIs.
- **Integration role:** Runtime glue used by `AnimationEffect` internals for per-animation bookkeeping and logging.
- **Risks:** `FullScreenEffectLock` depends on shared lifetime discipline; `isActive()` semantics depend on direction+termination flags, easy to misread during redirect logic.
- **Study notes:** Track how `startTime`, `waitAtSource`, and `terminationFlags` interact with `postPaintScreen()` cleanup in `animationeffect.cpp`.

### `sources/desktop/kwin/src/effect/anidata_p.h`
- **Purpose:** Private data structures for animation runtime state.
- **Important symbols/config:** `AniData` fields (`attribute`, `from/to`, `timeLine`, `meta`, `frozenTime`, `startTime`, `deletedRef`, `visibleRef`, `terminationFlags`, shader/item effect pointers); `isOneDimensional()`.
- **Dependencies:** `animationeffect.h`, `effectwindow.h` refs, `timeline.h`, scene `ItemEffect`, Qt shared pointers.
- **Integration role:** Core per-window animation payload stored in `AnimationEffect::AniMap`.
- **Risks:** Many public fields allow broad mutation; correctness relies on caller invariants (e.g., valid `shader`, consistent `meta` bit usage).
- **Study notes:** Read alongside `AnimationEffect::p_animate()` to see which fields are initialized vs. later mutated.

### `sources/desktop/kwin/src/effect/animationeffect.cpp`
- **Purpose:** Full implementation of KWin’s reusable window animation engine.
- **Important symbols/config:**  
  `AnimationEffectPrivate` (`m_animations`, `m_animCounter`, `m_fullScreenEffectLock`, `m_justEndedAnimation`, flags);  
  `validate()` normalizes `from/to` with relative metadata and anchors;  
  `p_animate()` creates/initializes `AniData`;  
  control ops `retarget`, `freezeInTime`, `redirect`, `complete`, `cancel`;  
  render pipeline `prePaintWindow` / `paintWindow` / `postPaintScreen`;  
  damage tracking `updateLayerRepaints`; metadata bit packing via `metaData`/`setMetaData`.
- **Dependencies:** `EffectsHandler`, `EffectWindow`, `TimeLine`, `CrossFadeEffect`, GL shader classes, render viewport mapping, workspace geometry.
- **Integration role:** Base class behavior for most effect animations; sits in effect chain and transforms `WindowPaintData` each frame.
- **Risks:** Iterator invalidation around `animationEnded()` is manually repaired via `m_animationsTouched`; metadata bit reuse (`Axis` and relative flags share bit region) requires strict attribute-specific interpretation; repaint-region heuristics (overshoot compensation) are approximate.
- **Study notes:** Follow one animation from `p_animate()` to `postPaintScreen()` cleanup; pay attention to delayed start (`startTime`) and `waitAtSource` behavior.

### `sources/desktop/kwin/src/effect/animationeffect.h`
- **Purpose:** Public API for creating and controlling window animations in effects.
- **Important symbols/config:** `FPx2` (2-float container with validity flag), enums (`Anchor`, `Attribute`, `MetaType`, `Direction`, `TerminationFlag`), `animate()` vs `set()` (persistent target), and control APIs (`retarget`, `redirect`, `complete`, `cancel`).
- **Dependencies:** Inherits `CrossFadeEffect`; uses `QEasingCurve`, `QElapsedTimer`, `GLShader`, Qt meta-object flags/enums.
- **Integration role:** Contract for effect authors; defines metadata encoding conventions and hook points (`animationEnded`, `genericAnimation`).
- **Risks:** `FPx2` validity semantics are central and subtle; metadata low bits are reserved for core attributes but `Generic` can repurpose all 32 bits.
- **Study notes:** Cross-check docs against `validate()` and `paintWindow()` to understand actual per-attribute behavior.

### `sources/desktop/kwin/src/effect/effect.cpp`
- **Purpose:** Implements base effect framework classes (`PaintData`, `WindowPaintData`, `Effect`, `EffectPluginFactory`) with default pass-through behavior.
- **Important symbols/config:** Transform accumulation (`scale`, `translation`, `rotation`) and `toMatrix(deviceScale)`; `WindowPaintData` opacity/saturation/brightness/crossfade mutators; `Effect::animationTime(...)` scales by global animation factor with minimum 1ms.
- **Dependencies:** `EffectsHandler` global chain calls, Qt math/vector/matrix types, `KConfigGroup`.
- **Integration role:** Fundamental primitives used by all effects and by `AnimationEffect` paint transforms.
- **Risks:** `setSaturation` is `const` mutating private data (intentional but surprising); order of matrix ops matters for visual correctness.
- **Study notes:** Understand this file before reviewing higher-level effect implementations; it defines the transform/paint vocabulary.

### `sources/desktop/kwin/src/effect/effect.h`
- **Purpose:** Main public header for KWin effects API and plugin-factory macros.
- **Important symbols/config:** API version macros, painting/input virtual interfaces, `Effect::Feature`, paint flags, helper APIs (`interpolate`, `setPositionTransformations`, `animationTime`), plugin factory macros (`KWIN_EFFECT_FACTORY*`).
- **Dependencies:** Core region/globals types, Qt/KPlugin/KConfig infrastructure.
- **Integration role:** Boundary between KWin core and effect plugins/scripts.
- **Risks:** Chain semantics require effects to forward calls to `effects->...`; plugin factory macros are ABI-sensitive and tied to KWin plugin version string.
- **Study notes:** Treat as authoritative behavioral contract; implementation defaults are in `effect.cpp`.

### `sources/desktop/kwin/src/effect/effectframe.cpp`
- **Purpose:** QML-backed helper for drawing overlay frames with text/icons in effects.
- **Important symbols/config:** `EffectFrameQuickScene` loads `frame_<style>.qml` from data paths; exposes Q_PROPERTY state (`text`, `icon`, `frameOpacity`, crossfade flags/progress); `reposition()` computes geometry from anchor/alignment.
- **Dependencies:** `OffscreenQuickScene`, `QStandardPaths`, `QQuickItem`, `EffectsHandler` context constraints.
- **Integration role:** Utility object used by effects needing themed or unstyled HUD frames.
- **Risks:** If QML file lookup fails, scene has no root item; destructor defers deletion (`deleteLater`) to avoid GL context disruption during render.
- **Study notes:** Rendering path is mostly delegated to offscreen quick scene; this class primarily manages state and placement.

### `sources/desktop/kwin/src/effect/effectframe.h`
- **Purpose:** Public interface for `EffectFrame` and internal `EffectFrameQuickScene`.
- **Important symbols/config:** `EffectFrameStyle` enum; properties and mutators for content/layout/crossfade; `render(...)` API for effects.
- **Dependencies:** `offscreenquickview.h`, region/render types, Qt icon/font.
- **Integration role:** Stable helper abstraction for transient on-screen labels/icons in effects.
- **Risks:** API exposes both geometry and position/alignment paths; callers need consistent usage to avoid layout conflicts.
- **Study notes:** Pair with corresponding QML frame files for visual behavior details.

### `sources/desktop/kwin/src/effect/effecthandler.cpp`
- **Purpose:** Central runtime manager for loading effects, chaining paint passes, routing input/events, and exposing effect-control APIs.
- **Important symbols/config:**  
  Global `KWin::effects`; effect registries (`effect_order`, `loaded_effects`, `m_activeEffects`);  
  chain iterators for `prePaint/paint/postPaint`;  
  fullscreen and keyboard/mouse grab state;  
  DBus object `/Effects`;  
  config watcher reacting to `Plugins/*Enabled`;  
  optional X11 support-property registration.
- **Dependencies:** Compositor/scene/workspace/input/virtual desktops/scripting/OSD and many platform-specific modules.
- **Integration role:** Orchestrator between KWin core and all effects; also utility surface for effect authors (window moves, desktop switching, repaint requests, gesture shortcuts, etc.).
- **Risks:** High coupling and large signal surface; ordering-sensitive behavior (load/unload, chain position, fullscreen effect blocking); mixed Wayland/X11 code paths increase complexity.
- **Study notes:** Read `startPaint()` + `paint*` methods to understand chain dispatch; inspect `destroyEffect()` for cleanup responsibilities.

### `sources/desktop/kwin/src/effect/effecthandler.h`
- **Purpose:** Declares `EffectsHandler` API, effect-related signals, and control surface available to effects/scripts.
- **Important symbols/config:** Extensive `Q_PROPERTY` exposure, window/desktop/input APIs, repaint APIs, feature lookup, effect load/unload DBus slots, many lifecycle signals.
- **Dependencies:** `effect.h`, `effectwindow.h`, KConfig watcher, optional X11 types, input/event forward declarations.
- **Integration role:** Primary façade object effects interact with (`effects` global).
- **Risks:** Very broad interface surface; misuse (e.g., grabs, repaint storms, chain assumptions) can destabilize UX/perf.
- **Study notes:** Track which APIs are synchronous state changes vs. signal-driven updates.

### `sources/desktop/kwin/src/effect/effectloader.cpp`
- **Purpose:** Implements effect discovery/loading for scripted and binary plugin effects, plus combined loader.
- **Important symbols/config:** `AbstractEffectLoader::readConfig()` (`<effectName>Enabled` + default behavior), `ScriptedEffectLoader` (javascript/declarativescript), `PluginEffectLoader` (IID/version check, factory creation), async query queue via `EffectLoadQueue`.
- **Dependencies:** KPluginMetaData/KPluginFactory/KPackage, QtConcurrent, QQml engine/components, scripting subsystem.
- **Integration role:** Backend used by `EffectsHandler` to populate and maintain active effect set.
- **Risks:** Async query/load ordering can complicate startup behavior; plugin IID mismatch silently prevents load except debug logs; scripted QML path lookup is location-sensitive.
- **Study notes:** Follow load path for each effect type; queue design intentionally loads one effect per event cycle to reduce compositor stalls.

### `sources/desktop/kwin/src/effect/effectloader.h`
- **Purpose:** Declares loader abstractions, load flags, and queue helper templates.
- **Important symbols/config:** `LoadEffectFlag` (`Load`, `CheckDefaultFunction`), `AbstractEffectLoader` contract, templated `EffectLoadQueue` with queued `dequeue()`, concrete loaders (`ScriptedEffectLoader`, `PluginEffectLoader`, `EffectLoader`).
- **Dependencies:** KPluginMetaData, KSharedConfig, Qt containers/flags/object model.
- **Integration role:** Defines extensible architecture for multiple effect sources while presenting one uniform loader interface.
- **Risks:** Template queue relies on loader-provided `loadEffect(type, flags)` semantics; misuse can cause duplicate loads or starvation if dequeue scheduling is broken.
- **Study notes:** Good place to understand intended async loading model before reading cpp implementation.

### `sources/desktop/kwin/src/effect/effecttogglablestate.cpp`
- **Purpose:** Implements reusable activation/deactivation state machine plus gesture/touch-border bindings for toggleable effects.
- **Important symbols/config:** `EffectTogglableState` status transitions (`Inactive/Activating/Deactivating/Active/Stopped`), partial activation factor, action wiring, threshold decisions at `0.5`; guards with `effects->isScreenLocked()` and active fullscreen effect ownership checks.
- **Dependencies:** `EffectsHandler` gesture/touch registration APIs, QAction, touchpad/touchscreen direction enums.
- **Integration role:** Convenience component for effects that support progressive gesture activation and reversible toggling.
- **Risks:** Hardcoded thresholds and `maxDelta=500` for touch-border progress may feel inconsistent across devices/scales; state logic assumes single-owner fullscreen constraints.
- **Study notes:** Review interaction between continuous progress callbacks and discrete action trigger completion.

### `sources/desktop/kwin/src/effect/effecttogglablestate.h`
- **Purpose:** Public declarations for toggle state helper and gesture/touch-border adapters.
- **Important symbols/config:** `EffectTogglableState` API (`activate`, `deactivate`, `toggle`, `stop`, progress/regress callbacks), helper classes `EffectTogglableGesture` and `EffectTogglableTouchBorder`.
- **Dependencies:** `effect/globals.h`, QAction/QObject, gesture direction enums.
- **Integration role:** Small reusable framework for effect UX state handling and shortcut registration.
- **Risks:** Parent-based ownership model is implicit; callers must keep effect lifecycle aligned with helper objects.
- **Study notes:** Use with effect implementations that need both keyboard/action toggles and gesture-driven partial activation.

