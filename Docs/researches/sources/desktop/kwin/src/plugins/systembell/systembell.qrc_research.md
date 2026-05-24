# Research: sources/desktop/kwin/src/plugins/systembell/systembell.qrc

Source group: `group-011404-0da1ae62e123`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/systembell/CMakeLists.txt`
- **Purpose**: Defines the `systembell` built-in KWin effect target and its compilation units.
- **Important symbols/config**:
  - `systembell_SOURCES`: `systembell.cpp`, `systembell.qrc`, `main.cpp`.
  - `kwin_add_builtin_effect(systembell ...)`: integrates as an internal effect, not external plugin packaging here.
  - `target_link_libraries`: links `kwin`, `KF6::GlobalAccel`, `KF6::I18n`, `Canberra::Canberra`.
- **Dependencies**:
  - Hard dependency on libcanberra for audible bell playback.
  - KDE Frameworks dependencies suggest integration with KWin and localization/global accel ecosystem.
- **Integration role**: Build-system entrypoint that wires source, resources, and linkage so KWin can load/register the effect.
- **Risks**:
  - `KF6::GlobalAccel`/`KF6::I18n` are linked but not visible in shown C++ includes; possible overlinking unless used indirectly.
- **Study notes**:
  - Check whether all linked KF6 libs are required to reduce dependency surface.

## `sources/desktop/kwin/src/plugins/systembell/main.cpp`
- **Purpose**: Registers `SystemBellEffect` with KWin effect factory.
- **Important symbols/config**:
  - `KWIN_EFFECT_FACTORY_SUPPORTED(SystemBellEffect, "metadata.json.stripped", return SystemBellEffect::supported();)`
  - Uses `supported()` gate to enable only on supported compositor backend.
- **Dependencies**:
  - Depends on `systembell.h` and KWin effect macro infrastructure.
- **Integration role**: Runtime registration and metadata binding (`metadata.json.stripped`).
- **Risks**:
  - If `supported()` logic is too strict (currently OpenGL-only), effect is unavailable on other compositing paths.
- **Study notes**:
  - Confirm how `metadata.json` is transformed into `metadata.json.stripped` in the wider KWin build flow.

## `sources/desktop/kwin/src/plugins/systembell/metadata.json`
- **Purpose**: Declares plugin metadata (name/description/translations/category/default enablement/internal flag).
- **Important symbols/config**:
  - `KPlugin.Category: "Accessibility"`.
  - `EnabledByDefault: true`.
  - `org.kde.kwin.effect.internal: true`.
  - Large localization matrix for `Name` and `Description`.
- **Dependencies**:
  - Consumed by KDE plugin metadata system and KWin effect loader.
- **Integration role**: UX-facing identity and discoverability metadata; marks effect as internal KWin effect.
- **Risks**:
  - Translation drift/maintenance overhead.
  - Description is minimal (“Provides the bell”), may be unclear to users.
- **Study notes**:
  - Compare with other accessibility effect metadata for consistency in wording and categorization.

## `sources/desktop/kwin/src/plugins/systembell/systembell.cpp`
- **Purpose**: Implements audible + visual system bell behavior for KWin, including Wayland bell protocol handling and screen/window flash effects.
- **Important symbols/config**:
  - `Q_LOGGING_CATEGORY(KWIN_SYSTEMBELL, ...)` for effect-specific logs.
  - `ensureResources()` + `Q_INIT_RESOURCE(systembell)` because effect is static lib.
  - Static globals:
    - `s_systemBellRemoveTimer` and `s_systemBell` manage shared `XdgSystemBellV1Interface` lifecycle across effect restarts.
  - Config inputs from `kaccessrc` `[Bell]` group:
    - `VisibleBellColor`, `VisibleBellInvert`, `VisibleBellPause`, `SystemBell`, `ArtsBell`, `ArtsBellFile`, `VisibleBell`.
  - `supported()` requires `OpenGLCompositing`.
  - Shader loading from qrc:
    - `:/effects/systembell/shaders/invert.frag`
    - `:/effects/systembell/shaders/color.frag`
  - Throttling:
    - audio: 100ms (`m_audioThrottleTimer`)
    - visual: 700ms (WCAG-inspired anti-flash rate control)
  - Wayland integration:
    - `XdgSystemBellV1Interface::ringSurface` and `ring` map bell events to specific windows/active window.
  - Audible bell:
    - libcanberra `ca_context_play` with custom file or themed `bell` event.
- **Dependencies**:
  - KWin effect internals (`OffscreenEffect`, `EffectsHandler`, window stack/repaint APIs).
  - OpenGL shader manager.
  - Wayland server/surface/client interfaces.
  - KDE config stack (`KConfigWatcher`, `KConfig`).
  - D-Bus registration at `/org/kde/KWin/Effect/SystemBell1`.
  - libcanberra for audio.
- **Integration role**:
  - Bridges system bell triggers (feature perform + Wayland protocol + D-Bus exposure) to actual visual/audio feedback in compositor.
  - Uses offscreen redirection and shader assignment for visible bell rendering.
- **Risks**:
  - `playAudibleBell()` does not guard `m_caContext` before `ca_context_play`; constructor may set it to `nullptr` on failure.
  - `perform(Feature feature, ...)` ignores `feature` and always triggers screen bell; relies on caller contract.
  - Static shared Wayland bell object lifecycle is timing-based (1s delayed removal), which may hide restart edge cases.
  - Visual flash applies to stacking order snapshot; rapid window churn may cause transient mismatch.
- **Study notes**:
  - Verify null-safety expectations of `ca_context_play(nullptr, ...)` in libcanberra usage.
  - Trace callers of `perform()` to confirm no unintended feature dispatch.
  - Inspect shader files to validate invert/color behavior and potential performance cost on large window sets.

## `sources/desktop/kwin/src/plugins/systembell/systembell.h`
- **Purpose**: Declares `SystemBellEffect` API/state for KWin offscreen effect implementation.
- **Important symbols/config**:
  - Inherits `OffscreenEffect`; overrides `isActive`, `requestedEffectChainPosition`, `provides`, `perform`, `reconfigure`.
  - Public slots: `triggerScreen()`, `triggerWindow()`.
  - Internal mode enum: `Invert` vs `Color`.
  - Static members for shared Wayland bell interface/timer.
  - `requestedEffectChainPosition() = 99` places effect late in chain.
- **Dependencies**:
  - KWin effect API, Qt object/timer types, KDE config watcher, forward declarations for `GLShader`, `XdgSystemBellV1Interface`, `ca_context`.
- **Integration role**:
  - Contract surface between KWin effect framework and runtime implementation in `.cpp`.
- **Risks**:
  - Declares `loadConfig(const KConfigGroup &group)` but implementation is not shown in provided file set; likely dead/legacy declaration unless defined elsewhere.
- **Study notes**:
  - Confirm whether `loadConfig` is unused and can be removed for API cleanliness.

## `sources/desktop/kwin/src/plugins/systembell/systembell.qrc`
- **Purpose**: Embeds GLSL fragment shaders into Qt resource system.
- **Important symbols/config**:
  - Resource prefix: `/effects/systembell/`
  - Files: `shaders/color.frag`, `shaders/invert.frag`
- **Dependencies**:
  - Consumed by `Q_INIT_RESOURCE(systembell)` and shader loader paths in `systembell.cpp`.
- **Integration role**:
  - Makes shader assets available at runtime in a static-lib effect context.
- **Risks**:
  - Resource path mismatch would break visual bell initialization (`m_valid` becomes false).
- **Study notes**:
  - Resource loading strategy is explicitly tied to static-linking behavior; important pattern for other built-in effects too.

