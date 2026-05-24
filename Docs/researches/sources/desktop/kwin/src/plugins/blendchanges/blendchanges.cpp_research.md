# Research: sources/desktop/kwin/src/plugins/blendchanges/blendchanges.cpp

Source group: `group-011286-e1afaf4cdc66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/blendchanges/CMakeLists.txt`
- **Purpose:** Builds the `blendchanges` KWin built-in effect plugin from `main.cpp` and `blendchanges.cpp`.
- **Important symbols/config:** `kwin_add_builtin_effect(blendchanges ...)` registers it as an internal effect target; `target_link_libraries(... kwin Qt::DBus)` adds core compositor and D-Bus dependencies.
- **Dependencies:** KWin effect build macros, KWin runtime library, Qt D-Bus module.
- **Integration role:** Wiring layer that ensures the effect is compiled and linked into KWin’s effect system.
- **Risks:** Missing/incorrect link deps would fail build or runtime symbol resolution; changing target name can break metadata/factory expectations.
- **Study notes:** Verify how `kwin_add_builtin_effect` handles metadata discovery (`metadata.json.stripped`) and installation semantics across other effects.

### `sources/desktop/kwin/src/plugins/blendchanges/blendchanges.cpp`
- **Purpose:** Implements a cross-fade effect used during system style/theme changes, triggered over D-Bus.
- **Important symbols/config:**
  - `BlendChanges::BlendChanges()` registers `/org/kde/KWin/BlendChanges` with interface `org.kde.KWin.BlendChanges`.
  - `supported()` gates execution to OpenGL compositing + animation support.
  - `start(int delay)` captures non-fullscreen windows (`redirect`), waits `delay`, then starts timeline blend (`animationTime(400ms)`).
  - State machine via `m_state`: `Off -> ShowingCache -> Blending -> Off`.
  - `prePaintScreen`, `paintWindow`, `postPaintScreen` drive timeline advance, per-window crossfade progress, and cleanup (`unredirect`).
- **Dependencies:** `CrossFadeEffect`/offscreen effect framework, KWin global `effects` handler, OpenGL compositing path, Qt DBus, Qt timer/easing/timeline abstractions.
- **Integration role:** Runtime effect logic bridging external trigger (D-Bus) to compositor paint pipeline.
- **Risks:**
  - Full-screen windows are intentionally excluded from redirect; visual consistency during global style changes may differ for fullscreen apps.
  - If state cleanup is interrupted unexpectedly, redirected window state could be sensitive (though normal path unredirects at timeline completion).
  - Frequent `addRepaintFull()` can be expensive on low-end GPUs.
- **Study notes:** Trace callers of the D-Bus `start` slot to understand when desktop components initiate style-change blending and expected delay values.

### `sources/desktop/kwin/src/plugins/blendchanges/blendchanges.h`
- **Purpose:** Declares the `BlendChanges` effect class and its effect lifecycle overrides.
- **Important symbols/config:**
  - Inherits `CrossFadeEffect` and declares `Q_OBJECT` for slot export.
  - Overrides: `prePaintScreen`, `postPaintScreen`, `paintWindow`, `isActive`.
  - `requestedEffectChainPosition() const { return 80; }` fixes relative pipeline ordering.
  - Public slot `start(int delay = 300)` defines D-Bus callable entry point.
  - Internal fields: `TimeLine m_timeline`, `State m_state`.
- **Dependencies:** KWin offscreen/effect APIs, timeline utilities, Qt meta-object system.
- **Integration role:** Contract between KWin effect manager and implementation; exposes callable control surface.
- **Risks:** Hard-coded chain position may conflict subtly with other effects if ordering assumptions change.
- **Study notes:** Compare chain position `80` with neighboring effects to confirm intended composition order.

### `sources/desktop/kwin/src/plugins/blendchanges/main.cpp`
- **Purpose:** Registers plugin factory for the effect.
- **Important symbols/config:** `KWIN_EFFECT_FACTORY_SUPPORTED(BlendChanges, "metadata.json.stripped", return BlendChanges::supported();)` ties class, metadata, and support gate.
- **Dependencies:** KWin effect factory macro infrastructure, generated/stripped metadata asset.
- **Integration role:** Entry point KWin uses to instantiate effect conditionally at runtime.
- **Risks:** Metadata filename mismatch or support-gate behavior changes can prevent effect loading.
- **Study notes:** Confirm where `metadata.json` gets transformed into `metadata.json.stripped` in the KWin build pipeline.

### `sources/desktop/kwin/src/plugins/blendchanges/metadata.json`
- **Purpose:** Declares plugin metadata (name, description, category, license, defaults, translations, internal flag).
- **Important symbols/config:**
  - `EnabledByDefault: true` means effect is active unless disabled.
  - `Category: "Appearance"` and multilingual `Name`/`Description` for UI surfaces.
  - `org.kde.kwin.effect.internal: true` marks as internal effect.
- **Dependencies:** KPlugin metadata consumption and KWin effect metadata loader.
- **Integration role:** User/system-facing descriptor enabling discovery, localization, and default activation policy.
- **Risks:** Translation or metadata drift can cause UI inconsistency; default-enabled behavior means regressions impact most users immediately.
- **Study notes:** Check how `internal: true` affects user configurability and exposure in KWin settings UI versus non-internal effects.

