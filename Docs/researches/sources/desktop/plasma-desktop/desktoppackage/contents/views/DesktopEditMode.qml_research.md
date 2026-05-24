# Research: sources/desktop/plasma-desktop/desktoppackage/contents/views/DesktopEditMode.qml

Source group: `group-011790-9f835f9a55a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [Desktop.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/desktoppackage/contents/views/Desktop.qml)
- **Purpose:** Main desktop view controller for containment presentation, edit-mode shell, side panel routing (widget explorer/activity manager), wallpaper-derived accent color updates, containment switch animation, and preview banner placement.
- **Important symbols/config:**
  - `toggleWidgetExplorer()` / `toggleActivityManager()` drive `sidePanelStack.state` and dynamic `Loader` source.
  - `editModeRect` computes safe editable region from `desktop.strictAvailableScreenRect`, panel config rect, and side-panel occupancy.
  - `pendingUninstallTimer` batches widget uninstall requests and cleans up `widgetExplorer` after 60s.
  - `sidePanel` (`PlasmaCore.Dialog`) computes edge/location from containment + RTL, and binds hide behavior to loaded panel item state.
  - `onContainmentChanged` + `switchAnim` handle animated transition between old/new containment items.
  - `wallpaperColors` `Loader` (`Kirigami.ImageColors`) updates `desktop.accentColor` from wallpaper palette/accent.
- **Dependencies:** `QtQuick`, `PlasmaCore`, `KWindowSystem/KX11Extras`, `ActivitySwitcher.Backend`, `Kirigami`, local QML modules (`../activitymanager`, `../explorer`), and external `desktop`/`containment.plasmoid.corona` context properties.
- **Integration role:** Central mediator between Plasma shell backend state (activities, edit mode, panel config, wallpaper) and visible desktop overlays/dialogs; hands containment parentage and geometry coordination to child views.
- **Risks:**
  - Many cross-object null-sensitive bindings (`containment`, `item`, `wallpaper`) can regress if lifecycle ordering changes.
  - Complex geometry math (`editModeRect`, side panel x/y) is edge-sensitive (RTL, right-edge parent, panel config overlap).
  - Dynamic `Loader`/state machine and explicit `source=""` unload behavior can hide timing bugs.
  - X11-specific activation path (`forceActiveWindow`) diverges from Wayland behavior.
- **Study notes:** Trace state transitions for `sidePanelStack` (`closed/activityManager/widgetExplorer`) and confirm how `desktop` context properties are injected (especially `strictAvailableScreenRect`, `screenToFollow`, preview banner fields).

### [DesktopEditMode.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/desktoppackage/contents/views/DesktopEditMode.qml)
- **Purpose:** Visual and interaction layer for desktop edit mode: blurred backdrop, zoomed/rounded containment framing, animated repositioning, and toolbar actions.
- **Important symbols/config:**
  - `open` bound on completion to `containment.plasmoid.corona.editMode`.
  - `editModeUi` uses `editModeRect` and `containmentParent.scaleFactor` from parent file for animated zoom/placement.
  - Toolbar actions map to corona/plasmoid actions: add widgets, add panel context menu, manage containments, overflow “More”, and exit edit mode.
  - `Kirigami.ShadowedRectangle` + `MultiEffect` + `Kirigami.ShadowedTexture` provide mask/radius/shadow transitions.
- **Dependencies:** `QtQuick`, `QtQuick.Effects`, `QtQuick.Layouts`, `PlasmaCore`, `Plasma Components`, `Kirigami`, `KCM` import present, and parent-scope IDs (`root`, `containment`, `editModeRect`, `containmentParent`).
- **Integration role:** Loaded by `Desktop.qml` `editModeLoader`; consumes parent geometry and scale state to keep edit UI aligned with desktop containment and avoid accidental edit-mode exits.
- **Risks:**
  - Strong reliance on parent context IDs makes component reuse fragile outside this exact host.
  - Binding `open` in `Component.onCompleted` assumes `containment` is valid and stable by completion time.
  - Extra click-consuming `MouseArea` is intentional; accidental size changes can block expected interactions.
- **Study notes:** Verify toolbar action availability in different containment/corona states and test animations during rapid edit-mode toggles.

### [Panel.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/desktoppackage/contents/views/Panel.qml)
- **Purpose:** Panel view skin/behavior controller handling floating vs non-floating geometry, opacity/adaptive modes, window-touch detection, containment display hints, and focus indicator rendering.
- **Important symbols/config:**
  - Floating/opacity state machine in `onStateTriggersChanged` sets `panelOpacity`, `floatingnessTarget`, and containment display hint flags.
  - `TaskManager.TasksModel` (`visibleWindowsModel`) with region filter drives `touchingWindowDirect`; debounce timer smooths false-positive flashes.
  - Multiple `KSvg.FrameSvgItem` layers (`translucent`, `opaque`, floating variants) choose masks/backgrounds by state.
  - Properties explicitly consumed by C++ `PanelView` (`topShadowMargin`, `panelMask`, `floatingTranslucentItemOffset`, padding/floating metrics).
  - `adjustPrefix()` maps panel edge to SVG prefix orientation.
- **Dependencies:** `QtQuick`, `QtQuick.Window`, `QtQuick.Layouts`, `QtQml`, `PlasmaCore`, `KSvg`, `TaskManager`, `KWindowSystem/KX11Extras`, `Kirigami`, `org.kde.plasma.shell.panel`, plasmoid context, and C++ bridge expectations.
- **Integration role:** QML-side visual/state logic tightly coupled with panel C++ backend; provides dynamic masks/geometry and display-hint signaling for applets and shell behavior.
- **Risks:**
  - Explicit comment warns property-contract coupling with `panelview.cpp`; renames/semantic changes can break runtime behavior.
  - X11 compositing exceptions force transparency behavior changes, so cross-platform testing is required.
  - Region-based touching detection and debounce timing can still produce edge flicker under unusual window placement.
- **Study notes:** Cross-read with `panelview.cpp` to map every “read from C++” property and validate assumptions about animation ownership (`floatingness` animation handled in C++).

### [PreviewBanner.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/desktoppackage/contents/views/PreviewBanner.qml)
- **Purpose:** Lightweight clickable banner showing preview title/subtitle in desktop corner.
- **Important symbols/config:**
  - Width avoids `childrenRect.width` binding loop by using max implicit label width.
  - `TapHandler` accepts left/right buttons and calls `desktop.showPreviewBannerMenu(...)`.
  - Two `PlasmaExtras.ShadowedLabel` items render heading-like title and subtitle.
- **Dependencies:** `QtQuick`, `PlasmaExtras`, `Kirigami`, and host-provided `desktop` properties (`previewBannerTitle`, `previewBannerText`, menu function).
- **Integration role:** Loaded from `Desktop.qml` `previewBannerLoader`, with host-driven positioning and visibility gating.
- **Risks:**
  - Entire behavior depends on external `desktop` API surface; missing properties break display/interactions.
  - Right-aligned anchoring and implicit-size-based width need validation with long/localized strings.
- **Study notes:** Check i18n/overflow behavior for long banner text and whether right-click menu expectations differ across platforms.

