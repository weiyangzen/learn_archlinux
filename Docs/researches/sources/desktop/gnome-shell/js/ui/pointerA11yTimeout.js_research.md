# Research: sources/desktop/gnome-shell/js/ui/pointerA11yTimeout.js

Source group: `group-010242-bdec91db1421`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/js/ui/osdMonitorLabeler.js`
- **Purpose:** Shows per-monitor textual OSD labels (typically connector/monitor identification) and clears them when client disappears.
- **Important symbols/config:** `OsdMonitorLabel` (widget + placement), `OsdMonitorLabeler` (`show()`, `hide()`, `_trackClient()`); uses bus name watch via `Gio.bus_watch_name`; per-monitor label map keyed by monitor index.
- **Dependencies:** `Main.uiGroup`, `Main.layoutManager`, `global.backend.get_monitor_manager()`, `global.compositor` unredirect toggles.
- **Integration role:** Bridge between an external D-Bus client and GNOME Shell monitor overlays.
- **Risks:** Single-client ownership model (`_client`) rejects concurrent callers; `for..in` over arrays is legacy style; compositor unredirect balance depends on destroy path.
- **Study notes:** Labels are `deepUnpack()`’d, sorted, then joined with spaces; RTL handling pins label box to right edge of work area.

## FILE: `sources/desktop/gnome-shell/js/ui/osdWindow.js`
- **Purpose:** Generic monitor-scoped OSD window for icon + label + level bar (e.g., volume/brightness feedback).
- **Important symbols/config:** `HIDE_TIMEOUT=1500`, `FADE_TIME=100`, `LEVEL_ANIMATION_TIME=100`; `OsdWindow`, `OsdWindowManager`, `_showOsdWindow()`, `showOne()/showAll()/hideAll()`.
- **Dependencies:** `BarLevel.BarLevel`, `Layout.MonitorConstraint`, `Main.uiGroup`, `GLib.timeout_add_once`, compositor unredirect.
- **Integration role:** Central OSD presentation service keyed by monitor index and monitor topology changes.
- **Risks:** Manager assumes `levels[i]` object presence for display; max level defaults vary (`show()` uses `-1` fallback while setter default is `1`); transition/state timing bugs would impact flicker.
- **Study notes:** `setLevel()` animates only if currently visible; `_updateBoxVisibility()` hides value container when both label/level are hidden.

## FILE: `sources/desktop/gnome-shell/js/ui/overview.js`
- **Purpose:** Top-level controller for Overview lifecycle, gestures, drag/drop behavior, modal grabs, and state transitions.
- **Important symbols/config:** `ANIMATION_TIME=250`; `OverviewActor`; `OverviewShownState` FSM (`HIDDEN/HIDING/SHOWING/SHOWN`) with guarded transitions in `_changeShownState()`.
- **Dependencies:** `Main.layoutManager`, `Main.sessionMode`, `Main.wm` keybindings, `SwipeTracker`, `OverviewControls`, DND, global display/window stack.
- **Integration role:** Orchestrates entering/leaving overview, exposes `dash`, search entry/controller, emits signals (`showing`, `shown`, `hiding`, `hidden`, drag events).
- **Risks:** Complex async state interactions (`_shown`, `_visible`, `_visibleTarget`, `_animationInProgress`) can race; invalid transition throws hard error; modal-grab conflicts trigger forced hide.
- **Study notes:** `coverPane` is a critical interaction shield during transitions; XDND hover timeout can activate hovered window then exit overview.

## FILE: `sources/desktop/gnome-shell/js/ui/overviewControls.js`
- **Purpose:** Implements Overview’s internal layout/state machine across search, workspaces, thumbnails, dash, and app grid.
- **Important symbols/config:** `ControlsState` (`HIDDEN`, `WINDOW_PICKER`, `APP_GRID`), `SIDE_CONTROLS_ANIMATION_TIME=250`, `OverviewAdjustment.getStateTransitionParams()`, `ControlsManagerLayout`.
- **Dependencies:** `AppDisplay`, `Dash`, `SearchController`, `WorkspacesView`, `WorkspaceThumbnail`, `Main.layoutManager`, WM keybindings.
- **Integration role:** Animation/interaction core behind Overview visuals and transitions, including overlay key behavior and swipe gesture progression.
- **Risks:** High coupling between layout math and transition states; rounding of interpolated states can produce edge-case visual jumps; many event paths (overlay key, keynav, gesture, toggle button) must stay coherent.
- **Study notes:** Layout caches workspace boxes per state and interpolates during transitions; search-active mode cross-fades/hides app/workspace surfaces and shows search controller.

## FILE: `sources/desktop/gnome-shell/js/ui/padOsd.js`
- **Purpose:** On-screen display/editor for tablet pad buttons/rings/strips/dials, including per-action mapping UI and D-Bus entrypoint.
- **Important symbols/config:** `PadChooser`, `ActionComboBox`, `ActionEditor`, `PadDiagram` (SVG + CSS composition), `PadOsd`, `PadOsdService` (`org.gnome.Shell.Wacom.PadOsd`).
- **Dependencies:** `Meta` pad feature/direction enums, `GDesktopEnums.PadButtonAction`, `Rsvg` rendering, `Gio.Settings` per-action paths, popup menu framework, `global.display.request_pad_osd`.
- **Integration role:** User-facing configuration surface + runtime pad feedback/highlighting; D-Bus service enables external triggering.
- **Risks:** Relies on SVG id naming conventions for label coordinates; dynamic grouped-device switching destroys/recreates OSD; editing flow/state (`_editedAction`) is complex and mode-sensitive.
- **Study notes:** Left-handed mode rotates rendering and mirrors label coordinates; ring/strip/dial edits intentionally chain CCW/UP to CW/DOWN follow-up editing.

## FILE: `sources/desktop/gnome-shell/js/ui/pageIndicators.js`
- **Purpose:** Reusable page-dot indicator bar with click activation and smooth interpolation for fractional page positions.
- **Important symbols/config:** Inactive opacity/scale constants; `setNPages()`, `setCurrentPosition()`, `page-activated` signal.
- **Dependencies:** `St.Button`, `Graphene.Point` pivot scaling, `Clutter` orientation/alignment.
- **Integration role:** Shared pagination UI (e.g., app grid/workspace-like pagers).
- **Risks:** Child removal logic uses negative `splice(diff)` semantics, subtle but intentional; hover/pressed visual state depends on frequent updates.
- **Study notes:** Progress is `max(1 - |currentPosition - pageIndex|, 0)`, so nearest page smoothly scales/brights while others remain reduced.

## FILE: `sources/desktop/gnome-shell/js/ui/panel.js`
- **Purpose:** Builds and maintains the top bar: activities, date menu, quick settings, indicators, layout, and panel-wide interactions.
- **Important symbols/config:** `WorkspaceDot`, `WorkspaceIndicators`, `ActivitiesButton`, `QuickSettings`, `Panel`; `PANEL_ITEM_IMPLEMENTATIONS` maps role→constructor.
- **Dependencies:** Many status modules (`volume`, `network`, `bluetooth`, etc.), `PanelMenu`, `PopupMenuManager`, `Main.sessionMode`, `Main.overview`, `CtrlAltTab`.
- **Integration role:** Primary session-mode-dependent shell chrome; hosts status area and routes menu interactions.
- **Risks:** Async indicator setup with optional imports needs failure tolerance; dynamic session layout updates can produce ordering/visibility edge cases; window-drag gesture logic depends on stacking/frame geometry assumptions.
- **Study notes:** Panel allocates left/center/right with work-area-aware center offset; message tray banner alignment follows date menu side.

## FILE: `sources/desktop/gnome-shell/js/ui/panelMenu.js`
- **Purpose:** Base classes for panel buttons and attached popup menus, including sizing, focus, and accessibility behavior.
- **Important symbols/config:** `ButtonBox` (theme padding-aware allocation), `Button` (`setMenu()`, click gesture, menu keyboard navigation), `'menu-set'` signal.
- **Dependencies:** `PopupMenu` classes, `Main.uiGroup`, Clutter gestures/focus manager.
- **Integration role:** Foundation for most panel indicators/menus.
- **Risks:** Menu lifecycle must be managed carefully when replacing menus; keyboard navigation correctness depends on focus group wiring.
- **Study notes:** On menu open, max-height is computed from monitor work area and scale factor to keep menus inside visible bounds.

## FILE: `sources/desktop/gnome-shell/js/ui/pointerA11yTimeout.js`
- **Purpose:** Visualizes pointer accessibility timeout as a radial pie timer and manages cursor mode for gesture timeouts.
- **Important symbols/config:** `PieTimer.angle` property, `SUCCESS_ZOOM_OUT_DURATION=150`, `PointerA11yTimeout` seat signal listeners.
- **Dependencies:** `Cairo` drawing, `Main.uiGroup`, seat signals `ptr-a11y-timeout-started/stopped`.
- **Integration role:** UX feedback component for dwell/gesture accessibility features.
- **Risks:** Multiple rapid timeout events rely on destroy callbacks to avoid stale timers; cursor type changes must always be restored on stop.
- **Study notes:** Timer fades in, sweeps angle linearly to `2π`, then performs success zoom-out/fade before self-destroy.

## FILE: `sources/desktop/gnome-shell/js/ui/pointerWatcher.js`
- **Purpose:** Efficient pointer polling service that stops polling while user idle and multiplexes multiple watchers.
- **Important symbols/config:** `IDLE_TIME=1000`; singleton `getPointerWatcher()`; `addWatch(interval, cb)` and `PointerWatch.remove()`.
- **Dependencies:** `global.backend.get_core_idle_monitor()`, `GLib.timeout_add`.
- **Integration role:** Shared low-level utility for components needing pointer movement updates.
- **Risks:** All callbacks run at minimum requested interval (not per-watch schedules); heavy callbacks can impact responsiveness; correctness depends on idle monitor state transitions.
- **Study notes:** `_updatePointer()` only notifies when coordinates changed and guards safe self-removal during callback iteration.

## FILE: `sources/desktop/gnome-shell/js/ui/popupMenu.js`
- **Purpose:** Core popup menu framework (items, submenus, sections, toggles, ornaments, focus/navigation, global menu manager).
- **Important symbols/config:** `Ornament` enum; `PopupBaseMenuItem` hierarchy; `Switch` + `PopupSwitchMenuItem`; `PopupMenuBase`, `PopupMenu`, `PopupSubMenu`, `PopupMenuManager`.
- **Dependencies:** `BoxPointer` animations, `Main.pushModal/popModal`, `Shell.ActionMode.POPUP`, accessibility (`Atk`) and focus manager.
- **Integration role:** Backbone for shell menus across panel, quick settings, and contextual menus.
- **Risks:** Modal/grab and active-menu switching are complex; separator visibility recalculation tied to open-state events may miss unusual structural updates; submenu scrolling/animation behavior depends on max-height styling.
- **Study notes:** Manager listens to captured events to close on outside click, Esc, and to swap hovered menus under active grab.

## FILE: `sources/desktop/gnome-shell/js/ui/quickSettings.js`
- **Purpose:** Quick settings UI framework: toggles, toggle-with-submenu, sliders, grid layout with column spans, overlay submenus, dimming.
- **Important symbols/config:** `QuickSettingsItem`, `QuickToggle`, `QuickMenuToggle`, `QuickSlider`, `QuickToggleMenu`, `QuickSettingsLayout`, `QuickSettingsMenu`, `SystemIndicator`; `POPUP_ANIMATION_TIME=400`.
- **Dependencies:** Popup menu framework, `Slider`, `Main.layoutManager`, `Clutter.BrightnessContrastEffect`, `Meta.LaterType` for overlay offset sync.
- **Integration role:** Structural layer used by panel quick settings indicators and their detailed submenus.
- **Risks:** Overlay positioning via deferred transform calculations can be timing-sensitive; nested menu dimming/animation states can desync if interrupted.
- **Study notes:** Grid layout computes rows by `column-span`; when child submenu is open, row spacing accounts for overlay height beneath that row.

## FILE: `sources/desktop/gnome-shell/js/ui/remoteSearch.js`
- **Purpose:** Loads external search providers from `.ini` files and mediates D-Bus calls for results, metadata, activation, and launch.
- **Important symbols/config:** `loadRemoteSearchProviders()`, interface XML for `SearchProvider` v1/v2, classes `RemoteSearchProvider` and `RemoteSearchProvider2`.
- **Dependencies:** `FileUtils.collectFromDatadirs('search-providers')`, `GioUnix.DesktopAppInfo`, `Gio.DBusProxy`, `Shell.util_create_pixbuf_from_data`.
- **Integration role:** Provider backend for shell search UI.
- **Risks:** Provider errors/timeouts are expected and handled with logs + empty results; duplicate `ObjectPath` entries are silently skipped; metadata icon parsing must handle variant shapes safely.
- **Study notes:** Settings-based filtering uses `disable-external`, `disabled`, `enabled`, and `sort-order`; fallback sorting is locale-aware app name collation.

## FILE: `sources/desktop/gnome-shell/js/ui/ripples.js`
- **Purpose:** Small reusable ripple animation helper (three concentric waves).
- **Important symbols/config:** `Ripples.addTo(stage)`, `playAnimation(x,y)`, `_animRipple()` with tuned delays/durations/scales.
- **Dependencies:** `St.BoxLayout` actors, `Clutter` easing modes.
- **Integration role:** Visual feedback effect (e.g., hot-corner style cues).
- **Risks:** Must call `addTo()` before `playAnimation()`; repeated plays depend on actor sizing and translation assumptions.
- **Study notes:** Opacity starts at `sqrt(startOpacity)` for perceptually better fade progression.

## FILE: `sources/desktop/gnome-shell/js/ui/runDialog.js`
- **Purpose:** Modal “Run Command” dialog (Alt+F2 style) with command/file launching, completion, history, and internal debug commands.
- **Important symbols/config:** Lockdown keys (`disable-command-line`), terminal keys (`exec`, `exec-arg`), internal commands (`lg`, `debugexit`, `rt`, `check_cloexec_fds`).
- **Dependencies:** `ModalDialog`, `ShellEntry`, `HistoryManager`, `ParentalControlsManager`, `Util.trySpawnCommandLine`, Gio filename completer.
- **Integration role:** Developer/user command launcher integrated with shell settings and parental/lockdown policy.
- **Risks:** PATH directory scanning for completion is synchronous and can be expensive; internal commands are gated but still powerful; command errors need robust user feedback.
- **Study notes:** `Ctrl+Enter` runs command in configured terminal; failed spawn falls back to “open as file/URI” resolution in home/absolute paths.

## FILE: `sources/desktop/gnome-shell/js/ui/screenShield.js`
- **Purpose:** Screen lock/screensaver controller managing idle transitions, lightbox fades, lock dialog, pointer visibility, modal grabs, suspend integration, and lock state persistence.
- **Important symbols/config:** Schemas/keys for lock enable+delay and lockdown disable; timings `STANDARD_FADE_TIME`, `MANUAL_FADE_TIME`, `CURTAIN_SLIDE_TIME`; runtime state key `screenShield.locked`.
- **Dependencies:** `GnomeSession.Presence`, `LoginManager`, `ShellDBus.ScreenSaverDBus`, `Lightbox`, `Main.sessionMode` unlock dialog, smartcard and credential managers.
- **Integration role:** Central security/idle path from session activity changes to locking/unlocking and D-Bus exposure.
- **Risks:** Many async/stateful paths (idle wake, lock timeout, dialog lifecycle, suspend, modal state) can race; cursor inhibition/uninhibition must stay balanced; inhibition logic depends on login-session availability.
- **Study notes:** Uses two lightboxes (long idle fade vs short manual fade); lock is skipped when policy disables it; relock-after-crash uses compositor “later” to defer until redraw.

