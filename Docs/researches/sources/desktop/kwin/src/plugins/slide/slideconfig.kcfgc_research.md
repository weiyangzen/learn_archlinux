# Research: sources/desktop/kwin/src/plugins/slide/slideconfig.kcfgc

Source group: `group-011391-9d4c6e630154`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/slide/CMakeLists.txt`
- **Purpose:** Builds the Slide KWin effect and (optionally) its KCM config module.
- **Important symbols/config:** `slide_SOURCES`, `kconfig_add_kcfg_files(...)`, `kwin_add_builtin_effect(slide ...)`, `KWIN_BUILD_KCMS` gate.
- **Dependencies:** Core effect links to `kwin`, `KF6::ConfigGui`; config module links `KF6::KCMUtils`, `KF6::CoreAddons`, `KF6::I18n`, `Qt::DBus`, `KWinEffectsInterface`.
- **Integration role:** Wires source files + generated KConfig code (`slideconfig.kcfgc`) into runtime effect and settings UI plugin.
- **Risks/study notes:** Build is feature-flagged (`KWIN_BUILD_KCMS`), so config UI may be absent in some builds; generated KConfig artifacts are central to both runtime and KCM consistency.

### `sources/desktop/kwin/src/plugins/slide/main.cpp`
- **Purpose:** Entry point registering the effect plugin.
- **Important symbols/config:** `KWIN_EFFECT_FACTORY_SUPPORTED(SlideEffect, "metadata.json.stripped", return SlideEffect::supported(); )`.
- **Dependencies:** `slide.h`, KWin plugin factory macro/moc pipeline.
- **Integration role:** Connects metadata + runtime support check to KWin’s effect loader.
- **Risks/study notes:** If `supported()` logic is too strict/loose, plugin load behavior changes globally.

### `sources/desktop/kwin/src/plugins/slide/metadata.json`
- **Purpose:** Declares plugin metadata, i18n name/description, defaults, config module binding.
- **Important symbols/config:** `EnabledByDefault: true`, `X-KDE-ConfigModule: "kwin_slide_config"`, `org.kde.kwin.effect.exclusiveGroup: "desktop-animations"`.
- **Dependencies:** KPlugin/KWin metadata schema; config module target name must match build output.
- **Integration role:** Drives discoverability in effect settings and conflict/exclusivity behavior.
- **Risks/study notes:** Misaligned `X-KDE-ConfigModule` or `exclusiveGroup` causes broken settings link or effect conflicts; wide translation surface increases maintenance overhead.

### `sources/desktop/kwin/src/plugins/slide/slide.cpp`
- **Purpose:** Full runtime behavior of desktop slide animation (gesture + animated transitions), per-screen state management, painting/transforms.
- **Important symbols/config:**  
  - `SlideEffect` orchestrates lifecycle and signal wiring (`desktopChanged`, `desktopChanging`, `windowAdded/Deleted`, screen/desktop topology changes).  
  - `SlideEffectScreen` holds per-output animation state (`State`, `m_motionX/Y`, `m_paintCtx`, `m_windowData`).  
  - Config values: `m_hGap`, `m_vGap`, `m_slideBackground`.
- **Dependencies:** KWin effects API (`effects`, `EffectWindow`, paint hooks), virtual desktop grid APIs, `SpringMotion`, generated `SlideConfig`.
- **Integration role:** Sits in render pipeline (`prePaintScreen`, `paintScreen`, `prePaintWindow`, `paintWindow`, `postPaintScreen`) and claims full-screen effect ownership during transitions.
- **Risks/study notes:**  
  - `prePaintScreen()` desktop visibility selection uses `includedX/includedY` flags that are not reset per desktop iteration; this can over-include desktops after first matches.  
  - `buildClipRegion()` appears unused in this file (potential dead logic or legacy artifact).  
  - Complex wrap/optimize logic (`optimizePath`, `constrainToDrawableRange`, positive-coordinate forcing) is correctness-sensitive under nontrivial desktop grids/multi-monitor layouts.  
  - Cleanup paths are broad (`finishedSwitching()` clears per-screen map and resets window data), so race/order with screen add/remove or activity switches is important to test.

### `sources/desktop/kwin/src/plugins/slide/slide.h`
- **Purpose:** Declares effect classes, state model, paint/event hooks, and inline helpers.
- **Important symbols/config:** `SlideEffect`, `SlideEffectScreen`, `State {Inactive, ActiveAnimation, ActiveGesture}`, `Q_PROPERTY` for `horizontalGap/verticalGap/slideBackground`.
- **Dependencies:** KWin effect interfaces (`Effect`, `EffectWindow`, timeline/clock), `SpringMotion`.
- **Integration role:** Defines the public/override contract KWin uses to run and order the effect (`requestedEffectChainPosition() = 50`).
- **Risks/study notes:** Header comments document key coordinate model; respecting “desktop units” vs pixel conversions is critical when modifying rendering behavior.

### `sources/desktop/kwin/src/plugins/slide/slide.kcfg`
- **Purpose:** Defines persisted settings schema for effect.
- **Important symbols/config:** `HorizontalGap` default `45`, `VerticalGap` default `20`, `SlideBackground` default `true`, group `Effect-slide`.
- **Dependencies:** KDE KConfigXT schema.
- **Integration role:** Source of generated `SlideConfig` used by runtime effect and KCM UI binding.
- **Risks/study notes:** Type/default changes affect both UX defaults and runtime physics/layout; keep in sync with UI constraints.

### `sources/desktop/kwin/src/plugins/slide/slide_config.cpp`
- **Purpose:** Implements KCModule for editing slide effect settings.
- **Important symbols/config:** `K_PLUGIN_CLASS(KWin::SlideEffectConfig)`, `addConfig(SlideConfig::self(), widget())`, DBus call `reconfigureEffect("slide")` on save.
- **Dependencies:** `config-kwin.h` (`KWIN_CONFIG`), generated `SlideConfig`, `OrgKdeKwinEffectsInterface` over session DBus.
- **Integration role:** Bridges UI edits to persisted config and triggers live runtime reload.
- **Risks/study notes:** DBus reconfigure path is runtime-critical; if bus/service/object path changes, save won’t hot-apply.

### `sources/desktop/kwin/src/plugins/slide/slide_config.h`
- **Purpose:** Declares `SlideEffectConfig` KCModule class.
- **Important symbols/config:** `save() override`, embedded `Ui::SlideEffectConfig m_ui`.
- **Dependencies:** `KCModule`, generated UI header.
- **Integration role:** Thin declaration layer for plugin-exposed settings page.
- **Risks/study notes:** Minimal risk here; behavior lives in cpp/ui/kcfg wiring.

### `sources/desktop/kwin/src/plugins/slide/slide_config.ui`
- **Purpose:** Qt Designer UI for effect settings.
- **Important symbols/config:** `kcfg_HorizontalGap`, `kcfg_VerticalGap`, `kcfg_SlideBackground`; spinbox max `1000`, step `5`.
- **Dependencies:** KConfig dialog naming convention (`kcfg_*`) for auto-binding.
- **Integration role:** User-facing controls map directly to `slide.kcfg` entries.
- **Risks/study notes:** UI ranges allow large gaps; extreme values could produce awkward or expensive rendering behavior.

### `sources/desktop/kwin/src/plugins/slide/slideconfig.kcfgc`
- **Purpose:** KConfigXT codegen instructions.
- **Important symbols/config:** `File=slide.kcfg`, `ClassName=SlideConfig`, `NameSpace=KWin`, `Singleton=true`, `Mutators=true`.
- **Dependencies:** KConfigXT generator tooling.
- **Integration role:** Produces the `SlideConfig` API consumed by both effect and KCM.
- **Risks/study notes:** Singleton + mutators simplify usage but centralize state; unintended mutation can affect global effect behavior.

### `sources/desktop/kwin/src/plugins/slide/springmotion.cpp`
- **Purpose:** Implements 1D spring-damper motion used for smooth slide animation.
- **Important symbols/config:** RK4 integrator (`integrate`), `evaluate`, interpolation via `lerp`, early-stop `epsilon`, `advance(std::chrono::milliseconds)`.
- **Dependencies:** `<cmath>`, Qt `qreal`, chrono.
- **Integration role:** Provides physically motivated position/velocity progression for X/Y desktop-space animation.
- **Risks/study notes:**  
  - Handles infinite spring constant (animation time factor zero) by snapping to anchor.  
  - Fixed timestep (`1/100s`) + interpolation balances stability/smoothness; tuning impacts feel/perf.  
  - Minor doc typo (“sping constant”) in header counterpart, not functional.

### `sources/desktop/kwin/src/plugins/slide/springmotion.h`
- **Purpose:** Public API for spring simulation primitive.
- **Important symbols/config:** `SpringMotion`, `State`, `Slope`, setters/getters for `anchor`, `position`, `velocity`, `epsilon`, plus `springConstant/dampingRatio`.
- **Dependencies:** `QtGlobal`, `<chrono>`.
- **Integration role:** Reusable motion component consumed by `SlideEffectScreen` for both axes.
- **Risks/study notes:** API assumes 1D composition; callers must convert between desktop units and pixel-space consistently (as done in `slide.cpp`).

