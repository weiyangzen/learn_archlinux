# Research: sources/desktop/kwin/src/plugins/highlightwindow/highlightwindow.cpp

Source group: `group-011330-3062c43d37e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/highlightwindow/CMakeLists.txt`
- **Purpose:** Builds the built-in KWin effect plugin `highlightwindow` from `highlightwindow.cpp` and `main.cpp`.
- **Important symbols/configuration:** `kwin_add_builtin_effect(highlightwindow ...)` registers it as an internal effect target.
- **Dependencies:** Links against `kwin` core effect APIs and `Qt::DBus`.
- **Integration role:** Minimal build glue that makes this effect available in KWin’s built-in effects set.
- **Risks:** No compile-time guards around DBus dependency here; if DBus linkage assumptions change, this target breaks.
- **Study notes:** `metadata.json` is not listed directly in sources here; factory macro in `main.cpp` references stripped metadata.

### FILE: `sources/desktop/kwin/src/plugins/highlightwindow/highlightwindow.cpp`
- **Purpose:** Implements runtime behavior for highlighting selected windows and ghosting others via opacity animations.
- **Important symbols/configuration:**
  - `HighlightWindowEffect` constructor wires `EffectsHandler::windowAdded/windowDeleted`.
  - DBus object/service: `/org/kde/KWin/HighlightWindow`, `org.kde.KWin.HighlightWindow` (`Q_SCRIPTABLE` entrypoint).
  - Animation state: `m_animations` (`EffectWindow* -> animationId`), `m_highlightedWindows`.
  - Timing/curve: `m_fadeDuration = animationTime(150ms)`, `QEasingCurve::Linear`.
  - Opacity policy helpers: `isInitiallyHidden()`, `isHighlightWindow()`.
- **Dependencies:** KWin effect framework (`AnimationEffect`, global `effects`, animation primitives `set/retarget/animate/cancel/complete`), Qt DBus, Qt containers/types.
- **Integration role:** Provides both feature-based invocation (`provides/perform` with `HighlightWindows`) and DBus-triggered invocation (`highlightWindows(QStringList)`), so taskbar/other components can request highlight transitions.
- **Risks:**
  - `m_ghostOpacity` defaults to `0`, so “ghosted” windows become fully transparent, which may be visually aggressive.
  - `reconfigure()` ignores flags and reloads only fixed duration; no user-configurable opacity/duration path shown.
  - DBus `registerObject/registerService` return values are not checked; failures are silent.
  - String ID parsing falls back from `QUuid` to `toLong()`, which may mis-handle malformed or non-decimal IDs.
- **Study notes:** Cleanup logic is defensive: `finishHighlighting()` cancels leftovers and clears state; `slotWindowDeleted()` removes stale animation/window references.

### FILE: `sources/desktop/kwin/src/plugins/highlightwindow/highlightwindow.h`
- **Purpose:** Declares the `HighlightWindowEffect` class and public/scripting contract.
- **Important symbols/configuration:**
  - Inherits `AnimationEffect`.
  - Chain order override: `requestedEffectChainPosition() == 70`.
  - Feature API: `provides()` and `perform()`.
  - DBus/script API: `Q_SCRIPTABLE void highlightWindows(const QStringList&)`.
  - Slots for lifecycle sync: `slotWindowAdded`, `slotWindowDeleted`.
  - Internal state: highlighted window list, animation map, easing, fade duration, `m_ghostOpacity`.
- **Dependencies:** `effect/animationeffect.h`, KWin `EffectWindow`, Qt meta-object system (`Q_OBJECT`, slots/scriptable).
- **Integration role:** Defines how this effect participates in KWin’s effect pipeline and external invocation surfaces.
- **Risks:** Public API suggests external callers can drive highlighting arbitrarily; no explicit authorization/rate limiting at class level.
- **Study notes:** Private overload `highlightWindows(QList<EffectWindow*>)` is the internal normalized path after ID resolution.

### FILE: `sources/desktop/kwin/src/plugins/highlightwindow/main.cpp`
- **Purpose:** Registers the effect plugin factory entrypoint.
- **Important symbols/configuration:** `KWIN_EFFECT_FACTORY(HighlightWindowEffect, "metadata.json.stripped")`.
- **Dependencies:** KWin plugin factory macro system and generated MOC include.
- **Integration role:** Connects class implementation to KWin’s plugin loader using stripped metadata.
- **Risks:** If metadata stripping/generation pipeline changes, factory metadata path can break loading.
- **Study notes:** No runtime logic here; purely plugin bootstrap.

### FILE: `sources/desktop/kwin/src/plugins/highlightwindow/metadata.json`
- **Purpose:** Declares plugin metadata for discovery, categorization, localization, licensing, and default enablement.
- **Important symbols/configuration:**
  - `KPlugin.Name`: “Highlight Window” with extensive translations.
  - `KPlugin.Description`: taskbar-hover highlighting behavior, localized.
  - `EnabledByDefault: true`, `Category: "Appearance"`, `License: "GPL"`.
  - `org.kde.kwin.effect.internal: true` marks it as an internal effect.
- **Dependencies:** Consumed by KDE/KWin plugin metadata infrastructure; paired with factory’s `metadata.json.stripped`.
- **Integration role:** Controls how KWin/UI surfaces represent and enable this effect across locales.
- **Risks:** Metadata text and defaults can drift from actual behavior (for example, ghost opacity implementation details are not expressed here).
- **Study notes:** Strong i18n coverage indicates user-facing exposure despite internal effect flag.

