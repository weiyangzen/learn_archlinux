# Research: sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012386-5975891d8aec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/zh_CN/kaccess.po`
- **Purpose:** zh_CN localization for `kaccess` (KDE accessibility daemon UI/messages), especially AccessX state changes and confirmation dialogs.
- **Important symbols/config:** Key state notifications (Shift/Ctrl/Alt/Meta/etc.), AccessX features (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), gesture-triggered confirmation policies.
- **Dependencies:** Strings reference `kaccess.cpp`/`main.cpp`; integrated with keyboard accessibility stack and notification/dialog systems.
- **Integration role:** User-facing text layer for runtime accessibility prompts, warnings, and feature toggles.
- **Risks:** Terminology consistency across modifier keys and AccessX features is critical; mistranslation could cause user misconfiguration.
- **Study notes:** Dynamic `%1..%4` activation/deactivation prompts indicate combinational state logic in backend.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_access.po`
- **Purpose:** Localization for Accessibility KCM (System Settings module) including keyboard, bell, zoom, screen reader, color correction, and shake cursor.
- **Important symbols/config:** Multiple `.kcfg` keys (e.g., `StickyKeys`, `SlowKeysDelay`, `VisibleBell`, `Zoom`, `ScreenReader Enabled`), and QML pages under `ui/*`.
- **Dependencies:** KCM backend (`kcmaccess.cpp`), KWin effects, Orca (`gsettings`, `orca --setup`), Notifications KCM.
- **Integration role:** Central configuration frontend for accessibility features across KWin effects and input behavior.
- **Risks:** Wayland/X11 capability differences (e.g., zoom scroll gestures only on Wayland); Orca missing-path flows must stay clear.
- **Study notes:** Strong split between declarative config schema (`kcfg`) and rich QML UI suggests model-binding-driven settings architecture.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (create/edit/delete activities).
- **Important symbols/config:** `ActivityEditor.qml`, per-activity permissions (tracking app/file usage, screen/sleep behavior), switch shortcut.
- **Dependencies:** `activityconfig.cpp`; Activity Manager service.
- **Integration role:** UI text for lifecycle management of Plasma activities and activity-specific behavior controls.
- **Risks:** Privacy-related wording (“tracking file and app use”) must remain explicit.
- **Study notes:** Includes destructive-action confirmation pattern for delete flow.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_baloofile.po`
- **Purpose:** Localization for File Search indexing KCM (Baloo).
- **Important symbols/config:** Indexer pause/resume, scope modes (none/names/names+content), hidden files toggle, include/exclude locations, index data deletion.
- **Dependencies:** Baloo indexer backend, KRunner/launcher search consumers.
- **Integration role:** Controls index behavior affecting search across workspace/applications.
- **Risks:** Deletion/rebuild warnings are high-impact; incorrect translation could cause accidental data/index loss.
- **Study notes:** UI exposes both policy (what to index) and operational state/progress (“currently indexing”).

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user-directory path settings.
- **Important symbols/config:** Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects folder fields.
- **Dependencies:** QML `ui/main.qml` + URL requester component; likely XDG user dirs backend.
- **Integration role:** Sets default paths used by file dialogs and desktop features.
- **Risks:** Mislabeling of folder semantics can redirect user content unexpectedly.
- **Study notes:** Mostly static labels/tooltips; low logic complexity.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount KCM.
- **Important symbols/config:** Global unknown-device automount toggle, per-device `On Login` / `On Attach`, “Forget Device”.
- **Dependencies:** `DeviceModel.cpp`, Solid/hardware device metadata (UDI), automounter service.
- **Integration role:** Policy layer between hardware detection and automatic mount behavior.
- **Risks:** “remembered device” logic explanation must be precise; security/usability implications.
- **Study notes:** Distinguishes attached vs disconnected known devices, indicating persistent device history model.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller KCM (device inspection + optional pointer/keyboard emulation).
- **Important symbols/config:** Device/controller types, connection types, axis/button state models, “allow using as pointer and keyboard”.
- **Dependencies:** `device.cpp`, `axesmodel.cpp`, `buttonmodel.cpp`, input stack and power/session behavior interactions.
- **Integration role:** Hardware capability visibility and behavior toggle for non-game desktop interaction.
- **Risks:** Incorrect mappings for button/axis names reduce usability and testing reliability.
- **Study notes:** Mentions sleep/lock side effects while controller is active, highlighting cross-module power integration.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_kded.po`
- **Purpose:** Localization for background services manager KCM (`kded6` services).
- **Important symbols/config:** Start/stop service actions, startup auto-load toggles, status filters (all/running/not running).
- **Dependencies:** `kcmkded.cpp`, kded D-Bus/service manager.
- **Integration role:** Enables runtime and startup management for KDE background modules.
- **Risks:** Failure messages and restart side effects must be clear; services may self-disable by environment.
- **Study notes:** Includes explicit warning to report bugs if user disables services as workaround.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_keyboard.po`
- **Purpose:** Localization for keyboard settings KCM (layouts, repeat rate, model, switching behavior, shortcuts).
- **Important symbols/config:** Layout add/set dialog, spare layouts, NumLock startup policy, repeat delay/rate, legacy X11 shortcuts, xkb options.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `tastenbrett` preview app.
- **Integration role:** Core keyboard input configuration for Plasma.
- **Risks:** X11/Wayland behavior differences and legacy shortcut wording can confuse if inaccurate.
- **Study notes:** Includes preview failure explanation for invalid model/layout/variant combinations and external xkb definitions.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM.
- **Important symbols/config:** Import/export schemes (`*.kksrc`), add app/command shortcuts, conflict resolution (`Reassign`), standard categories (File/Edit/View…).
- **Dependencies:** Global shortcuts daemon/service (`globalaccel`), model classes (`globalaccelmodel`, `basemodel`).
- **Integration role:** Workspace-wide accelerator management and conflict handling.
- **Risks:** Conflict dialogs with `%1..%5` entities must stay unambiguous to avoid accidental override.
- **Study notes:** Supports custom command/script entries and bulk category shortcut deletion with undo.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior/settings KCM.
- **Important symbols/config:** On-screen position (top/center), history mode (disabled/suggestions/autocomplete), per-activity/all-activity history clearing, plugin entry point.
- **Dependencies:** KRunner and activity context.
- **Integration role:** Fine-tunes launcher UX and historical suggestion behavior.
- **Risks:** Activity-scoped history deletion labels must be exact for privacy expectations.
- **Study notes:** Delegates plugin-level control to separate search-plugin configuration surface.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_landingpage.po`
- **Purpose:** Localization for Settings landing/quick personalization page.
- **Important symbols/config:** Theme quick switch (light/dark/automatic by time), animation speed, single-click behavior, links to more appearance/behavior pages.
- **Dependencies:** `kdeglobals` KConfig entries (look-and-feel packages, animation factor, singleClick).
- **Integration role:** High-level entry point aggregating common personalization controls.
- **Risks:** Ambiguous “automatic” day/night theme descriptions could mislead if not clear.
- **Study notes:** Bridges global theme package switching with broader settings navigation.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma search plugin management (KRunner/launcher/overview).
- **Important symbols/config:** Favorite vs available plugins, “Get New Plugins”, plugin installer confirmation and script/packagekit flows.
- **Dependencies:** `plasmasearch` KCM + `plugininstaller/*` backend jobs (script, PackageKit, zypper).
- **Integration role:** Controls search provider enablement and external plugin install/uninstall lifecycle.
- **Risks:** Security-sensitive warnings for script/binary install are critical; mistranslation can weaken trust boundary.
- **Study notes:** Installer supports noninteractive mode and explicit risk-acceptance UI.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_recentFiles.po`
- **Purpose:** Localization for recent-files/activity-history retention KCM.
- **Important symbols/config:** Keep-history duration (including “Forever”), selective forgetting windows, app include/exclude lists, remember-opened-documents options.
- **Dependencies:** `kactivitymanagerd` plugin settings (`Scoring` group), `kcm_recentFiles.cpp`.
- **Integration role:** Privacy/recency policy for activity-driven features and launcher history.
- **Risks:** Time-window wording must be precise to prevent unexpected history retention/deletion.
- **Study notes:** Mixes immediate purge actions with long-term retention policy.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_smserver.po`
- **Purpose:** Localization for session management and logout behavior KCM.
- **Important symbols/config:** Confirm logout, session restore mode, ignored apps list, firmware/UEFI next-boot entry toggle.
- **Dependencies:** `smserversettings.kcfg`, session manager, platform firmware reboot request support.
- **Integration role:** Governs startup restore semantics and shutdown/logout UX policy.
- **Risks:** Firmware reboot messaging is high-impact; incorrect wording can cause unintended reboot target confusion.
- **Study notes:** Supports both automatic and manual (Save Session button) restore workflows.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action rules editor.
- **Important symbols/config:** Action name/icon/command, predicate tree with match types (`Property Match`, conjunction/disjunction, interface match), `%f/%d/%i` command expansions.
- **Dependencies:** Solid hardware framework, action parser (`PredicateItem`, `SolidActions.cpp`), desktop-file generator tool.
- **Integration role:** User-defined device-triggered command actions based on hardware properties.
- **Risks:** Rule validity and command placeholders are error-prone; wrong translation may cause unsafe command execution assumptions.
- **Study notes:** Includes non-deletable entries and parse-error paths; indicates layered predicate AST model.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme KCM.
- **Important symbols/config:** Theme selection including `None`, preview, remove constraints (cannot delete active/system theme), “Get New”.
- **Dependencies:** Splash theme settings (`splashscreensettings.kcfg`), preview backend.
- **Integration role:** Startup visual theme selection and lifecycle management.
- **Risks:** Deletion constraints must be clearly communicated to avoid user confusion.
- **Study notes:** Minimal but includes explicit preview failure status.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_tablet.po`
- **Purpose:** Localization for drawing-tablet KCM (display mapping, stylus/pad actions, calibration/test).
- **Important symbols/config:** Orientation modes, screen mapping modes, pen/pad button action types, pressure curve/range, calibration flow, tester event logs.
- **Dependencies:** `kcmtablet.cpp`, QML tabs (`Display`, `Pen`, `Pad`), input backend, optional user-space driver ownership.
- **Integration role:** Full tablet device behavior customization and diagnostics.
- **Risks:** Calibration/reset messages are critical; wrong translations can degrade input accuracy.
- **Study notes:** Supports advanced mappings (dial up/down keybinds, stylus modes absolute/relative, external screen area mapping).

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_touchpad.po`
- **Purpose:** Localization for touchpad KCM.
- **Important symbols/config:** Backend errors (Wayland/X11), device enable/disable policies, click/tap/middle/right behavior, acceleration, scroll modes, natural scroll, drag options.
- **Dependencies:** Wayland (`kwin_wayland`) and X11 (`xlibbackend`) backends, device hotplug handling in `kcm.cpp`.
- **Integration role:** Per-device pointer/touch behavior control and runtime device lifecycle handling.
- **Risks:** Complex gesture/click combinations are easy to misunderstand; latency warning (`+50ms`) should remain explicit.
- **Study notes:** Strong parity with mouse KCM structure; includes game-interference warning for “disable while typing”.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen KCM (device enable + display target mapping).
- **Important symbols/config:** `Automatic` target display option, per-device enabled toggle.
- **Dependencies:** `kcmtouchscreen.cpp`, display geometry/model info.
- **Integration role:** Simple mapping layer for multi-display touchscreen routing.
- **Risks:** Target-display phrasing must be clear in multi-monitor setups.
- **Study notes:** Lightweight module focused on attachment/mapping, not gesture tuning.

## `sources/desktop/plasma-desktop/po/zh_CN/kcm_workspace.po`
- **Purpose:** Localization for workspace behavior KCM (clicking, scrolling, drag-drop, tablet mode, Plasma OSD/tooltips).
- **Important symbols/config:** Single-click mode, smooth scrolling, scrollbar track behavior, middle-click paste (restart-required), tablet mode policy, OSD/tooltips toggles.
- **Dependencies:** `kdeglobals`, KWin settings, Plasma settings KConfig groups.
- **Integration role:** Cross-cutting UX policy surface affecting many applications/widgets.
- **Risks:** Mixed scope (global/app-specific compliance caveats) can confuse users if wording is not exact.
- **Study notes:** Explicitly documents that some apps may ignore global double-click/smooth-scroll preferences.

## `sources/desktop/plasma-desktop/po/zh_CN/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM.
- **Important symbols/config:** Auto date/time (NTP), calendar/time editing, timezone tab, privileged-change limitations.
- **Dependencies:** UI `.ui` forms, backend ops for NTP/time/timezone (`main.cpp` error messages).
- **Integration role:** System time configuration frontend with privilege boundary messaging.
- **Risks:** Permission/root warning text is important for support flow.
- **Study notes:** Classic QWidget-based module (not QML-heavy) with direct system-setting operations.

## `sources/desktop/plasma-desktop/po/zh_CN/kcmmouse.po`
- **Purpose:** Localization for mouse KCM.
- **Important symbols/config:** Device enable, button swap/chording middle-click, pointer speed/acceleration, scroll speed/direction, “hold middle to scroll”, extra-button bindings dialog.
- **Dependencies:** Wayland backend and device hotplug handling, `ui/bindings.qml` for extra mouse button to keybinding mapping.
- **Integration role:** Core mouse behavior tuning and extended button remapping.
- **Risks:** Middle-button drag-scroll caveat impacts apps/games; must remain explicit.
- **Study notes:** Mirrors touchpad KCM architecture and error-handling patterns.

## `sources/desktop/plasma-desktop/po/zh_CN/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced QtQuick rendering settings KCM.
- **Important symbols/config:** Scene graph backend (Automatic/OpenGL/Software/Vulkan), render loop (Basic/Threaded), force GL core profile.
- **Dependencies:** QtQuick runtime and Plasma rendering stack.
- **Integration role:** Low-level rendering override surface for troubleshooting/performance compatibility.
- **Risks:** Module itself warns misconfiguration can break desktop; wording must remain high-signal.
- **Study notes:** Small, high-impact module intended for advanced users.

## `sources/desktop/plasma-desktop/po/zh_CN/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (`knetattach`).
- **Important symbols/config:** Protocol types (WebDAV/SSH/FTP/SMB), server/user/port/folder/protocol/encoding fields, encryption and desktop icon option.
- **Dependencies:** KIO network protocols, wizard UI (`knetattach.ui`), connection persistence.
- **Integration role:** Guided creation of remote-folder entries and immediate connect flow.
- **Risks:** Connection error text is generic; protocol-specific guidance clarity matters.
- **Study notes:** Includes “recent connection” shortcut path and dual-mode “Save & Connect” vs “Connect”.

## `sources/desktop/plasma-desktop/po/zh_CN/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector app/widget.
- **Important symbols/config:** Category taxonomy, search, recent history clear, skin tone/variant selection, copy character/description actions.
- **Dependencies:** QML pages (`CategoryPage`, `Emojier.qml`), clipboard integration.
- **Integration role:** Input utility for emoji insertion/copy in workspace.
- **Risks:** Category/skin-tone labels should remain culturally neutral and accurate.
- **Study notes:** Supports two-tone variants and passive “copied” feedback notification.

## `sources/desktop/plasma-desktop/po/zh_CN/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma SDDM login theme.
- **Important symbols/config:** Username/password placeholders, power/session actions (sleep/restart/shutdown/hibernate), virtual keyboard, login failure, keyboard/session menu buttons.
- **Dependencies:** SDDM QML theme runtime.
- **Integration role:** Login-screen UX text layer.
- **Risks:** Authentication and power action labels are critical-path; errors here are high impact.
- **Study notes:** Includes caps-lock warning and alternate “Other…” user login path.

## `sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder-view applet configuration and context actions.
- **Important symbols/config:** Config pages (Location/Icons/Filter), sorting/view mode/icon size/label width, desktop typing behavior, previews/plugins, folder context menu actions (open, trash, properties, refresh).
- **Dependencies:** Folder plugin model/view (`foldermodel.cpp`, `viewpropertiesmenu.cpp`), QML config overlays.
- **Integration role:** Main desktop icon/folder behavior customization and context-menu vocabulary.
- **Risks:** Many option pairs (show/hide/filter/sort) require high translation precision to avoid accidental data visibility changes.
- **Study notes:** Contains performance warning for overly cluttered desktop and link-target-missing notification paths.

## `sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel containment editing UI.
- **Important symbols/config:** Widget context actions (`Remove`, `Configure`, `Show Alternatives`), spacer width/flexible size, add widgets entry.
- **Dependencies:** Panel `ConfigOverlay.qml` and panel edit mode.
- **Integration role:** Text layer for in-place panel customization.
- **Risks:** Limited; mainly action-label clarity.
- **Study notes:** Focused on widget management affordances in panel edit mode.

## `sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard-layout tray applet.
- **Important symbols/config:** Display style (code/flag), “No flag available”, direct link to layouts configuration.
- **Dependencies:** Applet QML + keyboard layout KCM.
- **Integration role:** Status/quick-switch UI for active keyboard layout.
- **Risks:** Compact labels must remain short due panel space constraints.
- **Study notes:** Minimal but tightly coupled to global keyboard layout configuration.

## `sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker application launcher applet.
- **Important symbols/config:** Favorites add/remove, activity-scoped pinning, display format options, category visibility, search expansion, dark-mode preference.
- **Dependencies:** QML representations (`DashboardRepresentation`, `MenuRepresentation`), `tools.js`.
- **Integration role:** One launcher variant for app/file/place discovery and launch.
- **Risks:** “New!” badge semantics and favorites/activity actions should be unambiguous.
- **Study notes:** Supports both menu-style and dashboard-style representations with configurable behavior.

## `sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher applet.
- **Important symbols/config:** Icon/text label customization, list/grid presentation, sidebar placement, favorites/other apps layout mode, power/session buttons, search plugin config.
- **Dependencies:** Kickoff QML pages (`Header`, `Footer`, `LeaveButtons`, delegates), `tools.js`.
- **Integration role:** Primary modern launcher UX for many Plasma setups.
- **Risks:** Dense settings matrix; wrong labels can invert UI expectations (left/right sidebar, list/grid).
- **Study notes:** Includes accessibility strings and “keep open” behavior for persistent launcher state.

## `sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input-method panel applet.
- **Important symbols/config:** IM list orientation, custom font, panel icon size behavior, context actions (show/hide/config/reload/exit IM).
- **Dependencies:** Applet QML; external input method frameworks.
- **Integration role:** Bridge UI between Plasma panel and active IM engine controls.
- **Risks:** Exit/reload labels are operationally sensitive; should avoid ambiguity.
- **Study notes:** Includes placeholder for empty action menus and fallback panel label.

## `sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Show window outlines/icons, layout orientation, text display mode (number/name/none), wrap-around navigation, current-desktop selection behavior.
- **Dependencies:** Pager QML and virtual desktop/activity management integration.
- **Integration role:** Navigation and overview UI for desktops/activities.
- **Risks:** Desktop vs activity terminology must stay consistent to prevent navigation confusion.
- **Study notes:** Context menu includes add/remove virtual desktop and activity manager entry points.

## `sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for activity-manager launcher applet.
- **Important symbols/config:** Icon mode (current activity vs generic), optional activity-name title, tooltip/action to open manager.
- **Dependencies:** Activity service/state.
- **Integration role:** Compact panel entry to activity management.
- **Risks:** Low; mainly identity/tooltip clarity.
- **Study notes:** Very small surface, focused on appearance and launcher action.

## `sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for “Show Desktop / Minimize All” applet.
- **Important symbols/config:** Toggle actions (`Minimize All Windows` / `Restore Windows`), peek mode (`Peek at Desktop`), subtitles explaining behavior.
- **Dependencies:** Window management controller QML (`MinimizeAllController`, `PeekController`).
- **Integration role:** Quick workspace declutter and temporary desktop visibility control.
- **Risks:** Distinguishing persistent minimize vs temporary peek semantics is essential.
- **Study notes:** Accessibility label includes active-indicator naming for stateful applet behavior.

