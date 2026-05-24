# Research: sources/desktop/kwin/src/plugins/blur/blurconfig.kcfgc

Source group: `group-011287-559382ec3c44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/blur/CMakeLists.txt`
- **Purpose:** Build wiring for the KWin Blur effect runtime plugin plus optional KCM config module.
- **Important symbols/configuration:**
  - `blur_SOURCES` includes `blur.cpp`, `blur.qrc`, `main.cpp`.
  - `kconfig_add_kcfg_files(... blurconfig.kcfgc)` generates `BlurConfig`.
  - `kwin_add_builtin_effect(blur ...)` registers effect as built-in.
  - `if (KWIN_BUILD_KCMS)` gates settings UI build.
- **Dependencies:**
  - Runtime effect: `kwin`, `KF6::ConfigGui`, `KDecoration3::KDecoration`.
  - Config module: `KF6::KCMUtils`, `CoreAddons`, `I18n`, `Qt::DBus`, `KWinEffectsInterface`.
- **Integration role:** Connects shader/resource/config code into KWin effect pipeline and optional System Settings KCM.
- **Risks:** Feature split by `KWIN_BUILD_KCMS`; runtime blur can exist without settings UI, so defaults/config file correctness become important.

---

### FILE: `sources/desktop/kwin/src/plugins/blur/blur.cpp`
- **Purpose:** Full implementation of blur rendering, blur-region tracking, config reload, and window lifecycle hooks.
- **Important symbols/configuration:**
  - `BlurEffect` ctor loads shaders for passes: `m_downsamplePass`, `m_upsamplePass`, `m_onscreenPass`, `m_roundedOnscreenPass`, `m_noisePass`.
  - `initBlurStrengthValues()` maps UI blur strength (15 steps) to dual Kawase iteration/offset presets via `blurOffsets`.
  - `reconfigure()` reads `BlurConfig` (`BlurStrength`, `NoiseStrength`, `Saturation`) and updates render parameters.
  - `updateBlurRegion()` merges blur sources from X11 atom (`_KDE_NET_WM_BLUR_BEHIND_REGION`), Wayland surface blur region, internal window dynamic property `kwin_blur`, and decoration blur region.
  - `blur()` executes the rendering pipeline: capture background -> downsample chain -> upsample chain -> onscreen draw (rounded or regular shader) -> optional additive noise.
- **Dependencies:**
  - KWin effect/rendering APIs (`EffectWindow`, `RenderTarget`, `RenderViewport`, `BackgroundEffectItem`, `GLTexture`, `GLFramebuffer`, `ShaderManager`).
  - Wayland background effect manager (`backgroundEffect_v1` capability).
  - Optional X11 property path under `KWIN_BUILD_X11`.
  - Qt GUI/OpenGL utilities and KConfig-generated `BlurConfig`.
- **Integration role:** Core compositor effect in chain position 20; subscribes to window added/deleted, view removal, property changes, and decoration/blur-region change signals.
- **Risks:**
  - Heavy GPU/memory usage scales with blur region size and iteration count; likely performance-sensitive on low-end GPUs.
  - `reconfigure()` assumes blur-strength index valid; malformed external config could cause out-of-range access.
  - `shouldBlur()` uses `&&` when checking non-1.0 x/y scales, so one-axis scaling may bypass the “transformed” guard.
  - Frequent reallocation risk when window blur bounds/format change.
- **Study notes:** This file is the algorithmic center; follow execution in order: `drawWindow()` -> `blur()` plus region provenance in `updateBlurRegion()`.

---

### FILE: `sources/desktop/kwin/src/plugins/blur/blur.h`
- **Purpose:** Public/private declarations for blur effect state, render caches, and per-window metadata.
- **Important symbols/configuration:**
  - `BlurRenderData`: per-view framebuffer/texture chain.
  - `BlurEffectData`: content/frame regions + per-view render cache + `BackgroundEffectItem`.
  - `BlurEffect` overrides: `reconfigure`, `prePaintScreen`, `drawWindow`, `isActive`, `blocksDirectScanout`, `eventFilter`, `provides`.
  - Pass structs store shader handles and uniform locations for each render stage.
- **Dependencies:** KWin `Effect` base class, OpenGL utility types, scene/item abstractions, Qt container/signal types.
- **Integration role:** Defines effect interface contract with compositor and encapsulates window/view-scoped cache ownership.
- **Risks:** Raw pointer keys (`EffectWindow*`, `RenderView*`) require strict lifecycle cleanup; code handles this via delete/view-removed slots, but stale-pointer bugs are high-impact if cleanup regresses.
- **Study notes:** Use this header as map of state ownership before reading `blur.cpp`.

---

### FILE: `sources/desktop/kwin/src/plugins/blur/blur.kcfg`
- **Purpose:** Declarative config schema for blur settings.
- **Important symbols/configuration:**
  - Group: `Effect-blur`
  - Entries: `BlurStrength` (default `15`), `NoiseStrength` (default `5`), `Saturation` (default `150`).
- **Dependencies:** Consumed by KDE KConfigXT generator and bound to UI via `kcfg_` widgets.
- **Integration role:** Single source of truth for persisted user tunables used by runtime effect.
- **Risks:** If values fall outside UI-expected bounds (manual edits), runtime indexing/math may become unsafe.

---

### FILE: `sources/desktop/kwin/src/plugins/blur/blur.qrc`
- **Purpose:** Qt resource manifest for blur shaders.
- **Important symbols/configuration:** Prefix `/effects/blur/` containing `vertex.vert`, downsample/upsample/noise/onscreen shaders, and rounded variants.
- **Dependencies:** `Q_INIT_RESOURCE(blur)` in effect constructor; shader loader uses `:/effects/blur/...`.
- **Integration role:** Makes shader assets available from static/built-in effect binary.
- **Risks:** Missing/renamed entries cause shader load failure and effect invalidation at startup.

---

### FILE: `sources/desktop/kwin/src/plugins/blur/blur_config.cpp`
- **Purpose:** KCM module implementation for blur settings UI and apply flow.
- **Important symbols/configuration:**
  - `K_PLUGIN_CLASS(KWin::BlurEffectConfig)` exports module.
  - Constructor calls `BlurConfig::instance(KWIN_CONFIG)` and `addConfig(...)` for auto-binding/saving.
  - `save()` triggers D-Bus `OrgKdeKwinEffectsInterface::reconfigureEffect("blur")`.
- **Dependencies:** `KCModule`, generated `BlurConfig`, KWin effects D-Bus interface.
- **Integration role:** Bridge from System Settings to live compositor reconfiguration.
- **Risks:** D-Bus call failure would leave saved config unapplied until next reload/restart.

---

### FILE: `sources/desktop/kwin/src/plugins/blur/blur_config.h`
- **Purpose:** Declares the blur KCM class.
- **Important symbols/configuration:** `class BlurEffectConfig : public KCModule`, override `save()`, contains `Ui::BlurEffectConfig ui`.
- **Dependencies:** `KCModule`, generated `ui_blur_config.h`.
- **Integration role:** Type definition used by plugin factory/KCM loader.
- **Risks:** Minimal; mostly structural header.

---

### FILE: `sources/desktop/kwin/src/plugins/blur/blur_config.ui`
- **Purpose:** Qt Designer UI for blur effect settings.
- **Important symbols/configuration:**
  - `kcfg_BlurStrength`: slider `1..15`.
  - `kcfg_NoiseStrength`: slider up to `14`.
  - `kcfg_Saturation`: slider `100..500` step `25`.
  - `kcfg_` naming is key for KConfigXT auto-binding.
- **Dependencies:** Loaded via `ki18n_wrap_ui`; bound by `addConfig`.
- **Integration role:** User-facing controls for parameters consumed in `BlurEffect::reconfigure()`.
- **Risks:** Label naming appears semantically swapped for saturation endpoint labels (`Strong`/`None` widget names), which can confuse maintenance/localization even if visible text is correct.

---

### FILE: `sources/desktop/kwin/src/plugins/blur/blurconfig.kcfgc`
- **Purpose:** KConfigXT codegen instructions.
- **Important symbols/configuration:**
  - `File=blur.kcfg`
  - `ClassName=BlurConfig`
  - `NameSpace=KWin`
  - `Singleton=true`, `Mutators=true`
- **Dependencies:** KDE build tooling generates `blurconfig.h/cpp`.
- **Integration role:** Produces the shared config API used by runtime effect and KCM.
- **Risks:** Singleton/shared mutable config implies global state; incorrect usage order can cause stale reads if not re-read.

---

### FILE: `sources/desktop/kwin/src/plugins/blur/main.cpp`
- **Purpose:** Effect plugin entry/registration glue.
- **Important symbols/configuration:** `KWIN_EFFECT_FACTORY_SUPPORTED_ENABLED(BlurEffect, "metadata.json.stripped", supported(), enabledByDefault())`.
- **Dependencies:** KWin effect factory macros and `BlurEffect`.
- **Integration role:** Exposes blur effect to KWin plugin loader with runtime support/default-enable gating.
- **Risks:** If `supported()`/`enabledByDefault()` logic is too strict/lenient, effect availability can mismatch user expectations.

---

### FILE: `sources/desktop/kwin/src/plugins/blur/metadata.json`
- **Purpose:** Plugin metadata and translations.
- **Important symbols/configuration:**
  - `KPlugin.Name`: “Blur”; `Category`: “Appearance”; extensive localized names/descriptions.
  - `EnabledByDefault: true`.
  - `X-KDE-ConfigModule: "kwin_blur_config"` links to KCM module.
  - `org.kde.kwin.effect.enabledByDefaultMethod: true` indicates runtime method decides default state.
- **Dependencies:** Consumed by KDE plugin infrastructure and KWin effect manager.
- **Integration role:** Discovery/UI metadata, localization, and config-module linkage.
- **Risks:** Metadata drift (name/module id mismatch) breaks settings integration or plugin discoverability.

