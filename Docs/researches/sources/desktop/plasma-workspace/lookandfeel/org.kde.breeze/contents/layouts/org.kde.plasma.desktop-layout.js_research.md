# Research: sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/layouts/org.kde.plasma.desktop-layout.js

Source group: `group-012676-82fbdd6248de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/layouts/org.kde.plasma.desktop-layout.js`

### Purpose
Defines a minimal Plasma desktop layout initialization script for Breeze look-and-feel:
1. Loads the default desktop panel template.
2. Sets wallpaper plugin for every desktop in the current activity.

### Important Symbols / Configuration
- `loadTemplate("org.kde.plasma.desktop.defaultPanel")`
  - Imports/applies a predefined default panel layout.
- `desktopsForActivity(currentActivity())`
  - Fetches desktop views bound to the active activity.
- `wallpaperPlugin = 'org.kde.image'`
  - Forces image-based wallpaper backend on each desktop.

### Dependencies
- Plasma layout scripting runtime (JavaScript API exposed by `plasma-workspace`).
- Template id: `org.kde.plasma.desktop.defaultPanel`.
- Wallpaper plugin id: `org.kde.image`.
- Activity/desktop API functions: `currentActivity()`, `desktopsForActivity(...)`.

### Integration Role
Acts as a Breeze look-and-feel layout entry script: when applied, it ensures baseline panel setup and a consistent wallpaper engine for desktops in the active activity.

### Risks / Caveats
- Hard-codes wallpaper plugin to `org.kde.image`; non-image wallpaper defaults are overwritten.
- Applies only to desktops in `currentActivity()`, not necessarily all activities.
- Assumes template/plugin ids are available; missing components could cause partial layout application.

### Study Notes
- This file is intentionally small and declarative, delegating most behavior to template/plugin identifiers.
- To trace actual UI effects, inspect:
  - the referenced panel template definition,
  - the `org.kde.image` wallpaper plugin behavior,
  - Plasma scripting API docs for activity scoping.

