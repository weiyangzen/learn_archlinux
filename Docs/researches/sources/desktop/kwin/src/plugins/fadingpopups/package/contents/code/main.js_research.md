# Research: sources/desktop/kwin/src/plugins/fadingpopups/package/contents/code/main.js

Source group: `group-011319-7275e574dbda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/fadingpopups/package/contents/code/main.js`

### Purpose
Implements a KWin script effect that fades popup-like windows in/out. It targets transient UI surfaces (tooltips, menus, outlines, unmanaged popups, splash/OSD/appet popups) while explicitly excluding known system windows that should be animated by other effects.

### Important symbols and configuration
- `blacklist`: hardcoded `window.windowClass` exclusions:
  - `ksmserver ksmserver`
  - `ksmserver-logout-greeter ksmserver-logout-greeter`
  - `kscreenlocker_greet kscreenlocker_greet`
  - `ksplashqml ksplashqml`
- `isPopupWindow(window)`: core classifier:
  - Excludes blacklisted classes.
  - Includes `popupWindow`, `outline`.
  - Includes unmanaged (`!window.managed`) except `window.utility`.
  - Includes managed windows flagged `splash`, `toolbar`, `onScreenDisplay`, `appletPopup`.
- `fadingPopupsEffect.loadConfig()`:
  - `fadeInDuration = animationTime(150)`
  - `fadeOutDuration = animationTime(150) * 4` (intentionally slower close fade)
- Animation roles:
  - Add: `Effect.WindowAddedGrabRole`, linear opacity `0.0 -> 1.0`
  - Close: `Effect.WindowClosedGrabRole`, `OutQuart` opacity `1.0 -> 0.0`
- Cleanup/cancellation in `slotWindowDataChanged(window, role)` when grabs change.

### Dependencies
- KWin effect scripting globals/APIs: `effects`, `effect`, `animate`, `cancel`, `animationTime`, `QEasingCurve`, `Effect.*`.
- Window metadata fields from KWin (`windowClass`, `popupWindow`, `managed`, `utility`, etc.).
- Qt signal-style connections: `*.connect(...)`.

### Integration role
- Registers on init:
  - `effect.configChanged` → reload timing config.
  - `effects.windowAdded` → apply fade-in for eligible windows.
  - `effects.windowClosed` → apply fade-out for eligible windows.
  - `effects.windowDataChanged` → cancel/remove animations when grab state changes.
- Coexists with other fullscreen effects by early-returning when `effects.hasActiveFullScreenEffect` is true.

### Risks / edge cases
- Heuristic classification may include/exclude unintended window types as upstream window flags evolve.
- Hardcoded blacklist is brittle; class-name changes can regress behavior.
- Uses ad-hoc properties on `window` (`fadeInAnimation`, `fadeOutAnimation`); relies on lifecycle correctness to avoid stale handles.
- If another effect grabs roles first, this effect silently skips animation (`effect.grab(...)` guard), causing inconsistent visuals by design.

### Study notes
- This script is mostly policy (what counts as popup) plus grab-safe animation orchestration.
- Key behavior difference: close fade is 4x longer than open fade.
- Compare classifier logic with KWin “fade” and login/logout effects when auditing overlap/conflicts.

