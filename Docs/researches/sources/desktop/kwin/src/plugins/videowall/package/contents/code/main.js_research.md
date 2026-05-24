# Research: sources/desktop/kwin/src/plugins/videowall/package/contents/code/main.js

Source group: `group-011421-485f9366eb49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/videowall/package/contents/code/main.js`

**Purpose**
- KWin script that auto-expands fullscreen video player windows to `KWin.FullArea` (entire client area) when fullscreen state changes.
- Intended behavior is selective: only target windows matching whitelist/blacklist rules.

**Important symbols / configuration**
- `applyTo = readConfig("ApplyTo", true)`: enables whitelist filtering by default.
- `whitelist = readConfig("Whitelist", "...").toLowerCase().split(",")`: default player classes include `vlc`, `ffplay`, `mplayer`, etc.; entries are trimmed.
- `ignore = readConfig("Ignore", false)`: blacklist filtering disabled by default.
- `blacklist = readConfig("Blacklist", "").toLowerCase().split(",")`: optional exclusions; entries are trimmed.
- `isVideoPlayer(client)`: gate function combining whitelist/blacklist logic.
- `setup(window)`: connects to `window.fullScreenChanged`; on fullscreen + match, sets `window.frameGeometry = workspace.clientArea(KWin.FullArea, window)`.
- Startup hooks:
- `workspace.windowAdded.connect(setup)` for new windows.
- `workspace.windowList().forEach(setup)` for already-open windows.

**Dependencies**
- KWin scripting runtime globals/APIs: `readConfig`, `workspace`, `KWin.FullArea`.
- Window object interface: `fullScreenChanged`, `fullScreen`, `frameGeometry`, `resourceClass`.

**Integration role**
- Acts as runtime policy layer in the `videowall` plugin package: listens globally to window lifecycle/fullscreen events and applies geometry override only to selected apps.

**Risks / edge cases**
- Case handling mismatch risk: lists are normalized to lowercase, but comparisons use `client.resourceClass.toString()` without `.toLowerCase()`.
- `resourceClass` null/undefined would break `toString()` (no guard).
- Global loop variable `i` is undeclared (`for (i = ...)`), which can leak into global scope in JS environments.
- Geometry is only forced on fullscreen transitions; no explicit restore logic when leaving fullscreen (relies on KWin/window manager behavior).

**Study notes**
- Check companion metadata/config UI to confirm semantics of `ApplyTo`/`Ignore` (names are slightly non-obvious).
- Verify what `resourceClass` values look like in practice (case, format) for Wayland/X11 clients.
- Validate whether `KWin.FullArea` intentionally ignores panels/reserved regions for this plugin’s UX goal.

