# Research: sources/desktop/gnome-shell/js/ui/workspaceSwitcherPopup.js

Source group: `group-010244-5dd1fcfc356e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/js/ui/switcherPopup.js`
- **Purpose:** Base popup framework for keyboard/mouse switchers (Alt-Tab family), plus reusable `SwitcherList` UI and arrow drawing.
- **Important symbols/config:** `POPUP_DELAY_TIMEOUT`, `DISABLE_HOVER_TIMEOUT`, `NO_MODS_TIMEOUT`; `mod()` wrap helper; `SwitcherPopup` (abstract, modal grab lifecycle), `SwitcherList` (`item-activated`, `item-entered`, `item-removed`), `SwitcherButton`, `drawArrow()`.
- **Dependencies:** GI UI stack (`Clutter`, `St`, `GLib`, `GObject`) and shell globals via `Main` (`uiGroup`, modal push/pop, monitor layout, OSD manager).
- **Integration role:** Parent class used by concrete switchers; centralizes selection, delayed show, fade/destroy, scroll/highlight behavior, and pointer-outside dismissal.
- **Risks:** Timeout lifecycle complexity (must clear all IDs on destroy), modal grab race handling (Alt released before grab), selection updates on item removal can regress if list and `_items` diverge.
- **Study notes:** Focus on `show()` flow, `_modifierMask` finish logic, and how `SwitcherList.highlight()` triggers horizontal autoscroll with arrow visibility state.

## `sources/desktop/gnome-shell/js/ui/unlockDialog.js`
- **Purpose:** Lock-screen unlock UI: blurred background, clock/prompt transitions, notifications/media, swipe/click/key activation, optional user switching.
- **Important symbols/config:** `IDLE_TIMEOUT`, `HINT_TIMEOUT`, crossfade/scale constants, blur constants; classes `NotificationsBox`, `Clock`, `UnlockDialogLayout`, `UnlockDialog`; signals `failed`, `wake-up-screen`.
- **Dependencies:** GDM auth (`Gdm.Client`, `AuthPrompt`), accounts service, message tray/MPRIS, swipe tracker, time limits manager, layout/background managers, GNOME settings schemas.
- **Integration role:** Main unlock-screen actor in `Shell.ActionMode.UNLOCK_SCREEN`; obtains modal input grab, transitions between clock and auth prompt, emits wake/failure events to surrounding shell logic.
- **Risks:** Many async/event sources (policy changes, notification churn, monitor/background updates, idle watches); auth prompt creation/destruction timing and focus handling are fragile areas.
- **Study notes:** Trace `_ensureAuthPrompt()` + `_onReset()` auth state machine, `_setTransitionProgress()` visual interpolation, and `_updateAuthBlocked()` path for parental time limits.

## `sources/desktop/gnome-shell/js/ui/userWidget.js`
- **Purpose:** Reusable user identity widget (avatar + best-fit name label) for login/unlock/session UIs.
- **Important symbols/config:** `AVATAR_ICON_SIZE`; classes `Avatar`, `UserWidgetLabel`, `UserWidget`; style-driven `icon-size` override and scale-factor-aware sizing.
- **Dependencies:** `St`/`Clutter`/`GObject`, `GLib.file_test` for avatar path existence, `Params.parse` for option defaults.
- **Integration role:** Encapsulates user presentation, including fallback symbolic avatar and real-name vs username switch based on width constraints.
- **Risks:** Style property naming inconsistency risk (`styleClass` param vs St expected field names), repeated `update()` calls on scale/style changes could be frequent.
- **Study notes:** `UserWidgetLabel.vfunc_allocate()` is key for adaptive label selection; `Avatar.update()` toggles between CSS background image and icon child.

## `sources/desktop/gnome-shell/js/ui/welcomeDialog.js`
- **Purpose:** First-run welcome modal with optional launch of GNOME Tour app.
- **Important symbols/config:** `DialogResponse` enum (`SKIP`, `TAKE_TOUR`); `_getOSName()` fallback chain using `GLib.get_os_info()` then `Config.PACKAGE_VERSION`.
- **Dependencies:** `ModalDialog`, `Dialog.MessageDialogContent`, `Shell.AppSystem`, `Main.overview`.
- **Integration role:** Lightweight modal gate; only opens if `org.gnome.Tour.desktop` exists, and can launch Tour with preferred GPU setting.
- **Risks:** Availability depends on desktop file presence; launch failures are not explicitly handled here.
- **Study notes:** Good example of simple modal composition and localized string formatting path for distro/OS naming.

## `sources/desktop/gnome-shell/js/ui/windowAttentionHandler.js`
- **Purpose:** Converts urgency/attention window hints into message tray notifications and activates window on notification click.
- **Important symbols/config:** `WindowAttentionHandler`, internal `WindowAttentionSource` (`MessageTray.Source` subclass), banner format `“%s” is ready`.
- **Dependencies:** `Shell.WindowTracker`, `Main.messageTray`, `MessageTray.NotificationPolicy`.
- **Integration role:** Bridges Mutter/display urgency signals (`window-demands-attention`, `window-marked-urgent`) to shell notifications.
- **Risks:** Assumes `get_window_app(window)` returns usable app metadata; frequent title updates are connected per-source and must disconnect correctly.
- **Study notes:** Filtering rules (`has_focus`, `skip_taskbar`) prevent noisy/pointless notifications; `_sync()` auto-destroys source when urgency clears.

## `sources/desktop/gnome-shell/js/ui/windowManager.js`
- **Purpose:** Core shell window-management orchestration: animations, keybindings, workspace switching/movement, WM dialogs, resize/tile previews, X11 service hooks.
- **Important symbols/config:** Large constant set for animation timings/modes and dimming; classes `DisplayChangeDialog`, `WindowDimmer`, `TilePreview`, `ResizePopup`, internal `WorkspaceTracker`, main `WindowManager`.
- **Dependencies:** Mutter/Shell stack (`Meta`, `Shell`, `global.window_manager`, `global.display`), many UI modules (`altTab`, workspace switcher popup/animation, dialogs, menus, OSD, pad OSD), settings schemas/keybindings.
- **Integration role:** Central event hub between Mutter WM signals and GNOME Shell UX; registers custom handlers for switching, app shortcuts, workspace navigation, and window lifecycle transitions.
- **Risks:** High complexity and statefulness (multiple actor sets for in-flight animations, freeze/thaw resize flow, modal/overview interaction); regressions likely around cancellation/kill paths and cross-feature timing.
- **Study notes:** Prioritize `_shouldAnimateActor()` gating, `_sizeChangeWindow` clone-based resize animation pipeline, `WorkspaceTracker._checkWorkspaces()` dynamic workspace policy, and `_showWorkspaceSwitcher()` directional logic (vertical/RTL/prepend edge case).

## `sources/desktop/gnome-shell/js/ui/windowMenu.js`
- **Purpose:** Right-click/system window menu implementation and manager for showing it at WM-provided rect.
- **Important symbols/config:** `WindowMenu` builds actions (screenshot, minimize/maximize, move/resize grab ops, always-on-top, workspace/monitor moves, close); `WindowMenuManager` owns popup manager and source actor.
- **Dependencies:** `PopupMenu`, `BoxPointer`, `Meta` window APIs, `Screenshot.captureScreenshot`, `Main.layoutManager`.
- **Integration role:** Called from window manager `show-window-menu`; provides policy-aware enable/disable logic based on window capabilities and session mode.
- **Risks:** Screenshot path assumes compositor actor/texture availability; menu teardown relies on unmanaged/open-state signal ordering.
- **Study notes:** Good map of window capability checks (`can_*`, `allows_*`, sticky/workspace constraints) and monitor-neighbor directional move generation.

## `sources/desktop/gnome-shell/js/ui/windowPreview.js`
- **Purpose:** Overview window thumbnail actor with overlay chrome (title/icon/close), DND support, transient-dialog handling, focus/hover interactions.
- **Important symbols/config:** Overlay/scale constants (`WINDOW_OVERLAY_*`, `WINDOW_SCALE_TIME`, `WINDOW_ACTIVE_SIZE_INC`), DND sizing/opacity, icon/title spacing constants; exported `WindowPreview` signals (`selected`, drag signals, `show-chrome`, `size-changed`).
- **Dependencies:** `Shell.WindowPreview`/`Shell.WindowPreviewLayout`, `DND.makeDraggable`, `OverviewControls` state adjustment, `Meta` prefs for close button side.
- **Integration role:** Fundamental unit in workspace overview layout; reports geometry for layout algorithm and mediates activation/close/drag behavior.
- **Risks:** Many transition interactions (overlay fade + container scale + drag restacking); attached-dialog and close-request behavior can be subtle.
- **Study notes:** Inspect `_cachedBoundingBox` update path, `overlayEnabled` gating by workspace state, and `_restack()` logic for overlay z-order correctness.

## `sources/desktop/gnome-shell/js/ui/workspace.js`
- **Purpose:** Overview workspace implementation: window-preview layout strategy, background rounding, drag/drop target behavior, workspace-specific window tracking.
- **Important symbols/config:** Layout constants (`WINDOW_PREVIEW_MAXIMUM_SCALE`, `WINDOW_REPOSITIONING_DELAY`, layout scoring weights); classes `LayoutStrategy`, `UnalignedLayoutStrategy`, `WorkspaceLayout`, `WorkspaceBackground`, `Workspace`.
- **Dependencies:** `WindowPreview`, `BackgroundManager`, overview controls, DND, util lerp, monitor/workarea data from `Main.layoutManager`.
- **Integration role:** Computes/animates thumbnail grid, interpolates between live-session positions and picker layout, manages add/remove of previews on workspace+monitor events.
- **Risks:** Algorithmic/layout complexity with frozen-layout transitions; delayed reposition timeout tied to pointer motion can be sensitive; many signal connections across windows/workspace/monitor.
- **Study notes:** Key path is `WorkspaceLayout.vfunc_allocate()` plus `_createBestLayout()` search heuristic; also review `_doAddWindow()` transient handling and `prepareToLeaveOverview()` freeze/unfreeze lifecycle.

## `sources/desktop/gnome-shell/js/ui/workspaceAnimation.js`
- **Purpose:** Full-screen animated workspace switching system for keyboard and touchpad/scroll swipe gestures across monitors.
- **Important symbols/config:** `WINDOW_ANIMATION_TIME`, `WORKSPACE_SPACING`; classes `BaseWorkspaceGroup`, `WorkspaceGroup`, `WorkspaceBackground`, `MonitorGroup`, `WorkspaceAnimationController`.
- **Dependencies:** `SwipeTracker`, background manager, monitor constraints/layout, `Main` overview/modal APIs, `Meta` workspace geometry/prefs.
- **Integration role:** Creates temporary cloned monitor/workspace scene graph, drives progress-based transitions, handles gesture begin/update/end, and syncs activation at completion.
- **Risks:** Temporary scene management and modal grab/unredirect toggling are critical; incorrect cleanup can leak clones or leave input state inconsistent.
- **Study notes:** Follow `_prepareWorkspaceSwitch()` / `_finishWorkspaceSwitch()` symmetry, `MonitorGroup.progress` coordinate mapping (vertical/horizontal/RTL), and interpolation across monitors in `updateSwipeForMonitor()`.

## `sources/desktop/gnome-shell/js/ui/workspaceSwitcherPopup.js`
- **Purpose:** Ephemeral on-screen workspace indicator popup shown during workspace switches.
- **Important symbols/config:** `ANIMATION_TIME`, `DISPLAY_TIMEOUT`; classes `MonitorWorkspaceSwitcherPopup`, `WorkspaceSwitcherPopup`.
- **Dependencies:** `Main.uiGroup`, monitor constraints, workspace manager signals, `Meta.prefs_get_workspaces_only_on_primary`.
- **Integration role:** Visual feedback component invoked by `WindowManager._showWorkspaceSwitcher()`; supports per-monitor indicators when workspaces are not primary-only.
- **Risks:** Timeout/opacity animation overlap if rapidly retriggered; relies on destroy-time timeout cleanup.
- **Study notes:** `display()` behavior reuses actor and refreshes indicators, then auto-fades and self-destroys on timeout.

