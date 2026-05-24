# Research: sources/desktop/kwin/src/plugins/translucency/package/contents/code/main.js

Source group: `group-011416-11030d289bf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/desktop/kwin/src/plugins/translucency/package/contents/code/main.js`

### Purpose
Implements KWin’s translucency effect logic in JavaScript: applies opacity adjustments by window type, during move/resize, and for inactive windows; reloads behavior from effect config and re-applies it to managed windows.

### Important symbols and configuration
- `translucencyEffect`: central controller object.
- `settings`:
  - `duration` (default `animationTime(250)`)
  - opacity percentages for `moveresize`, `dialogs`, `inactive`, `comboboxpopups`, `menus`, `dropdownmenus`, `popupmenus`, `tornoffmenus`
  - `excludeFullScreen` toggle
- `loadConfig()`:
  - reads keys via `effect.readConfig(...)`
  - supports `IndividualMenuConfig` split vs shared menu opacity
  - triggers `updateAnimation()` after reload
- `shouldManage(window)`:
  - only excludes fullscreen windows when `excludeFullScreen` is enabled
- Animation entry points:
  - `startAnimation(window)`: static opacity by window type
  - `moveResize.start/finish(window)`: fade during interactive move/resize and revert
  - `inactive.animate(window)` + `inactive.activated(window)`: fade inactive windows and restore newly active
- Cleanup:
  - `cancelAnimations(window)` clears three per-window animation handles:
    - `translucencyWindowTypeAnimation`
    - `translucencyInactiveAnimation`
    - `translucencyMoveResizeAnimations`

### Dependencies
- KWin effect runtime globals: `effect`, `effects`, `animate`, `set`, `cancel`, `animationTime`, `Effect`.
- KWin window model properties/signals:
  - properties like `dialog`, `dropdownMenu`, `popupMenu`, `comboBox`, `menu`, `dock`, `desktopWindow`, `visible`, `managed`, `deleted`, `fullScreen`, `screen`, `minimized`
  - signals like `windowAdded`, `windowClosed`, `windowActivated`, `desktopChanged`, and per-window change signals.

### Integration role
- Initialized by `translucencyEffect.init()` at load.
- Subscribes globally to compositor/window lifecycle events, and per-window to state changes.
- Re-applies policy across `effects.stackingOrder` on desktop/config updates.
- Acts as policy layer mapping config + window state to opacity animations.

### Risks / edge cases
- `updateAnimation(oldDesktop, newDesktop, withWindow, screen)` filters by `window.screen === screen`; if `screen` is `undefined` for some triggers, updates may be skipped unexpectedly.
- Mixed equality style (`== false` in one branch) is inconsistent; low risk but can hide subtle coercion issues.
- Frequent cancel/set/animate on rapid state flips can produce visible flicker or timing races.
- `manage(window)` attaches multiple signal handlers per window; correctness depends on KWin object lifecycle cleanup when windows close.

### Study notes
- Distinguish `set(...)` (immediate/held state with returned IDs) vs `animate(...)` (transition/revert path).
- The effect stores animation IDs directly on window objects for targeted cancellation.
- Behavior layering is additive:
  1. type-based base opacity,
  2. temporary move/resize opacity,
  3. inactive-window opacity.
- Config key names in this file are the contract for any UI/config module controlling translucency.

