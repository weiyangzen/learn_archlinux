# Research: sources/desktop/kwin/src/plugins/dimscreen/package/contents/code/main.js

Source group: `group-011303-83f33931cda1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/dimscreen/package/contents/code/main.js`

**Purpose**
- Implements a KWin JavaScript effect that dims all managed, visible, non-popup windows when an authentication agent window is active, and restores brightness/saturation when it is not.
- Focuses on visual emphasis for privilege/auth dialogs while avoiding conflicts with fullscreen effects and desktop switches.

**Important symbols / configuration**
- `authenticationAgents`: hardcoded allowlist of `windowClass` identifiers for known auth agents, including Wayland-specific class-name fallbacks.
- `activeAuthenticationAgent()`: returns `effects.activeWindow` only if its `windowClass` matches the allowlist.
- `dimScreenEffect.loadConfig()`: sets animation params:
  - `duration = animationTime(250)`
  - `brightness = 0.67`
  - `saturation = 0.67`
- Per-window animation state is stored as `window.dimAnimation`.
- Core animation helpers:
  - `startAnimation*` (smooth/instant)
  - `cancelAnimation*` (smooth/instant)
  - `dimScreen*` / `brightenScreen*`
- Event slots:
  - `slotWindowActivated`
  - `slotWindowAdded`
  - `slotActiveFullScreenEffectChanged`
  - `slotDesktopChanged`
  - `restartAnimation`
- `init()` wires KWin signals and backfills current `effects.stackingOrder`.

**Dependencies**
- KWin effect scripting API objects/functions: `effects`, `effect`, `set`, `cancel`, `complete`, `redirect`, `animationTime`, `QEasingCurve`, `Effect.*`.
- Window properties used: `windowClass`, `visible`, `popupWindow`, `managed`, `minimized`, plus `minimizedChanged` signal.

**Integration role**
- Plugin-level runtime entrypoint (`dimScreenEffect.init();`) for the `dimscreen` effect package.
- Operates in the compositor effect chain and explicitly coordinates with other fullscreen effects via `effects.hasActiveFullScreenEffect`.
- Tracks current auth agent (`dimScreenEffect.authenticationAgent`) to avoid repeated stack scans during brighten operations.

**Risks / edge cases**
- Auth-agent detection is static and class-name-based; unknown/new agents will not trigger dimming.
- Wayland handling relies on known fallback class strings; behavior can break if upstream naming changes.
- `window.dimAnimation` is ad hoc state on window objects; potential interaction risk if other scripts reuse same property name.
- Minimize/unminimize and rapid activation changes can churn animation lifecycle; code mitigates with `redirect`/`cancel`, but race-like visual artifacts are still possible.
- Correct behavior around fullscreen effects depends on effect ordering (explicitly documented in comments).

**Study notes**
- Dimming excludes the active auth agent and any popup/unmanaged/invisible windows.
- New windows appearing while dimmed are immediately dimmed (`slotWindowAdded` + active agent check).
- Desktop switch logic intentionally performs instant brighten on old desktop, then instant dim on current desktop when applicable.
- Fullscreen effect transitions are treated as priority overrides: brighten during fullscreen effect, re-evaluate dimming after exit.

