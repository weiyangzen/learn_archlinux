# Research: sources/desktop/plasma-desktop/desktoppackage/contents/InteractiveConsole.qml

Source group: `group-011781-70fbc1f8e0f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/desktoppackage/contents/InteractiveConsole.qml`

### Purpose
QML wrapper that instantiates and controls an `InteractiveConsoleWindow` for Plasma shell scripting/debug use. It bridges external properties/signals (`scriptPath`, `mode`, `visibleChanged`) to the actual console window object.

### Important symbols / configuration
- `property string scriptPath`: input path for scripts to load.
- `property alias mode: interactiveConsole.mode`: exposes internal console mode to parent/users.
- `signal visibleChanged(bool visible)`: re-emits visibility changes.
- `onScriptPathChanged`: calls `interactiveConsole.loadScript(scriptPath)`.
- `Component.onCompleted`:
  - `interactiveConsole.scriptEngine = scriptEngine`
  - `interactiveConsole.visible = true`

### Dependencies
- `import QtQuick`
- `import org.kde.plasma.private.shell`
- Relies on `InteractiveConsoleWindow` type and a `scriptEngine` object available in context (not declared locally).

### Integration role
Acts as a thin adapter component between Plasma shell runtime context and the interactive console UI/window. Likely used where shell scripting console is launched and needs lifecycle hookup to shared script engine.

### Risks
- Implicit dependency on context-provided `scriptEngine`; failure/misbind would break console execution.
- `onScriptPathChanged` loads immediately; no validation/error handling shown.
- Forces `visible = true` on completion, which may be undesirable if embedding contexts expect lazy/open-on-demand behavior.

### Study notes
- Trace where this component is instantiated to confirm `scriptEngine` source.
- Inspect `InteractiveConsoleWindow` API (`mode`, `loadScript`, `scriptEngine`) for expected types and failure behavior.
- Check whether `visibleChanged` signal is consumed elsewhere for window/session management.

---

## FILE: `sources/desktop/plasma-desktop/desktoppackage/contents/defaults`

### Purpose
INI-style defaults defining baseline Plasma containment setup for Desktop and Panel environments.

### Important symbols / configuration
- `[Desktop]`
  - `Containment=org.kde.plasma.folder`
  - `ToolBox=` (empty; effectively disabled/default-none here)
  - `RuntimePlatform=Desktop`
- `[Desktop][ContainmentActions]`
  - `RightButton;NoModifier=org.kde.contextmenu`
  - `MiddleButton;NoModifier=org.kde.paste`
- `[Panel]`
  - `Containment=org.kde.panel`
  - `ToolBox=org.kde.paneltoolbox`
- `[Panel][ContainmentActions]`
  - `RightButton;NoModifier=org.kde.contextmenu`

### Dependencies
- Plugin IDs:
  - `org.kde.plasma.folder`
  - `org.kde.panel`
  - `org.kde.paneltoolbox`
  - `org.kde.contextmenu`
  - `org.kde.paste`
- Parsed by Plasma shell default-layout/config initialization logic.

### Integration role
Provides default behavior and plugin wiring when new desktop/panel containments are created (or reset). It determines initial interaction mappings and which containment/toolbox implementations load.

### Risks
- Hard dependency on plugin IDs being installed; missing plugin can degrade startup UX.
- Empty desktop `ToolBox` may remove expected affordances depending on fallback behavior.
- Input-action bindings are opinionated; changes can silently affect user interaction muscle memory.

### Study notes
- Verify where this file is read in startup path and precedence relative to user config.
- Check fallback behavior when listed plugins are unavailable.
- Compare with distro-specific overrides to understand effective runtime defaults.

---

## FILE: `sources/desktop/plasma-desktop/desktoppackage/contents/main.js`

### Purpose
Startup layout script that applies a default panel template and configures wallpapers for all desktops in the current activity.

### Important symbols / configuration
- `loadTemplate("org.kde.plasma.desktop.defaultPanel")`: loads standard panel layout template.
- `desktopsForActivity(currentActivity())`: fetches desktop containments for active activity.
- Loop sets `desktopsArray[j].wallpaperPlugin = 'org.kde.image'`.
- Commented example:
  - `addWidget("org.kde.plasma.analogclock")` suggests optional widget injection.

### Dependencies
- Plasma scripting runtime globals/functions:
  - `loadTemplate`, `desktopsForActivity`, `currentActivity`.
- Wallpaper plugin ID `org.kde.image`.
- Template package `org.kde.plasma.desktop.defaultPanel`.

### Integration role
Part of initial shell layout provisioning; ensures a panel exists and wallpapers use image plugin across desktops for the current activity.

### Risks
- Assumes template/plugin IDs exist; missing resources could yield partial layout setup.
- Operates only on `currentActivity()` at execution time; other activities may remain unconfigured.
- Minimal error handling/logging, so failures may be silent in user-facing flows.

### Study notes
- Locate execution trigger (first login, reset, package update?) to understand idempotency expectations.
- Confirm whether reruns duplicate panel/template artifacts or are guarded by runtime.
- Inspect activity lifecycle interactions if multi-activity setups are common.

