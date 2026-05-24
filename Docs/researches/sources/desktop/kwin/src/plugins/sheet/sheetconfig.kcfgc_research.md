# Research: sources/desktop/kwin/src/plugins/sheet/sheetconfig.kcfgc

Source group: `group-011386-892781b9f2c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/sheet/CMakeLists.txt`
- **Purpose:** Build definition for the KWin built-in `sheet` effect plugin.
- **Important symbols/configuration:**  
  - `set(sheet_SOURCES ...)` defines `main.cpp`, `sheet.cpp`.
  - `kconfig_add_kcfg_files(sheet_SOURCES sheetconfig.kcfgc)` generates config-access code from KConfig metadata.
  - `kwin_add_builtin_effect(sheet ${sheet_SOURCES})` registers it as a built-in effect target.
  - `target_link_libraries(... kwin KF6::ConfigGui)` wires runtime and config GUI dependencies.
- **Dependencies:** KWin build macros/functions and KDE Frameworks `KF6::ConfigGui`.
- **Integration role:** Entry point for compilation/linkage; also triggers KConfig codegen pipeline for runtime config access in `sheet.cpp`.
- **Risks:** Build can silently break if `sheetconfig.kcfgc`/`sheet.kcfg` schema changes without corresponding source updates.

## FILE: `sources/desktop/kwin/src/plugins/sheet/main.cpp`
- **Purpose:** Plugin factory wiring for `SheetEffect`.
- **Important symbols/configuration:**  
  - `KWIN_EFFECT_FACTORY_SUPPORTED(SheetEffect, "metadata.json.stripped", return SheetEffect::supported();)` binds metadata and support gate.
- **Dependencies:** `sheet.h` plus KWin effect factory macro infrastructure.
- **Integration role:** Controls runtime instantiation and advertises capability via `SheetEffect::supported()`.
- **Risks:** If `supported()` logic is too strict/loose, plugin availability can mismatch actual rendering capabilities.

## FILE: `sources/desktop/kwin/src/plugins/sheet/metadata.json`
- **Purpose:** User-facing plugin metadata (name, description, localization, defaults, license/category).
- **Important symbols/configuration:**  
  - `EnabledByDefault: false` (effect is opt-in).
  - `Category: "Appearance"`, `License: "GPL"`, `Name: "Sheet"`.
  - Extensive localized `Name[...]` and `Description[...]`.
- **Dependencies:** Read by KPlugin/KWin metadata loader; referenced by factory (`metadata.json.stripped`).
- **Integration role:** Governs discoverability in effect settings UI and i18n presentation.
- **Risks:** Localization drift or inconsistent translations; disabling-by-default may hide regressions until manually enabled.

## FILE: `sources/desktop/kwin/src/plugins/sheet/sheet.cpp`
- **Purpose:** Core animation behavior for modal “sheet” open/close transitions.
- **Important symbols/configuration:**  
  - `SheetEffect::SheetEffect()` initializes config and connects to `windowAdded`/`windowClosed`.
  - `reconfigure()` reads `SheetConfig::animationTime()` with fallback `300ms`.
  - `prePaintWindow()` advances per-window `TimeLine` and marks transformed state.
  - `apply()` performs matrix-based geometric transform (scale, translate, rotate) and opacity fade by timeline value `t`.
  - `postPaintScreen()` repaints active animations, cleans completed ones, and `unredirect()`s windows.
  - `slotWindowAdded()` starts forward animation; `slotWindowClosed()` starts backward animation unless skipped.
  - `isSheetWindow()` currently `return w->isModal();`.
  - `findClosestParentWindow()` scans stacking order for parent whose `findModal() == w`.
- **Dependencies:**  
  - Generated `sheetconfig.h` from KConfig.
  - KWin effect APIs: `EffectsHandler`, `OffscreenEffect`, `EffectWindow`, `TimeLine`, repaint/redirect hooks.
  - Qt math/render types: `QMatrix4x4`, `QEasingCurve`, trigonometric helpers.
- **Integration role:** Runtime effect engine hook chain (pre-paint, paint apply, post-paint) for modal windows, using offscreen redirection.
- **Risks:**  
  - Geometry assumptions (`rect.height()`, aspect/frustum math) could be fragile for extreme or degenerate window sizes.
  - `Linear` easing may feel abrupt versus more natural curves.
  - Parent detection via stacking-order reverse search may fail in unusual modal-parent relationships.
  - `AnimationTime == 0` semantic overload (means “use default 300ms”) may confuse config tooling/users.
- **Study notes:** This file is the behavioral heart; focus review/testing on timeline lifecycle, redirect/unredirect correctness, and transform math stability.

## FILE: `sources/desktop/kwin/src/plugins/sheet/sheet.h`
- **Purpose:** Public class definition for the sheet effect implementation.
- **Important symbols/configuration:**  
  - `class SheetEffect : public OffscreenEffect`.
  - `Q_PROPERTY(int duration READ duration)` exposes runtime duration.
  - Overridden hooks: `reconfigure`, `prePaintWindow`, `postPaintScreen`, `isActive`, `apply`.
  - `requestedEffectChainPosition()` inline returns `60` (ordering in effect chain).
  - `Animation` struct stores `EffectWindowDeletedRef`, `TimeLine`, `parentY`.
  - `QHash<EffectWindow *, Animation> m_animations` tracks active per-window animations.
- **Dependencies:** KWin effect headers (`effectwindow.h`, `offscreeneffect.h`, `timeline.h`), Qt object system.
- **Integration role:** Defines effect lifecycle contract and data model consumed by `sheet.cpp`.
- **Risks:** Raw pointer keys in `QHash` rely on deletion-safe handling via `EffectWindowDeletedRef` and cleanup timing; lifecycle bugs here can produce stale animation entries.

## FILE: `sources/desktop/kwin/src/plugins/sheet/sheet.kcfg`
- **Purpose:** Declarative KConfig schema for this effect.
- **Important symbols/configuration:**  
  - Group: `Effect-sheet`.
  - Entry: `AnimationTime` (`Int`, default `0`).
  - `<kcfgfile arg="true"/>` indicates runtime-selected config file argument.
- **Dependencies:** Consumed by KConfig code generation (`kcfgc`) into `SheetConfig`.
- **Integration role:** Source of persisted config read in `SheetEffect::reconfigure()`.
- **Risks:** `0` default is interpreted in code as “use built-in default duration,” not literal zero-duration animation.

## FILE: `sources/desktop/kwin/src/plugins/sheet/sheetconfig.kcfgc`
- **Purpose:** KConfig codegen control file for producing C++ config accessors.
- **Important symbols/configuration:**  
  - `File=sheet.kcfg`
  - `ClassName=SheetConfig`
  - `NameSpace=KWin`
  - `Singleton=true`
  - `Mutators=true`
- **Dependencies:** KConfig compiler tooling in build system (`kconfig_add_kcfg_files`).
- **Integration role:** Enables `SheetConfig::self()/instance()/read()` usage in effect code.
- **Risks:** Changing singleton/mutator behavior impacts call sites and threading/lifecycle assumptions in effect initialization and reconfigure paths.

