# Research: sources/desktop/kwin/src/plugins/screentransform/screentransform.cpp

Source group: `group-011380-880380a40227`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/screentransform/CMakeLists.txt`
- **Purpose:** Declares and builds the `screentransform` built-in KWin effect.
- **Important symbols/config:** `screentransform_SOURCES` includes `main.cpp`, `screentransform.cpp`, `screentransform.qrc`; `kwin_add_builtin_effect(...)`; `target_link_libraries(... kwin)`.
- **Dependencies:** KWin build macros and `kwin` target.
- **Integration role:** Registers this plugin as an in-process compositor effect, not an external plugin package.
- **Risks:** If `screentransform.qrc` or shader files are missing, runtime shader/resource init will fail.
- **Study notes:** Built-in effect linkage explains why manual `Q_INIT_RESOURCE` is needed later.

## `sources/desktop/kwin/src/plugins/screentransform/main.cpp`
- **Purpose:** Factory entry point for effect instantiation and support gating.
- **Important symbols/config:** `KWIN_EFFECT_FACTORY_SUPPORTED(ScreenTransformEffect, "metadata.json.stripped", return ScreenTransformEffect::supported();)`; includes `main.moc`.
- **Dependencies:** KWin effect factory macros; `ScreenTransformEffect`.
- **Integration role:** Binds metadata to runtime factory and ensures effect only loads when supported.
- **Risks:** If `supported()` logic is too strict/loose, effect may not load when expected or may load on unsupported backends.
- **Study notes:** `metadata.json.stripped` indicates metadata is processed during build.

## `sources/desktop/kwin/src/plugins/screentransform/metadata.json`
- **Purpose:** User-facing and plugin-system metadata for the effect.
- **Important symbols/config:** `EnabledByDefault: true`, `Name: "Transform"`, localized names/descriptions, `Category: "Appearance"`, `License: "GPL"`, `org.kde.kwin.effect.internal: true`.
- **Dependencies:** KDE plugin metadata system (`KPlugin`).
- **Integration role:** Controls discoverability/default enablement and marks the effect as internal.
- **Risks:** Enabled-by-default means regressions impact broad user base; translation mismatches can affect UX consistency.
- **Study notes:** Internal flag suggests not intended as a separately managed third-party effect.

## `sources/desktop/kwin/src/plugins/screentransform/screentransform.cpp`
- **Purpose:** Implements animated screen transform transitions (rotation/crossfade) during output transform changes.
- **Important symbols/config:**
  - `Q_LOGGING_CATEGORY(KWIN_SCREENTRANSFORM, ...)`
  - `ensureResources()` + `Q_INIT_RESOURCE(screentransform)` for static lib resources.
  - Shader load from `:/effects/screentransform/shaders/crossfade.vert/.frag`.
  - `supported()` requires `OpenGLCompositing` and animation support.
  - `transformAngle(...)` computes shortest rotation delta (ignores flipped variants via `% 4`).
  - `addScreen()` hooks `LogicalOutput::aboutToChange`, captures previous frame into texture/FBO.
  - `paintScreen(...)` renders current frame offscreen, blends prev/current via custom shader, applies rotation around screen center, and requests full repaint.
  - `isActive()` suppresses activity while capture is in progress (`m_capturing` guard).
- **Dependencies:** KWin scene/effect APIs (`EffectsHandler`, `Scene`, `RenderTarget`, `RenderViewport`), OpenGL abstractions (`GLTexture`, `GLFramebuffer`, `GLVertexBuffer`, `ShaderManager`), Qt (`QHash`, `QEasingCurve`, scope guard).
- **Integration role:** Effect-chain participant at position `99` (declared in header), active only during transform timeline; tracks per-output state.
- **Risks:**
  - GPU/resource allocation failures remove animation state mid-transition.
  - Full-screen repaint each frame can be expensive on multi-monitor/high-res setups.
  - Flip transforms are explicitly not handled in angle math (`% 4`), so behavior for mirrored modes is limited.
  - Relies on correct GL context currentness and texture format compatibility with render target.
- **Study notes:** The core strategy is “snapshot old output -> render new output offscreen -> shader mix + geometric rotation over timeline”.

## `sources/desktop/kwin/src/plugins/screentransform/screentransform.h`
- **Purpose:** Declares `ScreenTransformEffect` class and per-screen animation state.
- **Important symbols/config:**
  - Overrides: `prePaintScreen`, `paintScreen`, `isActive`.
  - `requestedEffectChainPosition() = 99`.
  - `ScreenState` fields: `TimeLine`, previous/current snapshots, old geometry/transform, rotation angle.
  - Members for shader uniform locations and runtime flags (`m_capturing`, `m_currentView`).
- **Dependencies:** KWin core/effect headers (`core/output.h`, `effect/effect.h`, `effect/timeline.h`), GL forward declarations.
- **Integration role:** Defines lifecycle and state machine used by KWin compositor callbacks.
- **Risks:** Raw pointer keyed state (`QHash<LogicalOutput*, ...>`) depends on correct add/remove signal handling to avoid stale entries.
- **Study notes:** Chain position suggests this effect should run relatively late, after most scene content is ready.

## `sources/desktop/kwin/src/plugins/screentransform/screentransform.qrc`
- **Purpose:** Embeds shader assets into Qt resource system.
- **Important symbols/config:** Resource prefix `/effects/screentransform/`; files `shaders/crossfade.frag` and `shaders/crossfade.vert`.
- **Dependencies:** Qt RCC/resource compiler.
- **Integration role:** Enables runtime shader lookup via `:/effects/screentransform/...` paths used in constructor.
- **Risks:** Path/prefix mismatch would cause shader load failure and disable effect behavior.
- **Study notes:** Resource embedding is essential because effect is built-in/static and not guaranteed to load external files.

