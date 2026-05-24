# Research: sources/desktop/kwin/src/plugins/colorpicker/colorpickersceneview.cpp

Source group: `group-011293-38c3ee55c886`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/colorpicker/CMakeLists.txt`
- Purpose: Builds the internal KWin `colorpicker` effect plugin.
- Important symbols/configuration: `colorpicker_SOURCES`; `kwin_add_builtin_effect(colorpicker ...)`; links `kwin`, `KF6::I18n`, `Qt::DBus`.
- Dependencies: KWin effect build macros, KDE i18n framework, Qt D-Bus.
- Integration role: Registers this effect as a built-in compositor plugin rather than an external module.
- Risks: Build/link will fail if DBus or i18n targets are missing; source list must stay aligned with actual implementation files.
- Study notes: Confirm where `kwin_add_builtin_effect` injects metadata handling (`metadata.json.stripped`) and plugin factory wiring.

## FILE: `sources/desktop/kwin/src/plugins/colorpicker/colorpicker.cpp`
- Purpose: Implements runtime color picking via D-Bus-triggered interactive screen selection.
- Important symbols/configuration: `ColorPickerEffect::pick()`, `supported()`, `setPicking()`, `showInfoMessage()/hideInfoMessage()`; D-Bus metatype operators for `QColor`; D-Bus object path `"/ColorPicker"`.
- Dependencies: KWin effect handler/compositor/scene pipeline, EGL/OpenGL (`EglBackend`, `GLTexture`, `GLFramebuffer`), Qt DBus, KDE i18n.
- Integration role: Bridges external D-Bus request -> KWin interactive point selection -> one-pixel offscreen render/readback -> async D-Bus reply with `QColor`.
- Risks: Several early-return paths in the success branch (e.g., no EGL backend/context/framebuffer/screen) send no D-Bus error reply, so caller can wait indefinitely; assumes OpenGL compositing; picked value may reflect compositor output space (post-effects/transform), not raw source pixels.
- Study notes: Trace `startInteractivePositionSelection()` callback contract and expected error-reply behavior; verify whether color space/gamma handling is intentional.

## FILE: `sources/desktop/kwin/src/plugins/colorpicker/colorpicker.h`
- Purpose: Declares the color picker effect class and D-Bus API.
- Important symbols/configuration: `class ColorPickerEffect : public Effect, protected QDBusContext`; `Q_CLASSINFO("D-Bus Interface", "org.kde.kwin.ColorPicker")`; `Q_SCRIPTABLE QColor pick()`.
- Dependencies: KWin effect base class and Qt DBus context/message types.
- Integration role: Defines plugin-facing lifecycle (`isActive`, chain position) and public D-Bus method surface.
- Risks: `requestedEffectChainPosition() = 0` is fixed; if future rendering order requirements change, this may need revisiting.
- Study notes: Check where `effects->colorPickerActiveChanged()` is consumed to understand UI/shortcut state coupling.

## FILE: `sources/desktop/kwin/src/plugins/colorpicker/colorpickerlayer.cpp`
- Purpose: Provides a minimal `OutputLayer` implementation that renders into an offscreen GL framebuffer for sampling.
- Important symbols/configuration: constructor stores `GLFramebuffer*`; `doBeginFrame()` returns `RenderTarget(m_buffer)` and infinite repaint; `doEndFrame()` always `true`.
- Dependencies: KWin output-layer abstractions (`OutputLayer`, `RenderTarget`, `Region`).
- Integration role: Adapts color picker rendering to the compositor’s layer/frame API without real display scanout.
- Risks: No validation in `doEndFrame`; `scanoutDevice()`/`supportedDrmFormats()` are inert by design, so this layer is unsuitable beyond this narrow offscreen use.
- Study notes: Compare with other virtual/offscreen `OutputLayer` implementations to confirm required invariants.

## FILE: `sources/desktop/kwin/src/plugins/colorpicker/colorpickerlayer.h`
- Purpose: Declares the offscreen layer class used only by the color picker path.
- Important symbols/configuration: overrides `scanoutDevice`, `supportedDrmFormats`, `releaseBuffers`, `doBeginFrame`, `doEndFrame`; stores `GLFramebuffer *const m_buffer`.
- Dependencies: `core/outputlayer.h`, forward-declared `GLFramebuffer`.
- Integration role: Type boundary allowing `ColorPickerEffect` to plug a custom layer into `SceneView` rendering.
- Risks: Raw pointer lifetime is external; correctness depends on caller keeping framebuffer alive through frame end.
- Study notes: Verify ownership/lifetime in `ColorPickerEffect::pick()` (currently stack-scoped and used synchronously).

## FILE: `sources/desktop/kwin/src/plugins/colorpicker/colorpickersceneview.cpp`
- Purpose: Implements a specialized `SceneView` for color-pick rendering.
- Important symbols/configuration: constructor sets `m_presentationTimestamp` once; `nextPresentationTimestamp()` returns fixed value; `refreshRate()` hardcoded to `60000` (60 Hz in mHz-style units).
- Dependencies: KWin scene/view API.
- Integration role: Supplies timing/refresh data expected by scene rendering when rendering the sampled pixel.
- Risks: Fixed timestamp/refresh are synthetic; if future rendering logic depends on dynamic timing, this could become brittle.
- Study notes: Check upstream `SceneView` timing assumptions to ensure one-shot rendering remains valid.

## FILE: `sources/desktop/kwin/src/plugins/colorpicker/colorpickersceneview.h`
- Purpose: Declares the specialized scene view used by color picker.
- Important symbols/configuration: subclass of `SceneView` with overrides for presentation timestamp and refresh rate; stores `std::chrono::nanoseconds m_presentationTimestamp`.
- Dependencies: `scene/scene.h`.
- Integration role: Formal interface for the custom view used in `colorpicker.cpp`.
- Risks: Minimal surface area; risk mainly from behavior assumptions in overrides, not header itself.
- Study notes: Confirm whether `Q_OBJECT` is necessary here or retained for consistency/future signals/slots.

## FILE: `sources/desktop/kwin/src/plugins/colorpicker/main.cpp`
- Purpose: Effect plugin factory entry point.
- Important symbols/configuration: `KWIN_EFFECT_FACTORY_SUPPORTED(ColorPickerEffect, "metadata.json.stripped", return ColorPickerEffect::supported();)`
- Dependencies: KWin plugin factory macro system.
- Integration role: Registers `ColorPickerEffect` and gates loading on runtime support (`isOpenGLCompositing`).
- Risks: If support predicate is too strict/loose, plugin availability may mismatch backend capabilities.
- Study notes: Inspect macro expansion path to see when metadata and support checks are evaluated in plugin lifecycle.

## FILE: `sources/desktop/kwin/src/plugins/colorpicker/metadata.json`
- Purpose: Declares plugin metadata, categorization, localization strings, and internal status.
- Important symbols/configuration: `KPlugin.Category = "Accessibility"`, `EnabledByDefault = true`, `License = "GPL"`, localized `Name`/`Description`; `org.kde.kwin.effect.internal = true`.
- Dependencies: KDE plugin metadata loader and KWin effect discovery.
- Integration role: Controls how KWin identifies and presents the effect, including translation and default enablement.
- Risks: Marked internal yet enabled by default; behavior depends on KWin policy for internal effects visibility/exposure.
- Study notes: Validate how `metadata.json` becomes `metadata.json.stripped` during build and whether internal effects are user-configurable in current KWin UI.

