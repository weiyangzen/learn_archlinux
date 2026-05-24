# Research: sources/desktop/kwin/src/plugins/slideback/motionmanager.cpp

Source group: `group-011392-6d30e3aa7de6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/slideback/CMakeLists.txt`
- Purpose: Builds the built-in KWin effect plugin `slideback`.
- Important symbols/configuration: `kwin_add_builtin_effect(slideback)`, `target_sources(...)` with `main.cpp`, `motionmanager.cpp`, `slideback.cpp`, and link to `kwin`.
- Dependencies: KWin effect build macros and core `kwin` target.
- Integration role: Registers this effect as part of KWin’s in-tree effects bundle (not an external plugin build here).
- Risks: Build/link failures if effect API changes in `kwin`; source list must stay aligned with actual implementation files.
- Study notes: This file confirms composition boundaries: factory entrypoint, effect logic, and motion helper are split across three compilation units.

## `sources/desktop/kwin/src/plugins/slideback/main.cpp`
- Purpose: Declares the plugin factory for `SlideBackEffect`.
- Important symbols/configuration: `KWIN_EFFECT_FACTORY(SlideBackEffect, "metadata.json.stripped")`.
- Dependencies: `slideback.h`, KWin plugin factory macro system, generated/processed metadata payload.
- Integration role: Connects runtime plugin loading to the effect class and metadata contract.
- Risks: Factory/metadata name mismatch would prevent effect discovery/loading.
- Study notes: Very thin bootstrap file; behavior is entirely in `slideback.cpp` and `motionmanager.*`.

## `sources/desktop/kwin/src/plugins/slideback/metadata.json`
- Purpose: Declares user-facing plugin metadata, category, translations, and defaults.
- Important symbols/configuration: `Category: "Focus"`, `EnabledByDefault: false`, `License: "GPL"`, localized `Name`/`Description`.
- Dependencies: KDE plugin metadata schema (`KPlugin` block), translation infrastructure.
- Integration role: Drives effect listing, localization, categorization, and default enablement in KWin settings/UI.
- Risks: Inconsistent translation strings or malformed JSON would break metadata parsing; disabled-by-default means behavior may be untested by many users unless explicitly enabled.
- Study notes: The effect’s intended UX is explicit: move overlapping windows backward when another window is raised.

## `sources/desktop/kwin/src/plugins/slideback/motionmanager.cpp`
- Purpose: Implements motion dynamics and per-window transform management used by visual effects.
- Important symbols/configuration: `Motion1D`, `Motion2D`, `WindowMotionManager`; tunables `strength`/`smoothness`; global animation scaling via `effects->animationTimeFactor()`.
- Dependencies: `EffectWindow`, paint pipeline data (`WindowPaintData`), Qt containers/math types (`QHash`, `QSet`, `QPointF`, `QRectF`), global `effects`.
- Integration role: Provides reusable interpolation/transform application for windows (translation + scale), and active-motion tracking for repaint decisions.
- Risks:  
  - Assertions in `moveWindow()` require prior `manage()`; misuse can crash debug builds.  
  - Several TODOs indicate known edge cases (external window moves, combining with other transform managers, stacking-order hit testing).  
  - Small-oscillation thresholds are heuristic and could cause visual snapping.
- Study notes: Core control flow is `manage -> moveWindow -> calculate per frame -> apply during paint -> unmanage/reset`.

## `sources/desktop/kwin/src/plugins/slideback/motionmanager.h`
- Purpose: Declares generic motion template plus the window motion manager API used by effects.
- Important symbols/configuration:  
  - Template `Motion<T>` with `calculate()` and `finish()`.  
  - `WindowMotionManager` methods: `manage`, `unmanage`, `calculate`, `apply`, `moveWindow`, `transformedGeometry`, `targetGeometry`, `windowAtPoint`.
- Dependencies: `effect/effecthandler.h` types, Qt geometry/container types, `KWIN_EXPORT`.
- Integration role: Public helper contract for effect authors; allows effect code to be mostly policy while this class handles animation state mechanics.
- Risks: Template assumes arithmetic operations on `T` (`+`, `-`, scalar multiply/divide, equality), so only compatible types are safe.
- Study notes: Time independence is approximated by fixed substeps (`msec/5`), not strict physics integration.

## `sources/desktop/kwin/src/plugins/slideback/slideback.cpp`
- Purpose: Implements Slide Back effect behavior across stacking changes and paint lifecycle.
- Important symbols/configuration:  
  - Event wiring in ctor: `windowAdded`, `windowDeleted`, `stackingOrderChanged`, `tabBoxAdded/Closed`.  
  - State: `oldStackingOrder`, `usableOldStackingOrder`, `m_justMapped`, `m_upmostWindow`, `elevatedList`, `coveringWindows`, `destinationList`, `m_tabboxActive`.  
  - Motion integration: `motionManager.calculate/apply/manage/moveWindow/unmanage`.
- Dependencies: KWin effect lifecycle (`prePaintScreen`, `prePaintWindow`, `paintWindow`, `postPaintScreen`), `EffectsHandler`, `RenderViewport`, `AnimationClock`.
- Integration role: Detects when a different top usable window is raised, computes shortest slide vector for overlapping windows, elevates impacted windows, animates them away, then restores positions/elevation when safe.
- Risks:  
  - Multiple mutable lists/hashes tracking same windows can desync under complex window churn.  
  - Uses geometry intersection heuristics; modal groups and overlapping elevated windows may create hard-to-reason transitions.  
  - Tabbox/fullscreen bypass logic may skip expected transitions during rapid focus changes.
- Study notes: Important helper policies are `isWindowUsable()`, `usableWindows()`, `getModalGroupGeometry()`, and `getSlideDestination()`.

## `sources/desktop/kwin/src/plugins/slideback/slideback.h`
- Purpose: Declares `SlideBackEffect` class and its lifecycle/signal-slot interface.
- Important symbols/configuration:  
  - Inherits `Effect`; overrides paint/prepaint/screen hooks and `isActive()`.  
  - Fixed chain position `requestedEffectChainPosition() = 50`.  
  - Internal motion/state members mirror runtime behavior in `slideback.cpp`.
- Dependencies: `effect/effect.h`, `effect/timeline.h`, `plugins/slideback/motionmanager.h`, Qt `Q_OBJECT`/slots.
- Integration role: Defines effect’s public KWin hook surface and encapsulated state machine for focus/stacking-driven sliding.
- Risks: Chain position conflicts with other effects can alter visual composition order.
- Study notes: Header cleanly separates policy helpers (`windowRaised`, geometry/usability checks) from framework callbacks, making call graph tracing straightforward.

