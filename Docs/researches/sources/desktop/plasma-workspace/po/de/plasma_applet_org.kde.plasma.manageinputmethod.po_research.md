# Research: sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012753-a88165f4eba8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** German localization for the Digital Clock applet UI (clock, calendar, timezone switcher, tooltip, clipboard formats).
- **Important symbols/config:** Strings tied to `CalendarView.qml`, `configAppearance.qml`, `configCalendar.qml`, `configTimeZones.qml`, `main.qml`, and plugin C++ (`clipboardmenu.cpp`, `timezonemodel.cpp`); extensive use of `msgctxt`, plurals, and ellipsis-style actions.
- **Dependencies:** QML applet UI, calendar/event providers, timezone model/backend, clipboard menu plugin.
- **Integration role:** User-facing text for panel clock popup/config and timezone workflows, including no-timezone warning states.
- **Risks:** Very large obsolete (`#~`) history (old timezone/country catalogs) can obscure active strings during maintenance; punctuation/spacing consistency (NBSP + ellipsis) is easy to regress.
- **Study notes:** Active catalog is modernized and compact; historical removed strings document major UX evolution from legacy timezone pickers.

### `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** German strings for the Icon applet (file/folder icon widget behavior).
- **Important symbols/config:** Error messages in `iconapplet.cpp` for folder creation and desktop-file copy; actions like “Open Containing Folder” and “Properties”.
- **Dependencies:** Applet filesystem operations and QML action surface (`qml/main.qml`).
- **Integration role:** Localized diagnostics and context-menu actions when icon widgets are created/managed.
- **Risks:** `PO-Revision-Date` is old (2017) vs recent POT; potential drift if new msgids were added later.
- **Study notes:** Small catalog; good candidate for quick freshness audit against current source extraction.

### `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** German localization for lock/logout applet actions and configuration.
- **Important symbols/config:** Action labels/descriptions in `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate), availability state, and config tab title.
- **Dependencies:** Session/power-management capabilities and applet action model.
- **Integration role:** Supplies labels/tooltips shown in panel/menu entry points for session control.
- **Risks:** Includes fuzzy obsolete history; old wording variants (“Shutdown…”, etc.) may reappear during merges.
- **Study notes:** Active strings are concise and modern; keeps explicit suspend-to-RAM/disk wording.

### `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** German localization for virtual keyboard / input method tray applet.
- **Important symbols/config:** Status states (`unavailable`, `disabled`, `visible`) and behavior toggles (“show on non-mouse input”, “show with all input devices”).
- **Dependencies:** Input-method subsystem and System Settings module entrypoint.
- **Integration role:** User control surface for virtual keyboard visibility policy.
- **Risks:** Terminology consistency around “virtual keyboard” states is important for accessibility/support docs.
- **Study notes:** Recently updated (2026), low staleness risk.

### `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** German localization for media controller applet (compact + expanded controls).
- **Important symbols/config:** Playback controls, shuffle/repeat, playback rate labels, elapsed/remaining time formatting, contextual tooltips for middle-click/scroll behavior.
- **Dependencies:** Media player MPRIS-like backend and QML views (`ExpandedRepresentation.qml`, `main.qml`).
- **Integration role:** Primary UI text for controlling and identifying active media sessions.
- **Risks:** Action/context ambiguity (“Pause” vs “Play”) depends on runtime state; translation must preserve toggle clarity.
- **Study notes:** Includes normalized short forms (`%1x`, `-%1`) and no-media fallback strings.

### `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** German localization for notifications plasmoid (alerts, job tracking, DND controls, shortcuts).
- **Important symbols/config:** Rich QML/C++ coverage (`FullRepresentation`, `JobItem`, `SpeedChart`, `globalshortcuts.cpp`, `filemenu.cpp`), plural-heavy progress/time strings, DND presets and reasons.
- **Dependencies:** Notification service, file/job backends, global shortcuts, app actions.
- **Integration role:** Core text layer for notification center, transfer progress UI, and OSD-style status toggles.
- **Risks:** High plural/context density increases regression risk; semantic precision required for operational actions (“Cancel”, “Clear All”, “Close Group”).
- **Study notes:** Recently revised (2026); includes fallback text when external vendor provides notifications.

### `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** German localization for System Monitor widget shell strings.
- **Important symbols/config:** Config tabs (“Appearance”, sensor details) and action “Open System Monitor…”.
- **Dependencies:** Sensor model and linked System Monitor app.
- **Integration role:** Minimal UI bridge text between widget summary and full monitor app.
- **Risks:** Small catalog, but placeholder formatting (`%1: %2`) must remain exact.
- **Study notes:** Straightforward; low maintenance surface.

### `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** German localization for System Tray applet and configuration UI.
- **Important symbols/config:** Visibility modes, category labels, icon size/spacing/direction controls, warnings about disabling tray icons/clipboard/notifications.
- **Dependencies:** Tray host model, individual status notifier items, touch mode behavior, expanded popup UI.
- **Integration role:** Controls discoverability and safety messaging for tray entry management.
- **Risks:** KUIT-formatted warnings (`<application>`, `<nl/>`) must stay structurally valid; mistranslation here can cause user misconfiguration.
- **Study notes:** Recent translations; strong emphasis on risk disclaimers indicates sensitive UX area.

### `sources/desktop/plasma-workspace/po/de/plasma_containmentactions_applauncher.po`
- **Purpose:** German localization for containment action plugin tied to app launcher behavior.
- **Important symbols/config:** Config checkbox “Show applications by name”, plugin configuration title.
- **Dependencies:** Containment action plugin framework and config UI (`config.ui`, `launch.cpp`).
- **Integration role:** Contextual desktop/panel action customization text.
- **Risks:** Old PO revision (2021) vs newer POT suggests possible missed additions.
- **Study notes:** Very small file; easy to re-sync.

### `sources/desktop/plasma-workspace/po/de/plasma_containmentactions_contextmenu.po`
- **Purpose:** German strings for desktop/context menu containment actions.
- **Important symbols/config:** Actions like KRunner, terminal, lock screen, logout screen, display config; plugin config labels and special placeholders (`[Separator]`, `[Other Actions]`).
- **Dependencies:** Containment context menu assembly and system actions.
- **Integration role:** Localizes right-click desktop action menus.
- **Risks:** Placeholder-like labels should not be “beautified” accidentally; they have structural meaning in config lists.
- **Study notes:** Contains historical renamed actions in obsolete block.

### `sources/desktop/plasma-workspace/po/de/plasma_containmentactions_switchwindow.po`
- **Purpose:** German localization for window-switch containment action plugin.
- **Important symbols/config:** Config radio options for window listing scope; runtime labels “Windows”, “All Desktops”.
- **Dependencies:** Window/task model and virtual desktop metadata.
- **Integration role:** Defines how window lists are presented from containment-triggered action.
- **Risks:** Very old translation revision (2014) with modern POT date.
- **Study notes:** Confirm terminology alignment with current virtual desktop naming conventions.

### `sources/desktop/plasma-workspace/po/de/plasma_interactiveconsole.po`
- **Purpose:** German localization for Plasma interactive scripting console.
- **Important symbols/config:** Toolbar mode switches (Plasma/KWin), script load/save/open/use, execute, output, runtime reporting.
- **Dependencies:** Scripting engine bridge for Plasma/KWin and file dialogs.
- **Integration role:** Developer/advanced-user tooling text layer.
- **Risks:** Execution-related messages should remain unambiguous; errors include HTML tags (`<b>%1</b>`).
- **Study notes:** Compact but technical; good candidate for terminological consistency with other dev tools.

### `sources/desktop/plasma-workspace/po/de/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** German localization for look-and-feel package UI, especially logout/restart/shutdown screen and splash text.
- **Important symbols/config:** Countdown plural forms, update+power combined actions, firmware/bootloader routing notices, session safety warnings.
- **Dependencies:** Logout QML workflow, power/session backend, update integration.
- **Integration role:** Critical system transition dialogs and first-boot/splash branding text.
- **Risks:** High-impact wording; mistakes can mislead users during shutdown/restart/update operations.
- **Study notes:** Recently updated; includes concise “Keep short” action variants.

### `sources/desktop/plasma-workspace/po/de/plasma_runner_appstream.po`
- **Purpose:** German localization for AppStream KRunner plugin (discover non-installed components).
- **Important symbols/config:** Runner description with `:q:` query placeholder; action “Get %1…”.
- **Dependencies:** KRunner and AppStream/package discovery pipeline.
- **Integration role:** Bridges search query to software acquisition flow.
- **Risks:** Description text currently reads awkwardly in German (“passen auf”); may need stylistic cleanup.
- **Study notes:** Small and functionally clear.

### `sources/desktop/plasma-workspace/po/de/plasma_runner_baloosearch.po`
- **Purpose:** German localization for Baloo file-search runner.
- **Important symbols/config:** Category names (Audio, Images, Documents, etc.) and action “Open Containing Folder”.
- **Dependencies:** Baloo index/search backend and KRunner results model.
- **Integration role:** User-facing labels for indexed content search scopes.
- **Risks:** Category naming must match user expectations and other KDE file UIs.
- **Study notes:** Recently revised (2026); translator identity placeholders replaced by team contact.

### `sources/desktop/plasma-workspace/po/de/plasma_runner_bookmarksrunner.po`
- **Purpose:** German localization for browser bookmarks runner.
- **Important symbols/config:** Query description, keyword trigger “bookmarks”, “List all web browser bookmarks”.
- **Dependencies:** Bookmark providers (browser/konqueror integration).
- **Integration role:** Enables bookmark discovery/launch via KRunner.
- **Risks:** Very old PO revision (2009); likely stale phrasing and missing newer terminology patterns.
- **Study notes:** Tiny file; low effort to modernize.

### `sources/desktop/plasma-workspace/po/de/plasma_runner_calculatorrunner.po`
- **Purpose:** German localization for calculator runner.
- **Important symbols/config:** Calculation description with supported operators, clipboard action, approximation flag.
- **Dependencies:** KRunner parsing/evaluation engine.
- **Integration role:** On-the-fly math evaluation and quick copy result workflow.
- **Risks:** Operator list punctuation/spacing accuracy matters for trust and usability.
- **Study notes:** Active strings are stable and concise.

### `sources/desktop/plasma-workspace/po/de/plasma_runner_kill.po`
- **Purpose:** German localization for process termination runner and its config UI.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger-word behavior, sort mode labels (`CPU usage`, inverted, none), config group titles.
- **Dependencies:** Process listing/control backend and KRunner trigger parsing.
- **Integration role:** Provides safe/explicit wording for destructive process-control actions.
- **Risks:** Contains awkward tooltip translation (“not sure this will take effect”); could reduce user confidence.
- **Study notes:** Good target for UX polish in admin-oriented text.

### `sources/desktop/plasma-workspace/po/de/plasma_runner_locations.po`
- **Purpose:** German localization for location/URL/path runner.
- **Important symbols/config:** Match description for local/network/internet paths; actions open/launch/go/send email.
- **Dependencies:** URL parsing, file handling, app launching, mailto handling.
- **Integration role:** Converts typed locations into actionable destinations.
- **Risks:** Old translation (2013); style/quotes may differ from current KDE conventions.
- **Study notes:** Functional mapping is clear from action verbs.

### `sources/desktop/plasma-workspace/po/de/plasma_runner_placesrunner.po`
- **Purpose:** German localization for “Places” runner (file manager locations).
- **Important symbols/config:** Trigger keyword `places`/`orte`, list and query descriptions.
- **Dependencies:** KIO/KFile places model.
- **Integration role:** Quick access to saved file manager locations via KRunner.
- **Risks:** Old revision (2016); ensure trigger keyword still appropriate/usability-tested.
- **Study notes:** Minimal file; terminology consistency with Dolphin “Orte” matters.

### `sources/desktop/plasma-workspace/po/de/plasma_runner_recentdocuments.po`
- **Purpose:** German localization for recent documents runner.
- **Important symbols/config:** Search description for recently used docs and action “Open Containing Folder”.
- **Dependencies:** Recent documents store/history provider.
- **Integration role:** KRunner access to recency-based document navigation.
- **Risks:** Old translation date; verify wording still aligns with current privacy/history settings language.
- **Study notes:** Compact and stable.

### `sources/desktop/plasma-workspace/po/de/plasma_runner_services.po`
- **Purpose:** German localization for application/service runner.
- **Important symbols/config:** App search description (name/description matching), jump-list result format `%1 - %2`.
- **Dependencies:** Service metadata index, app launcher integration.
- **Integration role:** Main app discovery path in KRunner.
- **Risks:** Old PO revision (2020) vs newer POT; check for unlocalized new strings.
- **Study notes:** Result formatting string is integration-critical for action+app clarity.

### `sources/desktop/plasma-workspace/po/de/plasma_runner_sessions.po`
- **Purpose:** German localization for session-control runner commands.
- **Important symbols/config:** Command keyword lists (logout/shutdown/restart/lock/save/switch user), command descriptions, result labels.
- **Dependencies:** Session manager and power actions exposed through KRunner.
- **Integration role:** Natural-language command surface for session lifecycle tasks.
- **Risks:** Keyword coverage is language-critical; mistranslations reduce discoverability.
- **Study notes:** Recently maintained (2025), with explicit command intent contexts.

### `sources/desktop/plasma-workspace/po/de/plasma_runner_shell.po`
- **Purpose:** German localization for shell-command runner.
- **Important symbols/config:** Runner description for shell syntax matching, “Run in Terminal Window”, “Run %1”.
- **Dependencies:** Command discovery/execution and terminal integration.
- **Integration role:** Direct command execution path from KRunner.
- **Risks:** Old translation (2016); archived config strings hint legacy privilege/priority UI no longer active.
- **Study notes:** Active surface is intentionally small and high-impact.

### `sources/desktop/plasma-workspace/po/de/plasma_runner_webshortcuts.po`
- **Purpose:** German localization for web shortcut runner (including DuckDuckGo bangs).
- **Important symbols/config:** “Search %1 for %2”, provider description, private/incognito window actions.
- **Dependencies:** Web shortcut provider registry and browser integration.
- **Integration role:** Fast web search dispatch with explicit provider/action text.
- **Risks:** Old revision (2023) vs 2026 POT; browser-mode wording (“private” vs “incognito”) must stay accurate per backend.
- **Study notes:** Good example of context-dependent action labels with same source location.

### `sources/desktop/plasma-workspace/po/de/plasma_wallpaper_org.kde.color.po`
- **Purpose:** German localization for solid-color wallpaper plugin.
- **Important symbols/config:** Only color selector labels (“Color:”, “Select Background Color”).
- **Dependencies:** Wallpaper plugin config QML.
- **Integration role:** Minimal settings UI text.
- **Risks:** Very old revision (2014), though tiny surface likely unchanged.
- **Study notes:** Low maintenance overhead.

### `sources/desktop/plasma-workspace/po/de/plasma_wallpaper_org.kde.image.po`
- **Purpose:** German localization for image/slideshow wallpaper plugin plus CLI/file-action integration.
- **Important symbols/config:** Positioning/fill modes, dynamic wallpaper switching policy, slideshow ordering/timing/folder management, CLI messages in `plasma-apply-wallpaperimage.cpp`, file-item action “Set as Wallpaper”.
- **Dependencies:** Wallpaper backend, QML config UIs, DBus/apply tool, lockscreen config handling, file manager context actions.
- **Integration role:** End-to-end wallpaper UX from GUI settings, file menu actions, and command-line automation.
- **Risks:** Large and multi-surface; formatting placeholders and technical error text (quotes, `%1`, `<nl/>`) are regression-prone.
- **Study notes:** Includes robust error messaging for invalid fill mode, missing files, and problematic filename quoting.

### `sources/desktop/plasma-workspace/po/de/plasmashell.po`
- **Purpose:** German localization for Plasma shell core (startup, desktop/panel actions, OSD, crash/start diagnostics).
- **Important symbols/config:** Version banner strings, edit mode actions, command-line option help, OSD state labels (audio/network/power/touchpad), panel warnings, desktop/action shortcuts.
- **Dependencies:** Core shell C++ (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `shellcorona.cpp`, `panelview.cpp`) and QML OSD components.
- **Integration role:** System-wide text backbone for shell-level interactions and status surfaces.
- **Risks:** High-impact operational messages; any mistranslation affects fundamental UX and troubleshooting.
- **Study notes:** Contains both stable product strings and preview/build-label variants (Dev/Beta/RC paths).

### `sources/desktop/plasma-workspace/po/de/plasmashellprivateplugin.po`
- **Purpose:** German localization for plasmashell private support plugin components (calendar, widget explorer, sessions, timezone selector, compatibility warnings).
- **Important symbols/config:** Calendar section headers, month navigation, widget categories/filters/install flows, widget compatibility error texts, timezone selector labels/zoom controls.
- **Dependencies:** Shell private QML/C++ modules, widget package manager, session model, timezone selector UI.
- **Integration role:** Supplies shared internal UI text reused by multiple shell and applet experiences.
- **Risks:** Broad scope and mixed domains; category names and compatibility warnings must remain precise.
- **Study notes:** Recently updated; good coverage of accessibility-like helper text (grid description, selector labels).

### `sources/desktop/plasma-workspace/po/de/plasmawindowed.po`
- **Purpose:** German localization for `plasmawindowed` executable (running plasmoids in windows).
- **Important symbols/config:** CLI options for debugger, shell plugin, stay-alive behavior, applet/argument parameters, close action label.
- **Dependencies:** Plasma windowed corona/view runtime.
- **Integration role:** Developer/testing and niche user workflow for standalone plasmoid hosting.
- **Risks:** Old PO revision (2024) with 2026 POT may hide missing updates.
- **Study notes:** Short but technical; should stay aligned with actual CLI behavior text.

### `sources/desktop/plasma-workspace/po/de/session-shortcuts-kded.po`
- **Purpose:** German localization for session management global shortcut daemon module.
- **Important symbols/config:** Actions for logout/shutdown/reboot with and without confirmation, plus “Show Logout Screen”.
- **Dependencies:** KDED module exposing global actions to session manager.
- **Integration role:** Names shown in shortcut settings and action invocations.
- **Risks:** Clarity between confirmed vs unconfirmed destructive actions is critical.
- **Study notes:** Compact and function-focused.

### `sources/desktop/plasma-workspace/po/de/soliduiserver.po`
- **Purpose:** German localization for Solid UI server device-auth prompt.
- **Important symbols/config:** Password-required prompt for accessing device/resource `%1`.
- **Dependencies:** Solid hardware/device access notification path.
- **Integration role:** Security prompt text when removable/network resources require authentication.
- **Risks:** Very old translation; security prompt tone/clarity should be reviewed for modern UX expectations.
- **Study notes:** Active catalog currently minimal; most older autorun/autoopen prompts are obsolete.

