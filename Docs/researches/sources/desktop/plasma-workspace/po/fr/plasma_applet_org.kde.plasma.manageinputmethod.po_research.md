# Research: sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012804-0d14bd53b302`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** French localization for the Digital Clock applet (clock, calendar, timezone UI, tooltip, clipboard formats).
- **Important symbols/config:** `msgctxt` usage is extensive (`@action:button`, tooltip labels, plural forms for hour offsets), with references across `CalendarView.qml`, `config*.qml`, `main.qml`, and plugin C++ files.
- **Dependencies:** KDE i18n/PO pipeline, QML UI files, plugin sources (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Integration role:** Drives user-facing text in panel clock, popup calendar, timezone switching, and date/time formatting options.
- **Risks:** Very large obsolete (`#~`) backlog increases maintenance noise; visible punctuation/style inconsistencies (`...` vs `…`) and some phrasing quality issues.
- **Study notes:** Good file to map feature surface of Digital Clock quickly (calendar events, multi-timezone behavior, formatting controls).

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** French strings for the Icon applet.
- **Important symbols/config:** Error messages for widget folder/file creation/copy, and actions like “Open Containing Folder”, “Properties”.
- **Dependencies:** `iconapplet.cpp`, `qml/main.qml`.
- **Integration role:** Covers file-backed desktop icon widget lifecycle and context menu labels.
- **Risks:** PO revision is old (2017) vs recent POT date, so translation freshness is likely low.
- **Study notes:** Small file; easy candidate for translation freshness audit.

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout applet actions.
- **Important symbols/config:** Action catalog in `data.js` (`Lock`, `Switch user…`, `Shut down`, `Restart`, `Log out`, `Sleep`, `Hibernate`) plus tooltips.
- **Dependencies:** QML config + `data.js` action model.
- **Integration role:** Supplies text for power/session actions in panel/app launcher contexts.
- **Risks:** Contains fuzzy/obsolete history; potential terminology drift between old/new action naming.
- **Study notes:** Good source for canonical French verbs for session/power actions.

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Strings for virtual keyboard/input-method management applet.
- **Important symbols/config:** Status lines (`unavailable`, `disabled`, `visible`) and mode toggles.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** User feedback and controls for enabling/showing virtual keyboard behavior.
- **Risks:** Minor grammar issue visible (“périphérique” plural agreement).
- **Study notes:** Compact file; feature intent is clear from status vocabulary.

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media control applet (transport, shuffle/repeat, playback rate, tooltips).
- **Important symbols/config:** `ExpandedRepresentation.qml`, `main.qml`, plural/format contexts for elapsed/remaining time.
- **Dependencies:** MPRIS/player metadata surface in QML.
- **Integration role:** Panel media controls and rich tooltip behavior.
- **Risks:** One visible malformed translation line (missing line break/spacing in paused tooltip), plus mixed typography spacing.
- **Study notes:** Contains both compact control labels and multi-line instructional tooltip strings.

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Major localization file for notifications/jobs UI.
- **Important symbols/config:** Many contextual labels for actions, job progress, Do Not Disturb durations/reasons, global shortcuts, OSD messages.
- **Dependencies:** QML components (`JobItem`, `FullRepresentation`, etc.) and C++ helpers (`filemenu.cpp`, `globalshortcuts.cpp`).
- **Integration role:** Core UX text for notification center, history, and transfer jobs.
- **Risks:** High impact file; wording/consistency issues here directly affect system UX quality.
- **Study notes:** Strong mapping source for notification architecture (jobs + alerts + DND state machine).

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Strings for System Monitor applet wrapper.
- **Important symbols/config:** Appearance/details config tabs and action to open full System Monitor.
- **Dependencies:** `package/contents/config/*.qml`, `package/contents/ui/main.qml`.
- **Integration role:** Lightweight applet shell around sensor summaries.
- **Risks:** PO revision (2023) older than POT; potential missing newer strings.
- **Study notes:** Small and stable; useful for minimal sensor-display terminology.

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for System Tray UI/configuration.
- **Important symbols/config:** Visibility modes, category groupings, icon size/spacing/direction, risk warnings for disabling tray entries.
- **Dependencies:** `qml/ConfigGeneral.qml`, tray representation QML.
- **Integration role:** Governs tray customization UX and safety messaging.
- **Risks:** Long advisory strings are sensitive to clarity; mistranslation can cause user misconfiguration.
- **Study notes:** Good reference for policy text style (`@info:usagetip`) in Plasma settings.

## `sources/desktop/plasma-workspace/po/fr/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin that launches apps.
- **Important symbols/config:** `config.ui` option “Show applications by name”, plugin config title.
- **Dependencies:** `launch.cpp`, Qt Designer UI.
- **Integration role:** Mouse/containment action behavior customization.
- **Risks:** Very old PO revision (2021) vs newer POT.
- **Study notes:** Tiny plugin-facing string surface.

## `sources/desktop/plasma-workspace/po/fr/plasma_containmentactions_contextmenu.po`
- **Purpose:** Strings for desktop containment context menu actions.
- **Important symbols/config:** Entries like KRunner, terminal, lock/logout screen, display configuration, separators/groups.
- **Dependencies:** `menu.cpp`.
- **Integration role:** Desktop right-click action catalog.
- **Risks:** Action labels must remain consistent with global shortcuts and other session UIs.
- **Study notes:** Useful for mapping containment action taxonomy.

## `sources/desktop/plasma-workspace/po/fr/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for window-switch containment action plugin.
- **Important symbols/config:** UI modes (single list / submenu per desktop / current desktop only), “All Desktops”.
- **Dependencies:** `config.ui`, `switch.cpp`.
- **Integration role:** Controls task/window list presentation from containment actions.
- **Risks:** PO is very old (2015), likely stale relative to current behavior.
- **Study notes:** Configuration text reveals the plugin’s three window grouping strategies.

## `sources/desktop/plasma-workspace/po/fr/plasma_interactiveconsole.po`
- **Purpose:** Strings for Plasma interactive scripting console.
- **Important symbols/config:** Mode switches (`Plasma`, `KWin`), execute/load/save, output/runtime reporting.
- **Dependencies:** `interactiveconsole.cpp`.
- **Integration role:** Developer/debug tooling inside Plasma ecosystem.
- **Risks:** Terminology precision matters for scripting/debug UX; relatively low volume.
- **Study notes:** Clean, linear command workflow reflected directly in strings.

## `sources/desktop/plasma-workspace/po/fr/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel logout/splash screens.
- **Important symbols/config:** Countdown plurals, update-aware shutdown/restart actions, user-session warnings, firmware/boot-loader notices.
- **Dependencies:** `contents/logout/Logout.qml`, `contents/splash/Splash.qml`.
- **Integration role:** Critical session-ending confirmation and system state messaging.
- **Risks:** High-risk if mistranslated (power actions and warnings); plural accuracy is essential.
- **Study notes:** Good file for power/session wording consistency across Plasma.

## `sources/desktop/plasma-workspace/po/fr/plasma_runner_appstream.po`
- **Purpose:** KRunner AppStream runner strings for non-installed software discovery.
- **Important symbols/config:** Query description and action `Get %1…`.
- **Dependencies:** `appstreamrunner.cpp`.
- **Integration role:** Integrates software discovery into runner results.
- **Risks:** Old PO revision suggests possible stale phrasing.
- **Study notes:** Minimal surface, function is clear from two strings.

## `sources/desktop/plasma-workspace/po/fr/plasma_runner_baloosearch.po`
- **Purpose:** KRunner file search runner localization.
- **Important symbols/config:** Category labels (Audio, Images, Videos, Documents, etc.), “Open Containing Folder”.
- **Dependencies:** `baloosearchrunner.cpp`, Baloo indexing backend.
- **Integration role:** File/content discovery in KRunner.
- **Risks:** Category wording consistency affects result filtering clarity.
- **Study notes:** Includes translator metadata placeholders already replaced.

## `sources/desktop/plasma-workspace/po/fr/plasma_runner_bookmarksrunner.po`
- **Purpose:** KRunner bookmarks runner strings.
- **Important symbols/config:** `bookmarks` keyword and description for listing/matching browser bookmarks.
- **Dependencies:** `bookmarksrunner.cpp`.
- **Integration role:** Quick-access web bookmark search in runner.
- **Risks:** Very old PO; check for modern browser integration wording.
- **Study notes:** Tiny command-description style file.

## `sources/desktop/plasma-workspace/po/fr/plasma_runner_calculatorrunner.po`
- **Purpose:** Calculator runner localization.
- **Important symbols/config:** Math expression help, clipboard action, “Approximation” qualifier.
- **Dependencies:** `calculatorrunner.cpp`.
- **Integration role:** Inline arithmetic in KRunner.
- **Risks:** Translator email field has apparent typo (`]`), indicating metadata hygiene issue.
- **Study notes:** Clear example of capability-description + action label pairing.

## `sources/desktop/plasma-workspace/po/fr/plasma_runner_kill.po`
- **Purpose:** Process termination runner localization.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word config, sorting criteria (`CPU usage`, inverted, nothing).
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Integration role:** Administrative process control via KRunner.
- **Risks:** Safety-critical wording; ambiguous tooltips could cause accidental kills.
- **Study notes:** Combines runtime actions and config UI in one PO.

## `sources/desktop/plasma-workspace/po/fr/plasma_runner_locations.po`
- **Purpose:** Location/path runner localization.
- **Important symbols/config:** Open, launch-with, go-to, send-email actions.
- **Dependencies:** `locationrunner.cpp`.
- **Integration role:** Unified handling of local paths, network locations, URLs, emails.
- **Risks:** Old translation; URI/action phrasing may lag current behavior.
- **Study notes:** Good file to understand multi-scheme runner actions.

## `sources/desktop/plasma-workspace/po/fr/plasma_runner_placesrunner.po`
- **Purpose:** Runner for file manager “Places”.
- **Important symbols/config:** trigger `places`, listing and query match descriptions.
- **Dependencies:** `placesrunner.cpp`.
- **Integration role:** KRunner integration of Dolphin/places shortcuts.
- **Risks:** Very old PO (2013).
- **Study notes:** Minimal and straightforward.

## `sources/desktop/plasma-workspace/po/fr/plasma_runner_recentdocuments.po`
- **Purpose:** Runner for recently used documents.
- **Important symbols/config:** Query description and “Open Containing Folder”.
- **Dependencies:** `recentdocuments.cpp`.
- **Integration role:** Fast retrieval of recent files in KRunner.
- **Risks:** Old translation may miss current terminology standards.
- **Study notes:** Small file with stable semantics.

## `sources/desktop/plasma-workspace/po/fr/plasma_runner_services.po`
- **Purpose:** Application/service runner localization.
- **Important symbols/config:** Jump-list result formatting `%1 - %2`, app/name description matching.
- **Dependencies:** `servicerunner.cpp`.
- **Integration role:** Primary launcher search behavior in KRunner.
- **Risks:** Old PO (2020) compared to newer POT.
- **Study notes:** Core query description is key for understanding runner scope.

## `sources/desktop/plasma-workspace/po/fr/plasma_runner_sessions.po`
- **Purpose:** Session-control runner localization.
- **Important symbols/config:** Keyword sets for logout/shutdown/restart/lock/save/switch; command labels.
- **Dependencies:** `sessionrunner.cpp`.
- **Integration role:** System/session management through typed KRunner commands.
- **Risks:** Keyword quality directly affects discoverability and false positives in search.
- **Study notes:** Strong example of command-keyword i18n strategy (semicolon-separated synonyms).

## `sources/desktop/plasma-workspace/po/fr/plasma_runner_shell.po`
- **Purpose:** Shell command runner localization.
- **Important symbols/config:** “Run in Terminal Window”, generic command matching/execute strings.
- **Dependencies:** `shellrunner.cpp`.
- **Integration role:** Exposes shell command execution in KRunner.
- **Risks:** Old PO; phrasing must remain clear to avoid unsafe command assumptions.
- **Study notes:** Obsolete block documents historical “run as user/priority” UI no longer active.

## `sources/desktop/plasma-workspace/po/fr/plasma_runner_webshortcuts.po`
- **Purpose:** Web shortcut runner (search providers and bangs).
- **Important symbols/config:** `Search %1 for %2`, DuckDuckGo bang syntax, private/incognito action.
- **Dependencies:** `webshortcutrunner.cpp`.
- **Integration role:** Search-web workflow from KRunner with provider shortcuts.
- **Risks:** PO revision is old relative to POT; browser mode labels may need consistency pass.
- **Study notes:** Captures both provider-specific and privacy-mode variants.

## `sources/desktop/plasma-workspace/po/fr/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Solid-color wallpaper plugin strings.
- **Important symbols/config:** Color picker label and dialog text.
- **Dependencies:** `contents/ui/config.qml`.
- **Integration role:** Minimal wallpaper backend configuration UI.
- **Risks:** Low; tiny file.
- **Study notes:** Baseline example for simple wallpaper plugin localization.

## `sources/desktop/plasma-workspace/po/fr/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization surface for image/slideshow wallpaper management and CLI/application helpers.
- **Important symbols/config:** Fill modes, dynamic wallpaper switching modes, slideshow ordering/timing, add/remove/open actions, `plasma-apply-wallpaperimage` diagnostics, file-item “Set as Wallpaper” submenu.
- **Dependencies:** QML UI (`imagepackage`, `slideshowpackage`), C++ helper tools/plugins.
- **Integration role:** End-to-end wallpaper UX across settings, file manager integration, and command-line application.
- **Risks:** High complexity; many user-facing diagnostics and option labels can drift or become inconsistent.
- **Study notes:** Best single file for understanding Plasma wallpaper feature breadth and entry points.

## `sources/desktop/plasma-workspace/po/fr/plasmashell.po`
- **Purpose:** Core plasmashell localization (desktop/panel shell, startup errors, OSD states, preview banners, actions).
- **Important symbols/config:** Version banner strings, crash/OpenGL failure messages, panel config toggles, OSD labels (audio/network/touchpad/power profile), shell actions.
- **Dependencies:** Core C++ components (`desktopview.cpp`, `osd.cpp`, `shellcorona.cpp`, `main.cpp`, etc.) and QML OSD.
- **Integration role:** Critical text layer for shell runtime, diagnostics, and global actions.
- **Risks:** Very high impact; wording errors can confuse recovery/debug scenarios.
- **Study notes:** Includes both UX strings and operational failure messaging, useful for reliability-focused reviews.

## `sources/desktop/plasma-workspace/po/fr/plasmashellprivateplugin.po`
- **Purpose:** Localization for shared/private plasmashell plugin components (calendar widgets, widget explorer, timezone selector, session settings).
- **Important symbols/config:** Calendar section headers, widget categories/filters, compatibility warnings for widgets vs Plasma versions, timezone selector labels.
- **Dependencies:** Mixed C++/QML modules under shell private plugin.
- **Integration role:** Provides reusable text for many internal shell UI components.
- **Risks:** Broad cross-component reach; inconsistency here propagates widely.
- **Study notes:** Useful map of internal reusable UI primitives and taxonomy (widget categories).

## `sources/desktop/plasma-workspace/po/fr/plasmawindowed.po`
- **Purpose:** Strings for `plasmawindowed` utility (run plasmoids in standalone windows).
- **Important symbols/config:** CLI option descriptions (debugger, keep-alive in tray, shell plugin, applet args), window close label.
- **Dependencies:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Integration role:** Developer/power-user tool for testing or using plasmoids outside desktop containment.
- **Risks:** PO revision older than POT.
- **Study notes:** Good quick reference for `plasmawindowed` command semantics.

## `sources/desktop/plasma-workspace/po/fr/session-shortcuts-kded.po`
- **Purpose:** Session-management shortcut action strings in KDED module.
- **Important symbols/config:** Actions for logout/shutdown/reboot with and without confirmation.
- **Dependencies:** `main.cpp` (kded module).
- **Integration role:** Global shortcut labels exposed in settings/shortcut systems.
- **Risks:** Low functional risk, but action clarity is important for destructive operations.
- **Study notes:** Concise canonical naming for session shortcut actions.

## `sources/desktop/plasma-workspace/po/fr/soliduiserver.po`
- **Purpose:** Device access prompt localization for Solid UI server.
- **Important symbols/config:** Password-required message for device/resource `%1`.
- **Dependencies:** `soliduiserver.cpp`.
- **Integration role:** Runtime authentication prompt for accessing protected devices/resources.
- **Risks:** Old PO and security-sensitive wording; clarity is essential.
- **Study notes:** Very small but security-adjacent UI text surface.

