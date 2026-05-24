# Research: sources/desktop/kwin/src/plugins/login/package/contents/code/main.js

Source group: `group-011346-578528c306fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/login/package/contents/code/main.js`

**Purpose**
Implements a KWin login effect script that animates the closure of the KDE splash/login window (`ksplashqml`) using either a simple fade-out or a fade-to-black sequence.

**Important symbols / configuration**
- `loginEffect.duration = animationTime(500)`: base animation length, scaled by KWin animation settings.
- `loginEffect.isFadeToBlack`: runtime flag loaded from config.
- `loadConfig()`: reads `FadeToBlack` via `effect.readConfig("FadeToBlack", false)`.
- `isLoginSplash(window)`: filters target windows by exact class string `"ksplashqml ksplashqml"`.
- `fadeOut(window)`: one opacity animation `1.0 -> 0.0`.
- `fadeToBlack(window)`: multi-step animation:
  - brightness `1.0 -> 0.0` over first half,
  - opacity `1.0 -> 0.0` delayed to second half,
  - brightness hold at `0.0` during second half (explicit constant segment).
- `closed(window)`: event handler; only applies effect to login splash window.
- `init()`: connects `effect.configChanged` and `effects.windowClosed`, then loads config.

**Dependencies**
- KWin scripting globals/APIs: `effect`, `effects`, `animate`, `animationTime`, `Effect`.
- Event signals: `effect.configChanged`, `effects.windowClosed`.
- Window metadata: `window.windowClass`.

**Integration role**
- Plugin-side JS entrypoint for KWin’s login effect package.
- Reacts to window lifecycle (close event) rather than continuously rendering.
- Honors runtime config changes without restart through `configChanged` connection.

**Risks / edge cases**
- Strict class match (`"ksplashqml ksplashqml"`) is brittle if class naming changes.
- Effect triggers on window close timing; visual result depends on compositor/event ordering.
- TODO in code indicates brightness “hold” approach may be a workaround, not ideal API usage.

**Study notes**
- Clear example of KWin effect scripting pattern: object literal + `init()` + signal hookups.
- Demonstrates single-property (`type`) and multi-property (`animations`) animation forms.
- Config path/metadata for `FadeToBlack` is external; not visible in this snippet.

