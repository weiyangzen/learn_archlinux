# Research: sources/desktop/kwin/src/plugins/fadedesktop/package/contents/code/main.js

Source group: `group-011314-6588e7d1dc84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/fadedesktop/package/contents/code/main.js`

**Purpose**
- Implements KWin’s “fade desktop” effect in JavaScript.
- On virtual desktop switch, it fades out windows leaving the old desktop and fades in windows appearing on the new desktop.

**Important symbols / configuration**
- `fadeDesktopEffect`: main effect object containing lifecycle and handlers.
- `loadConfig()`: reads `AnimationDuration` (default `250`) via `effect.readConfig(...)`, normalized through `animationTime(...)`.
- `fadeInWindow(window)` / `fadeOutWindow(window)`: manage per-window opacity animations (`Effect.Opacity`, `QEasingCurve.Linear`, fullscreen pass).
- Per-window state fields:
  - `window.fadeInAnimation`
  - `window.fadeOutAnimation`
- `slotDesktopChanged(oldDesktop, newDesktop, movingWindow, screen)`: core selection logic for which windows to animate.
- `slotIsActiveFullScreenEffectChanged()`: toggles `Effect.WindowForceBlurRole` and `Effect.WindowForceBackgroundContrastRole` across stacking order when effect fullscreen state changes.
- `init()`: wires config and signal handlers, then starts effect.

**Dependencies**
- KWin effect scripting APIs/globals: `effect`, `effects`, `animate`, `redirect`, `cancel`, `animationTime`.
- Qt/KWin enums and types: `QEasingCurve.Linear`, `Effect.Forward`, `Effect.Backward`, `Effect.Opacity`, blur/contrast data roles.
- Window object interface assumptions: `isOnDesktop`, `isOnActivity`, `minimized`, `screen`, `setData`.

**Integration role**
- Plugin entrypoint is immediate (`fadeDesktopEffect.init()`), so this file is self-registering.
- Integrates with desktop-switch event flow via `effects.desktopChanged`.
- Coexists with other fullscreen effects by checking `effects.hasActiveFullScreenEffect` and `effect.isActiveFullScreenEffect`.

**Risks / edge cases**
- Writes custom fields (`fadeInAnimation` / `fadeOutAnimation`) directly onto window objects; relies on no naming collisions.
- Frequent desktop switches can cause repeated redirect/cancel churn; behavior is guarded but still event-heavy.
- Blur/contrast force flags are set globally on stacking order when fullscreen-active state changes; incorrect state propagation could visually affect unrelated windows if signal timing is off.
- Animation skipped for minimized, moved, wrong-screen, non-current-activity, or unchanged desktop-membership windows; this is intentional but may surprise if expectations differ.

**Study notes**
- Selection predicate in `slotDesktopChanged` is the key logic to understand behavior correctness.
- Redirect-first animation handling (`redirect(..., Effect.Forward/Backward)`) is central to smooth reversal when user switches desktops rapidly.
- Config surface is minimal (`AnimationDuration`), making this effect easy to tune but limited in customization.

