# Research: sources/desktop/kwin/src/plugins/slidingpopups/slidingpopupsconfig.kcfgc

Source group: `group-011394-24c210b0b44a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/slidingpopups/CMakeLists.txt`
- **Purpose**: Builds the `slidingpopups` KWin built-in effect plugin.
- **Important symbols/config**:
  - `slidingpopups_SOURCES`: `main.cpp`, `slidingpopups.cpp`.
  - `kconfig_add_kcfg_files(...)`: generates config access code from `slidingpopupsconfig.kcfgc`.
  - `kwin_add_builtin_effect(slidingpopups ...)`: registers as built-in effect target.
- **Dependencies**:
  - Links against `kwin` core effect API.
  - Links `KF6::ConfigGui` for KConfig-backed settings handling.
- **Integration role**: Connects source + generated config into KWin’s effect build pipeline.
- **Risks**: If `kcfg` generation wiring changes, runtime config reads (`SlidingPopupsConfig`) would break at compile/link stage.
- **Study notes**: This file is the build-time glue; behavior lives mostly in `slidingpopups.cpp`.

---

### `sources/desktop/kwin/src/plugins/slidingpopups/main.cpp`
- **Purpose**: Declares the plugin factory entrypoint for the effect.
- **Important symbols/config**:
  - `KWIN_EFFECT_FACTORY_SUPPORTED(SlidingPopupsEffect, "metadata.json.stripped", return SlidingPopupsEffect::supported();)`
  - Runtime support gate delegates to `SlidingPopupsEffect::supported()`.
- **Dependencies**:
  - `slidingpopups.h` effect class.
  - KWin plugin factory macro system.
- **Integration role**: Enables KWin to instantiate this effect from plugin metadata when supported.
- **Risks**: Wrong metadata filename or support predicate mismatch would prevent loading.
- **Study notes**: Minimal bootstrap; no animation logic here.

---

### `sources/desktop/kwin/src/plugins/slidingpopups/metadata.json`
- **Purpose**: Plugin manifest (name, description, category, license, defaults, i18n strings).
- **Important symbols/config**:
  - `KPlugin.Category = "Appearance"`.
  - `EnabledByDefault = true`.
  - `Name = "Sliding popups"`, localized variants.
  - `Description = "Slide Plasma popups in and out"`, localized variants.
- **Dependencies**:
  - Consumed by KDE/KPlugin infrastructure and referenced by factory macro (`metadata.json.stripped` generated form).
- **Integration role**: Defines discoverability and default enablement in KWin effects UI.
- **Risks**: Metadata drift (name/category/default flags) affects UX and activation expectations, not core animation logic.
- **Study notes**: High localization coverage; behavior control is elsewhere.

---

### `sources/desktop/kwin/src/plugins/slidingpopups/slidingpopups.cpp`
- **Purpose**: Implements popup slide-in/slide-out animation behavior for Wayland/internal/input-panel windows.
- **Important symbols/config**:
  - Static lifecycle:
    - `SlideManagerInterface *s_slideManager`
    - `QTimer *s_slideManagerRemoveTimer` (deferred teardown on compositor restart).
  - Core state:
    - `m_animations` (active timelines by `EffectWindow*`).
    - `m_animationsData` (per-window slide config: location, offset, durations, length).
  - Hooks:
    - `windowAdded`, `windowClosed`, `windowDeleted`, `windowHiddenChanged`.
    - global stop triggers: desktop switch, fullscreen effect change, screen locking.
  - Rendering flow:
    - `prePaintWindow`: advance timeline + mark transformed.
    - `paintWindow`: apply translation/opacity by `Location` and timeline value.
    - `postPaintScreen`: request repaint on damaged area; clear finished animations and forced blur/contrast roles.
  - Config handling:
    - `reconfigure()` reads `SlideInTime/SlideOutTime`; defaults to `200ms` when config is `0`.
- **Dependencies**:
  - KWin effect framework (`Effect`, `EffectsHandler`, `TimeLine`, window roles).
  - Wayland slide protocol types (`SurfaceInterface`, `SlideInterface`, `SlideManagerInterface`).
  - Qt (`QTimer`, event filter, dynamic property change).
  - `KWindowEffects::SlideFromLocation` for internal window property mapping.
- **Integration role**:
  - Bridges popup producers (Wayland `slideOnShowHide`, internal `kwin_slide` properties, input panel) into KWin’s compositor animation pipeline.
  - Requests blur/background contrast during motion for visual coherence.
- **Risks**:
  - `m_animationsData.remove(w)` in `slotWindowDeleted` plus later `m_animationsData[w]` access pattern can reinsert default-initialized entries; this is sensitive because `AnimationData` fields are not explicitly defaulted in the struct.
  - Raw pointer keyed containers (`EffectWindow*`) rely on orderly window lifecycle signaling.
  - Static manager/timer coupling assumes singleton-style sequencing across effect reload/restart.
- **Study notes**:
  - Slide direction is via `Location`; easing uses `OutCubic` in both directions (reverse playback for slide-out).
  - Damage is bounded with `damagedLogicalArea()` and mapped to device coords for repaint efficiency.
  - Effect explicitly does **not** block direct scanout (`blocksDirectScanout() == false`).

---

### `sources/desktop/kwin/src/plugins/slidingpopups/slidingpopups.h`
- **Purpose**: Declares `SlidingPopupsEffect` API, lifecycle hooks, animation data structures, and Qt properties.
- **Important symbols/config**:
  - Inherits `Effect`.
  - `Q_PROPERTY(int slideInDuration READ slideInDuration)` / `slideOutDuration`.
  - Chain priority: `requestedEffectChainPosition() = 40`.
  - Runtime capability gate: `static bool supported()`.
  - Key private helpers: `setupAnimData`, `setupInternalWindowSlide`, `setupSlideData`, `setupInputPanelSlide`, `damagedLogicalArea`.
  - Data models:
    - `Animation` (timeline + refs + per-window item effect).
    - `AnimationData` (offset/location/durations/slideLength).
- **Dependencies**:
  - KWin effect/window/timeline/item headers, Qt object model.
- **Integration role**: Defines contract consumed by factory (`main.cpp`) and implementation (`slidingpopups.cpp`) in KWin effect chain.
- **Risks**:
  - `AnimationData` has primitive members without in-struct defaults, so correctness depends on all write paths initializing before use.
- **Study notes**:
  - Exposes durations as int milliseconds for config/UI/property consumers while storing internally as `std::chrono::milliseconds`.

---

### `sources/desktop/kwin/src/plugins/slidingpopups/slidingpopups.kcfg`
- **Purpose**: Declares user-configurable effect settings schema.
- **Important symbols/config**:
  - Group: `Effect-slidingpopups`.
  - Entries:
    - `SlideInTime` (`Int`, default `0`)
    - `SlideOutTime` (`Int`, default `0`)
- **Dependencies**:
  - KDE KConfigXT schema consumed by generated config class.
- **Integration role**: Provides persistent settings source for `reconfigure()`.
- **Risks**:
  - Default `0` is sentinel behavior; code must keep explicit fallback mapping (currently to 200ms).
- **Study notes**:
  - Schema is intentionally minimal; most behavior is protocol/property-driven per window.

---

### `sources/desktop/kwin/src/plugins/slidingpopups/slidingpopupsconfig.kcfgc`
- **Purpose**: KConfigXT codegen control file for the sliding popups config class.
- **Important symbols/config**:
  - `File=slidingpopups.kcfg`
  - `ClassName=SlidingPopupsConfig`
  - `NameSpace=KWin`
  - `Singleton=true`
  - `Mutators=true`
- **Dependencies**:
  - `kconfig_add_kcfg_files` build macro in CMake.
- **Integration role**: Generates `SlidingPopupsConfig` API used by effect constructor/reconfigure.
- **Risks**:
  - Changing singleton/mutator generation affects call sites expecting `SlidingPopupsConfig::self()/instance(...)`.
- **Study notes**:
  - This file explains why config is read via singleton pattern in implementation.

