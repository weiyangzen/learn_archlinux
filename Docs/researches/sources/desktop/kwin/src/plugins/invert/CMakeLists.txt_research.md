# Research: sources/desktop/kwin/src/plugins/invert/CMakeLists.txt

Source group: `group-011332-8b9e725cbe38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/invert/CMakeLists.txt`
- **Purpose:** Defines build inputs for KWin’s built-in `invert` effect plugin.
- **Important symbols/config:** `invert_SOURCES` includes `invert.cpp`, `invert.qrc`, `main.cpp`; `kwin_add_builtin_effect(invert ...)` registers it as an internal effect target.
- **Dependencies:** Links against `kwin`, `KF6::GlobalAccel` (shortcuts), and `KF6::I18n` (translated action text).
- **Integration role:** Connects source/resource files to KWin’s effect build pipeline so the effect is compiled into KWin rather than shipped as an external plugin.
- **Risks:** Missing link deps or omitted `.qrc` would break runtime behavior (e.g., shader resource load failure).
- **Study notes:** `kwin_add_builtin_effect` is the key macro to trace for how metadata and factory registration are wired.

### `sources/desktop/kwin/src/plugins/invert/invert.cpp`
- **Purpose:** Implements runtime behavior for screen/window color inversion via an OpenGL shader and global shortcuts.
- **Important symbols/config:** `InvertEffect` state (`m_inited`, `m_valid`, `m_shader`, `m_allWindows`, `m_windows`); shortcuts: `Ctrl+Meta+I` (toggle global), `Ctrl+Meta+U` (toggle active window); `supported()` gates to `OpenGLCompositing`; `provides(ScreenInversion)`.
- **Dependencies:** KWin effect API (`OffscreenEffect` methods like `redirect`, `setShader`, `unredirect`), `EffectsHandler` signals, `ShaderManager`, Qt action/signal system, KF6 global accel and i18n.
- **Integration role:** Hooks into window lifecycle (`windowAdded`, `windowClosed`) and active-window state; applies inversion shader per window according to global/per-window toggle logic.
- **Risks:** Shader load failure disables effect (`m_valid=false`); stale window pointers are mitigated by `slotWindowClosed`; behavior assumes OpenGL compositor path only.
- **Study notes:** `isInvertable()` uses XOR-like logic (`m_allWindows != contains(window)`), which is central to understanding combined global + per-window toggles.

### `sources/desktop/kwin/src/plugins/invert/invert.h`
- **Purpose:** Declares `InvertEffect` interface and state for the invert plugin.
- **Important symbols/config:** Inherits `OffscreenEffect`; overrides `isActive()`, `provides()`, `requestedEffectChainPosition()`; slots for toggling and window lifecycle; chain position fixed to `99`.
- **Dependencies:** KWin effect framework types (`EffectWindow`, `Feature`, `OffscreenEffect`) and OpenGL shader forward declaration.
- **Integration role:** Defines contract expected by KWin effect manager and Qt meta-object system (`Q_OBJECT`).
- **Risks:** Raw `EffectWindow*` list requires correct signal-driven cleanup to avoid invalid references.
- **Study notes:** Chain position `99` indicates late placement in effect chain; useful when comparing interaction with other screen-space effects.

### `sources/desktop/kwin/src/plugins/invert/invert.qrc`
- **Purpose:** Bundles GLSL fragment shader into Qt resources.
- **Important symbols/config:** Resource prefix `/effects/invert/`; file entry `shaders/invert.frag`.
- **Dependencies:** Qt resource system (`Q_INIT_RESOURCE(invert)` in code).
- **Integration role:** Enables runtime shader lookup via `:/effects/invert/shaders/invert.frag`.
- **Risks:** Prefix/path mismatch would cause shader load failure and disable effect.
- **Study notes:** Static-lib note in code explains why explicit `Q_INIT_RESOURCE` is required.

### `sources/desktop/kwin/src/plugins/invert/main.cpp`
- **Purpose:** Registers effect factory entry point for KWin plugin loading.
- **Important symbols/config:** `KWIN_EFFECT_FACTORY_SUPPORTED(InvertEffect, "metadata.json.stripped", return InvertEffect::supported();)` ties class + metadata + support gate.
- **Dependencies:** KWin factory macro infrastructure and `invert.h`.
- **Integration role:** Connects plugin metadata to runtime instantiation, with compositing capability check.
- **Risks:** If support predicate is too strict/incorrect, effect won’t be available even when installed.
- **Study notes:** This is the minimal bridge file; most behavior lives in `invert.cpp`.

### `sources/desktop/kwin/src/plugins/invert/metadata.json`
- **Purpose:** Declares plugin metadata for discovery, UI presentation, localization, and defaults.
- **Important symbols/config:** `KPlugin` block (`Category: Accessibility`, `EnabledByDefault: false`, `License: GPL`, localized `Name`/`Description`); `org.kde.kwin.effect.internal: true`.
- **Dependencies:** KDE plugin metadata loader and KWin effect metadata consumption.
- **Integration role:** Controls how the effect appears in settings and whether it is treated as an internal effect.
- **Risks:** Metadata mismatch (name/category/internal flags) can cause UX confusion or plugin visibility issues; large localization surface increases maintenance overhead.
- **Study notes:** `metadata.json.stripped` in factory macro implies build-time processing of this file before runtime consumption.

