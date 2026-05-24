# Research: sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-013103-7102435fa88b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/zh_TW/klipper.po`
- **Purpose:** Traditional Chinese localization for Klipper (clipboard manager), covering config dialogs, history UI, action rules, command execution prompts, QML views, and kcfg-backed settings.
- **Important symbols/config:** Extensive `msgctxt` usage (`@info`, `@action`, plural units), `klipper.kcfg` keys (history size, sync selection/clipboard, ignore images, action popup timeout), and many obsolete (`#~`) legacy strings.
- **Dependencies/integration/risk notes:** Tied to C++ (`configdialog.cpp`, `historymodel.cpp`, `klipper.cpp`) and QML delegates/pages. `POT-Creation-Date` (2026-05-22) is newer than `PO-Revision-Date` (2025-09-05), so likely untranslated/new strings drift.

### `sources/desktop/plasma-workspace/po/zh_TW/krdb.po`
- **Purpose:** Localization for `krdb` messages related to generated Plasma config text headers.
- **Important symbols/config:** Very small active catalog; mostly one generated comment block string.
- **Dependencies/integration/risk notes:** Bound to `krdb.cpp`; many prior explanatory lines are now obsolete. `PO-Revision-Date` (2020) vs POT 2025 suggests possible stale coverage.

### `sources/desktop/plasma-workspace/po/zh_TW/krunner.po`
- **Purpose:** zh_TW for KRunner app shell (CLI options, runtime UI, query field/placeholders, recent queries).
- **Important symbols/config:** CLI flags strings (`-c`, plugin listing/filtering), QML actions (`Configure`, `Pin`, `Keep Open`), translator identity fields.
- **Dependencies/integration/risk notes:** Integrates `main.cpp`, `view.cpp`, `qml/RunCommand.qml`. PO is older (2023) than POT (2026-03), so command/UI additions may be missing.

### `sources/desktop/plasma-workspace/po/zh_TW/ksecretprompter.po`
- **Purpose:** Localization for wallet unlock/create password prompt service.
- **Important symbols/config:** Focused strings for unlock/create flows and app metadata (`src/main.cpp`).
- **Dependencies/integration/risk notes:** Integrates with wallet/auth UI in `ksecretprompter.cpp`; current and recently maintained (2026 revision), low staleness risk.

### `sources/desktop/plasma-workspace/po/zh_TW/ksmserver.po`
- **Purpose:** Session manager localization for logout/session lifecycle, startup failures, and session resource exhaustion notices.
- **Important symbols/config:** Error/diagnostic strings (`No write/read access`, resource exhaustion notifications), command-line session flags, `@label`/`@info:status` contexts.
- **Dependencies/integration/risk notes:** Linked to `logout.cpp`, `main.cpp`, `server.cpp`. Header has suspicious line fragment (`"dot tw>\n"`), worth validation for PO-header cleanliness.

### `sources/desktop/plasma-workspace/po/zh_TW/libkicker.po`
- **Purpose:** Localization for launcher/menu infrastructure (favorites, recents, system actions, app entries).
- **Important symbols/config:** Models and entries (`rootmodel`, `recentusagemodel`, `systementry`), context-menu actions (`Pin`, `Forget`, `Open Containing Folder`).
- **Dependencies/integration/risk notes:** Shared library used by app launcher/task components; heavily cross-module and user-facing. Maintained recently (2026), lower drift risk.

### `sources/desktop/plasma-workspace/po/zh_TW/libkmpris.po`
- **Purpose:** zh_TW for MPRIS global media control shortcuts/category names.
- **Important symbols/config:** Shortcut titles (`Play/Pause`, seek ±5s/±30s, volume up/down), global shortcut category “Media Controller”.
- **Dependencies/integration/risk notes:** Integrates `kded/mprisservice.cpp`; small catalog but high UX visibility for shortcut settings.

### `sources/desktop/plasma-workspace/po/zh_TW/libkworkspace.po`
- **Purpose:** Localization for display/session labels from `kdisplaymanager` (TTY/X login state text).
- **Important symbols/config:** Session/location format strings (`%1: %2`, `%1 (%2)`), remote/local login descriptors.
- **Dependencies/integration/risk notes:** A low-volume foundational lib; PO last revised 2021 while POT 2025, so stale wording risk.

### `sources/desktop/plasma-workspace/po/zh_TW/libnotificationmanager.po`
- **Purpose:** Core notification backend/job progress localization (copy/move text templates, unread notification summary).
- **Important symbols/config:** Pluralized job templates in `job_p.cpp`, unread summary/action strings in `notifications.cpp`.
- **Dependencies/integration/risk notes:** Feeds notifications applet and system notifications; format/placeholder correctness is critical.

### `sources/desktop/plasma-workspace/po/zh_TW/oom_notifier.po`
- **Purpose:** Localization for out-of-memory kill notifications and restart action.
- **Important symbols/config:** Distinguishes app vs background service termination message variants; action `Restart Application`.
- **Dependencies/integration/risk notes:** Integrates `module.cpp`; revision older than POT by ~1.5 years, moderate drift risk.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Activity bar applet strings (switching activities, manager/config actions).
- **Important symbols/config:** Context menu entries and activity-switch tooltip/action labels.
- **Dependencies/integration/risk notes:** Minimal file; typo-like punctuation (`顯示活動管理員..`) worth QA.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock applet localization for appearance/general options and tooltip.
- **Important symbols/config:** Config toggles (`Show seconds hand`, `Show time zone`) and formatted tooltip string.
- **Dependencies/integration/risk notes:** PO revision 2023 vs POT 2026 suggests possible untranslated newer settings.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** App menu applet localization (search, single-button mode, cross-screen menus).
- **Important symbols/config:** Config options in `configGeneral.qml`, `MenuDelegate` usage tip.
- **Dependencies/integration/risk notes:** Recently maintained (2026); low drift risk.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Calendar applet settings localization (week numbers, compact icon behavior).
- **Important symbols/config:** `configGeneral.qml` options for icon content and calendar version.
- **Dependencies/integration/risk notes:** Very old PO revision (2019) vs POT 2026; high staleness likelihood.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Camera indicator applet strings for status and tooltip.
- **Important symbols/config:** Plural camera-in-use tooltip, detailed status states (`Active/Idle/Error/...`).
- **Dependencies/integration/risk notes:** Security/privacy-adjacent UX; concise wording important. Revision is 2023 while POT 2026.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Thin applet-level clipboard strings (title, empty state, clear/config actions).
- **Important symbols/config:** Most advanced clipboard strings moved/obsolete here (`#~`); active catalog is small.
- **Dependencies/integration/risk notes:** Depends on Klipper backend/localization completeness; old PO revision increases gap risk.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Removable device notifier/appet localization for mount/eject/repair flow.
- **Important symbols/config:** Action verbs (`Mount`, `Safely remove`, `Try to Fix`), error diagnostics, status text, list separators.
- **Dependencies/integration/risk notes:** Tied to storage access flows (`actions/*`, `messageinfo.cpp`, QML); terminology consistency and short status text are crucial.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Comprehensive digital clock localization (calendar/events, timezone switching, format options).
- **Important symbols/config:** Rich config matrices (`12/24h`, date format, text display mode, timezone model), tooltip/warning strings.
- **Dependencies/integration/risk notes:** Large UI surface; includes translator comments clarifying semantic corrections (e.g., earlier/later offsets), good study value for localization quality practices.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Icon widget localization for file operations/properties and error messages.
- **Important symbols/config:** Folder creation/copy failure messages and properties actions.
- **Dependencies/integration/risk notes:** Very old PO (2017) vs POT 2025; likely missing newer strings.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Lock/Logout applet action list localization (lock, switch user, shutdown, restart, sleep/hibernate).
- **Important symbols/config:** `data.js` action titles + descriptions; minimal config UI string set.
- **Dependencies/integration/risk notes:** High-frequency session actions; recent maintenance (2025) lowers drift risk.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Virtual keyboard manager applet localization.
- **Important symbols/config:** States (`unavailable/disabled/visible`) and behavior modes for showing virtual keyboard.
- **Dependencies/integration/risk notes:** Maps directly to input method status UI; currently maintained.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller applet strings (transport controls, repeat/shuffle, rate, tooltips).
- **Important symbols/config:** Playback actions, tooltip instructions (middle-click/scroll), player auto-selection.
- **Dependencies/integration/risk notes:** One likely translation defect: `Repeat Track` translated as `下一軌` (same as “Next Track”), should be reviewed.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Notifications applet frontend localization (actions, job details, DND scheduling, history).
- **Important symbols/config:** Extensive QML component strings, plural timers, history/clear actions, global shortcut labels.
- **Dependencies/integration/risk notes:** Tight coupling with `libnotificationmanager`; placeholder/plural accuracy directly affects operational clarity.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** System monitor applet localization for title, sensor detail labels, and open action.
- **Important symbols/config:** Minimal config sections (`Appearance`, `%1 Details`) and main sensor label format.
- **Dependencies/integration/risk notes:** Small, but old PO (2023) may miss new sensor UI strings.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** System tray applet localization for visibility policies, layout sizing/spacing, hidden-items popup, and safety warnings.
- **Important symbols/config:** Configuration enums (`Show when relevant`, `Never show`), categories, risk acknowledgements for disabling tray items.
- **Dependencies/integration/risk notes:** UX-critical configuration text; recently maintained with strong warning copy, good reference for policy-heavy localization.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_containmentactions_applauncher.po`
- **Purpose:** Containment action plugin (application launcher action) localization.
- **Important symbols/config:** `config.ui` option `Show applications by name`, plugin configuration title.
- **Dependencies/integration/risk notes:** Small and old revision (2023), potential missing strings from newer plugin revisions.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_containmentactions_contextmenu.po`
- **Purpose:** Desktop/context-menu containment actions localization.
- **Important symbols/config:** Menu entries (`Show KRunner`, `Open Terminal`, `Lock Screen`, separators/other actions labels).
- **Dependencies/integration/risk notes:** Header has malformed fragment (`dot tw>\n`), merits PO linting; functionally tied to right-click desktop actions.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_containmentactions_switchwindow.po`
- **Purpose:** Switch-window containment action plugin localization.
- **Important symbols/config:** `config.ui` display mode options (single list/submenu/current desktop), menu label `All Desktops`.
- **Dependencies/integration/risk notes:** Very old PO (2014) vs POT 2026; high stale risk.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_interactiveconsole.po`
- **Purpose:** Interactive scripting console localization for Plasma/KWin scripting modes.
- **Important symbols/config:** Toolbar actions (`Execute`, `Load`, `Use`), I/O pane labels, open/save script dialogs, runtime output.
- **Dependencies/integration/risk notes:** Developer-facing tool; wording accuracy matters for debugging workflow.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Look-and-feel package localization for logout/shutdown/restart screen messages and splash text.
- **Important symbols/config:** Countdown/updates strings, multi-user warning, firmware/bootloader transition notices, action buttons.
- **Dependencies/integration/risk notes:** High-visibility session-exit UX; recently maintained.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_runner_appstream.po`
- **Purpose:** KRunner AppStream runner strings for finding/installing non-installed components.
- **Important symbols/config:** Query description with `:q:` placeholder and `Get %1…` action text.
- **Dependencies/integration/risk notes:** Older PO vs POT implies potential missing runner hints.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_runner_baloosearch.po`
- **Purpose:** File-search runner localization (Baloo categories and actions).
- **Important symbols/config:** Media/document category labels, `Open Containing Folder`, runner title `File Search`.
- **Dependencies/integration/risk notes:** Recently revised; integrates directly with desktop index/search UX.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_runner_bookmarksrunner.po`
- **Purpose:** Bookmarks runner localization for listing/finding browser bookmarks.
- **Important symbols/config:** Trigger/list keywords (`bookmarks`) and matching description.
- **Dependencies/integration/risk notes:** Very old PO (2009); likely misses modern browser/bookmark integrations.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_runner_calculatorrunner.po`
- **Purpose:** Calculator runner localization for expression evaluation and copy result action.
- **Important symbols/config:** Supported operator description, “Approximation” qualifier.
- **Dependencies/integration/risk notes:** Stable functional set; moderate staleness due 2023 revision.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_runner_kill.po`
- **Purpose:** Process-kill runner localization (`kill` trigger, SIGTERM/SIGKILL actions, config UI).
- **Important symbols/config:** Trigger word options, sort criteria (`CPU usage`, `inverted CPU usage`), process metadata output.
- **Dependencies/integration/risk notes:** Old PO (2020) and awkward tooltip text (“It is not sure...”) indicate localization polish gap.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_runner_locations.po`
- **Purpose:** Location runner localization for local/network path and URL/email matches.
- **Important symbols/config:** Action strings (`Open`, `Launch with`, `Go to`, `Send email to`).
- **Dependencies/integration/risk notes:** Very old PO (2013), potential outdated terminology.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_runner_placesrunner.po`
- **Purpose:** Places runner localization for file-manager places listing/search.
- **Important symbols/config:** Keyword `places` and matching/listing descriptions.
- **Dependencies/integration/risk notes:** Recently updated (2026), low drift risk.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_runner_recentdocuments.po`
- **Purpose:** Recent documents runner localization.
- **Important symbols/config:** Recent-doc search description and `Open Containing Folder` action.
- **Dependencies/integration/risk notes:** PO from 2016; likely stale wording for newer file managers.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_runner_services.po`
- **Purpose:** Services/app launcher runner localization.
- **Important symbols/config:** Query description for app name/description matching; jump-list result format `%1 - %2`.
- **Dependencies/integration/risk notes:** PO old (2020), POT newer; may miss recent service-runner features.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_runner_sessions.po`
- **Purpose:** Session control runner localization (logout/shutdown/restart/lock/save/switch user).
- **Important symbols/config:** Rich trigger keyword sets in both English and Chinese; explicit command result labels.
- **Dependencies/integration/risk notes:** Strong keyword coverage aids discoverability; recently revised, good quality baseline.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_runner_shell.po`
- **Purpose:** Shell-command runner localization.
- **Important symbols/config:** Action `Run in Terminal Window`, matcher description, `Run %1`.
- **Dependencies/integration/risk notes:** Old PO (2016), likely missing newer options/security wording.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_runner_webshortcuts.po`
- **Purpose:** Web shortcuts runner localization for provider-prefixed queries and bang syntax.
- **Important symbols/config:** `Search %1 for %2`, private/incognito action labels, DuckDuckGo bang description.
- **Dependencies/integration/risk notes:** PO older (2023) than POT 2026; possible missing providers/features.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Solid-color wallpaper plugin localization.
- **Important symbols/config:** Minimal config labels (`Color`, `Select Background Color`).
- **Dependencies/integration/risk notes:** Very old PO (2015); low string volume but stale potential remains.

### `sources/desktop/plasma-workspace/po/zh_TW/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Image/slideshow wallpaper plugin + CLI tool localization.
- **Important symbols/config:** Positioning/fill modes, dynamic wallpaper switching policy, slideshow ordering/timing/folders, `plasma-apply-wallpaperimage` CLI messages.
- **Dependencies/integration/risk notes:** Broad integration (QML UI, backend, file-item action plugin, CLI). Recently maintained and includes robust error text (invalid fill mode, DBus/config failures).

### `sources/desktop/plasma-workspace/po/zh_TW/plasmashell.po`
- **Purpose:** Core plasmashell localization (desktop/panel actions, startup errors, OSD, version banners, global actions).
- **Important symbols/config:** Strings across `desktopview`, `main`, `osd`, `panelview`, `shellcorona`; includes preview banner control and OpenGL/software-render failure messaging.
- **Dependencies/integration/risk notes:** Central integration point for shell UX; translations directly affect system-wide discoverability and diagnostics.

### `sources/desktop/plasma-workspace/po/zh_TW/plasmashellprivateplugin.po`
- **Purpose:** Private shell plugin localization (calendar internals, widget explorer categories/install flows, timezone selector, session model, battery naming).
- **Important symbols/config:** Widget compatibility warnings, explorer category taxonomy, install/download flows, timezone region/location selectors.
- **Dependencies/integration/risk notes:** Cross-cuts many internal QML/C++ components; recently revised, useful reference for internal-module terminology consistency.

