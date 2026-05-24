# Research: sources/desktop/kwin/src/plugins/eyeonscreen/package/contents/code/main.js

Source group: `group-011307-b8d7c9297deb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/eyeonscreen/package/contents/code/main.js`

### Purpose
Implements a KWin scripted effect that reacts to “show desktop” state changes by animating windows toward the center of their screen (“slurp” effect), fading/scaling them out when showing desktop and restoring them when exiting.

### Important symbols / configuration
- `eyeOnScreenEffect.duration`
  - Base timing from `animationTime(250)`, so user/system animation speed scaling is respected.
- `loadConfig()`
  - Recomputes duration; currently fixed to 250ms base.
- `slurp(showing)`
  - Core handler called on desktop-show toggle.
  - Iterates `effects.stackingOrder`.
  - Uses per-window flags:
    - `w.slurpedByEyeOnScreen` to track whether window was affected.
    - `w.eyeOnScreenShowsDesktop` set for desktop windows.
- `init()`
  - Loads config and connects `effects.showingDesktopChanged` to `slurp`.

### Dependencies
- KWin script globals: `effects`, `effect`, `animate`, `animationTime`, `Effect`, `QEasingCurve`.
- Window object API fields used: `visible`, `desktopWindow`, `screen.geometry`, plus custom ad-hoc properties added at runtime (`slurpedByEyeOnScreen`, `eyeOnScreenShowsDesktop`).

### Integration role
- Plugin entrypoint behavior: `eyeOnScreenEffect.init()` runs immediately.
- Event-driven integration with KWin compositor pipeline via `showingDesktopChanged` signal.
- Multi-monitor aware by computing center from each window’s own `w.screen.geometry`.

### Risks / edge cases
- State coupling via dynamic window properties may conflict with other effects/scripts using similar ad-hoc keys.
- Desktop window path forces `zoom = 0.8` both directions; restore path does opacity/scale behavior that may not visually “undo” to exact original immediately.
- Restore animation uses `delay: duration`; potential visible lag when exiting show-desktop.
- No disconnect/teardown path shown; assumes script lifecycle cleanup is managed externally by KWin.

### Study notes
- Easing strategy:
  - Show desktop: `InCubic` toward center/zero scale/zero opacity.
  - Restore: `OutCubic` from center/zero scale/zero opacity.
  - Desktop window uses `GaussianCurve` with doubled duration for smoother “bumper” transition.
- Filtering logic `!w.visible || !(showing || w.slurpedByEyeOnScreen)` ensures:
  - On enter: only visible windows animate.
  - On exit: only previously slurped windows restore.

