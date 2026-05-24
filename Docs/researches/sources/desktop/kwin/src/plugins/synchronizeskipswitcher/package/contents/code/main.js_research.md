# Research: sources/desktop/kwin/src/plugins/synchronizeskipswitcher/package/contents/code/main.js

Source group: `group-011403-33cb9993058f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/synchronizeskipswitcher/package/contents/code/main.js`

### Purpose
Keeps KWin window metadata `skipSwitcher` synchronized with `skipTaskbar` for every managed window, both existing and newly added.

### Important Symbols / Configuration
- `setupConnection(window)`: initializer per window.
- `window.skipSwitcher = window.skipTaskbar;`: immediate state sync.
- `window.skipTaskbarChanged.connect(...)`: reactive sync on future changes.
- `workspace.windowAdded.connect(setupConnection)`: hooks new windows.
- `workspace.windowList()`: fetches current windows at script load and backfills setup.

No external config flags or runtime options in this file.

### Dependencies
- KWin scripting runtime objects/signals:
  - `workspace`
  - Window properties: `skipTaskbar`, `skipSwitcher`
  - Signal: `skipTaskbarChanged`
- Assumes these APIs/properties exist and are writable in the target KWin version.

### Integration Role
This script is a small behavior patch/plugin that aligns two visibility concepts:
- If a window is hidden from taskbar (`skipTaskbar`), it is also hidden from the switcher (`skipSwitcher`).
- Prevents divergence between taskbar presence and Alt-Tab/window-switcher presence.

### Risks / Edge Cases
- No disconnect lifecycle handling; relies on KWin object lifetime cleanup.
- Assumes every `window` has `skipTaskbarChanged`; missing signal/property would fail at runtime.
- One-way sync only (`skipTaskbar` → `skipSwitcher`); manual changes to `skipSwitcher` are overwritten on next `skipTaskbar` change.
- Potential semantic mismatch if users expect switcher and taskbar filtering to be independently configurable.

### Study Notes
- This is intentionally minimal and event-driven; no polling.
- Pattern is common in KWin scripts: initialize existing objects, then subscribe to `workspace.windowAdded`.
- Useful reference for property mirroring via Qt signal connections in KWin JS plugins.

