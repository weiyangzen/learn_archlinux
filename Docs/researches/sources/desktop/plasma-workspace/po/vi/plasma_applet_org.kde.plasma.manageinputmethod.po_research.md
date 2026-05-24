# Research: sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-013096-bfa3d0b23739`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/vi/klipper.po`
- **Purpose:** Vietnamese localization for Klipper (clipboard manager) UI, config dialogs, QML views, actions, and history flows.
- **Important symbols/config:** Covers `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.kcfg`, and multiple `declarative/qml/*` entries; includes plural/context strings (`%v entries`, seconds, tooltips).
- **Dependencies/integration:** Bridges C++ + QML + KConfig (`klipper.kcfg`) text surfaces in clipboard/history/action-menu UX.
- **Risks:** Many `fuzzy` and empty `msgstr` entries indicate untranslated or stale strings; `PO-Revision-Date` (2022) is older than `POT-Creation-Date` (2026), so drift is likely.
- **Study notes:** Large `#~` obsolete block is useful for feature-history tracking (removed/renamed UI text).

### `sources/desktop/plasma-workspace/po/vi/krdb.po`
- **Purpose:** Minimal Vietnamese localization for `krdb` (root X resource/config generation path).
- **Important symbols/config:** Single visible string from `krdb.cpp:262` for generated header comment.
- **Dependencies/integration:** Used when Plasma writes generated resource text.
- **Risks:** Tiny file, but old revision date (2020) vs newer POT (2025) suggests possible missing newer strings.
- **Study notes:** Acts more like metadata/branding translation than interactive UI coverage.

### `sources/desktop/plasma-workspace/po/vi/krunner.po`
- **Purpose:** Vietnamese localization for KRunner app CLI + QML interface.
- **Important symbols/config:** Includes command-line options (`--clipboard`, plugin filter/listing), placeholders/search prompts, configure/pin/recent-queries UI.
- **Dependencies/integration:** Ties `main.cpp` option descriptions to `qml/RunCommand.qml` runtime UI.
- **Risks:** Several untranslated entries (`Show only results...`, plugin listing header, etc.); 2022 revision predates 2026 POT.
- **Study notes:** Good file to inspect for plugin-discovery UX terminology consistency across Plasma.

### `sources/desktop/plasma-workspace/po/vi/ksmserver.po`
- **Purpose:** Localization for session manager (`ksmserver`) startup/logout/session-control messaging.
- **Important symbols/config:** Access/installation errors in `main.cpp`, logout status, session resource exhaustion notifications in `server.cpp`.
- **Dependencies/integration:** Core system/session lifecycle, user-visible failures, and restoration warnings.
- **Risks:** Translator placeholders (`Your names/emails`) and several empty strings; critical messages may fallback to English.
- **Study notes:** Obsolete strings show historical home-directory and old shutdown wording paths.

### `sources/desktop/plasma-workspace/po/vi/libkicker.po`
- **Purpose:** Localization for launcher/menu models (`libkicker`): apps, favorites, recents, system actions.
- **Important symbols/config:** `actionlist.cpp`, `rootmodel.cpp`, `recentusagemodel.cpp`, `systementry.cpp` labels and actions (pin, hide, forget, power/session).
- **Dependencies/integration:** Feeds app launcher/task-related menu UIs and categorization.
- **Risks:** Some fuzzy/untranslated entries (`Places`, `Folders`, recent places variants) may cause mixed-language UX.
- **Study notes:** Useful for mapping data-model category naming conventions in launcher surfaces.

### `sources/desktop/plasma-workspace/po/vi/libkworkspace.po`
- **Purpose:** Localization for display/session labeling helpers in `libkworkspace`.
- **Important symbols/config:** Session location/user strings (`TTY login`, remote X login, `%1 (%2)` formatting).
- **Dependencies/integration:** Used by session-switch/login/session-display components.
- **Risks:** Small coverage; formatting placeholders must remain accurate to avoid malformed session labels.
- **Study notes:** Terminology should stay aligned with login/lockscreen modules.

### `sources/desktop/plasma-workspace/po/vi/libnotificationmanager.po`
- **Purpose:** Localization for notification/job backend library text.
- **Important symbols/config:** Job progress plural strings in `job_p.cpp`, unread-notification summary text in `notifications.cpp`.
- **Dependencies/integration:** Shared by notifications plasmoid and job progress displays.
- **Risks:** Untranslated new notification summary/action strings; high user visibility.
- **Study notes:** Check plural consistency for Vietnamese (`nplurals=1`) in progress messages.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Localization for Activity Bar widget.
- **Important symbols/config:** Activity switching action, context menu (`Show Activity Manager`, configure activities).
- **Dependencies/integration:** QML applet menu/action surface.
- **Risks:** Untranslated `Show Activity Manager`.
- **Study notes:** Very small file; quick win for translation completeness.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock applet settings and tooltip.
- **Important symbols/config:** Appearance/general toggles (`Show seconds hand`, `Show time zone`), tooltip time/date string.
- **Dependencies/integration:** `qml/config*` and `qml/main.qml`.
- **Risks:** Low; file appears mostly translated.
- **Study notes:** Keep terms synchronized with digital clock equivalents.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for application menu applet.
- **Important symbols/config:** Search labels, appearance toggles (single button/full menu/per-screen behavior), usage tip.
- **Dependencies/integration:** `appmenumodel.cpp` + applet QML.
- **Risks:** Untranslated “Show menus for apps on different screens”.
- **Study notes:** Wording impacts discoverability for multi-monitor behavior.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for compact Calendar applet configuration.
- **Important symbols/config:** Week numbers, calendar version, compact icon content options.
- **Dependencies/integration:** QML config pages for calendar plasmoid.
- **Risks:** Revision is old (2020), so likely missing newer strings beyond shown subset.
- **Study notes:** Check consistency with digital clock calendar settings.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Localization for clipboard applet shell UI.
- **Important symbols/config:** Main labels (`Clipboard Contents`, empty state), clear history, configure action.
- **Dependencies/integration:** Applet-facing subset of broader Klipper functionality.
- **Risks:** Newer features moved to obsolete (`#~`) entries; active strings may lag upstream behavior.
- **Study notes:** Compare against `klipper.po` to detect split ownership of strings.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable-device notifier and related actions/errors.
- **Important symbols/config:** Mount/eject/repair/check operations, authorization failures, busy-device diagnostics, device status messages.
- **Dependencies/integration:** C++ actions + QML device list/status UI.
- **Risks:** Many untranslated/fuzzy safety-critical device messages; could degrade troubleshooting UX.
- **Study notes:** Prioritize error/action strings (`repair`, `authorization`, `busy`) for completeness.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Localization for Digital Clock applet, calendar popup, timezone management, formatting controls.
- **Important symbols/config:** Extensive `configAppearance/configCalendar/configTimeZones` options, tooltip/date-time offsets, clipboard export labels.
- **Dependencies/integration:** Heavy QML config + plugin text (timezone model, clipboard menu).
- **Risks:** Many fuzzy/untranslated newer UI labels; high-frequency user surface.
- **Study notes:** This file is a key locale-quality hotspot due to breadth and complexity.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for Icon applet file/folder interaction and error reporting.
- **Important symbols/config:** Creation/copy failures for icon widget files, properties, open-containing-folder.
- **Dependencies/integration:** `iconapplet.cpp` + applet QML.
- **Risks:** Error messages are user-facing and should remain precise; file mostly translated.
- **Study notes:** Useful for filesystem operation terminology consistency.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout widget actions.
- **Important symbols/config:** Action labels/descriptions in `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate).
- **Dependencies/integration:** Panel widget quick actions for session/power control.
- **Risks:** Some fuzzy/untranslated strings (`Unavailable`, `Log out`, tooltip text) in critical controls.
- **Study notes:** Ensure wording aligns with session runner and look-and-feel logout screen.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Localization for virtual keyboard/input method management applet.
- **Important symbols/config:** State labels (unavailable/disabled/visible), visibility policy actions, configure KCM entry.
- **Dependencies/integration:** QML applet integrating with virtual keyboard backend/state.
- **Risks:** Fuzzy new option labels may confuse policy modes.
- **Study notes:** Terminology should match on-screen keyboard OSD text in `plasmashell.po`.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media controller applet UI.
- **Important symbols/config:** Transport controls, playback-rate labels/menu entries, shuffle/repeat, tooltip usage hints.
- **Dependencies/integration:** QML playback UI bound to MPRIS/player metadata.
- **Risks:** New playback-rate strings partly untranslated/fuzzy.
- **Study notes:** Keep button/action terms consistent with lockscreen/media controls in look-and-feel.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for Notifications plasmoid (history, jobs, DND, actions).
- **Important symbols/config:** Rich component set (`JobDetails`, `HeadingButtons`, `FullRepresentation`, context menus, global shortcuts).
- **Dependencies/integration:** Frontend over notification/job backend (`libnotificationmanager`).
- **Risks:** Several fuzzy/untranslated newer labels (`Speed`, `Average Speed`, active notifications, clear-history shortcut text).
- **Study notes:** Critical UX module; verify consistency with backend strings and DND policy wording.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Localization for System Monitor applet wrapper/config.
- **Important symbols/config:** Appearance/details labels, sensor value format, open full system monitor action.
- **Dependencies/integration:** Applet UI to systemmonitor components.
- **Risks:** One key string appears untranslated (`%1: %2` context entry).
- **Study notes:** Small file; low-effort cleanup opportunity.

### `sources/desktop/plasma-workspace/po/vi/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for System Tray applet behavior/configuration.
- **Important symbols/config:** Visibility modes, icon sizing/spacing/direction, risk warnings for disabling tray entries (clipboard/notifications), expanded popup labels.
- **Dependencies/integration:** QML config UI controlling tray entry policy and layout behavior.
- **Risks:** Many new advisory strings untranslated; these are important for preventing misconfiguration.
- **Study notes:** High-value file for usability because warnings explain potentially destructive settings.

### `sources/desktop/plasma-workspace/po/vi/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for desktop containment action plugin (application launcher trigger behavior).
- **Important symbols/config:** Config option “Show applications by name”; plugin config title.
- **Dependencies/integration:** Context/click actions on containments.
- **Risks:** Minimal; low string count.
- **Study notes:** Verify term “plugin” translation style against other containment action files.

### `sources/desktop/plasma-workspace/po/vi/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for containment context menu plugin.
- **Important symbols/config:** Menu entries for KRunner, terminal, lock screen, logout screen, display config, separators/action groups.
- **Dependencies/integration:** Desktop/panel right-click contextual actions.
- **Risks:** Some fuzzy/new entries (`Show Logout Screen`, `Display Configuration`).
- **Study notes:** Cross-check with actual system settings naming for display module.

### `sources/desktop/plasma-workspace/po/vi/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for window-switch containment action plugin.
- **Important symbols/config:** UI modes (single list/submenu/current desktop), “All Desktops”, config title.
- **Dependencies/integration:** Desktop action mapping to window list presentation.
- **Risks:** Low; mostly stable and translated.
- **Study notes:** Ensure consistent “desktop” terminology with virtual desktop components.

### `sources/desktop/plasma-workspace/po/vi/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel package UI (logout/splash/lock-related screens).
- **Important symbols/config:** Timed restart/shutdown/logout prompts, firmware/boot-loader notices, power action buttons, splash branding line.
- **Dependencies/integration:** QML in look-and-feel package shown during critical session transitions.
- **Risks:** Multiple untranslated new update-related actions (“Install Updates and …”); critical path UX.
- **Study notes:** Ensure consistency with `ksmserver`, `sessionrunner`, and lock/logout applet terminology.

### `sources/desktop/plasma-workspace/po/vi/plasma_runner_appstream.po`
- **Purpose:** Localization for AppStream KRunner plugin (discover non-installed software).
- **Important symbols/config:** Query help text and “Get %1…” action.
- **Dependencies/integration:** KRunner plugin result/action text.
- **Risks:** Low complexity; mostly translated.
- **Study notes:** Good reference for software-discovery phrasing.

### `sources/desktop/plasma-workspace/po/vi/plasma_runner_baloosearch.po`
- **Purpose:** Localization for file-search KRunner plugin (Baloo).
- **Important symbols/config:** Category labels (Audio, Images, Videos, etc.), file search title, open-containing-folder action.
- **Dependencies/integration:** KRunner file indexing/search results.
- **Risks:** Translator placeholders empty; some fuzzy labels/categories may mix language.
- **Study notes:** Category names should align with file manager/search UIs.

### `sources/desktop/plasma-workspace/po/vi/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for bookmarks KRunner plugin.
- **Important symbols/config:** Query-help descriptions and “bookmarks” keyword trigger/listing.
- **Dependencies/integration:** Browser/Konqueror bookmark sources into KRunner.
- **Risks:** Low; concise file.
- **Study notes:** Keyword translation decisions impact discoverability (kept as “bookmarks”).

### `sources/desktop/plasma-workspace/po/vi/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator KRunner plugin.
- **Important symbols/config:** Math-expression help text, copy result action, approximation marker.
- **Dependencies/integration:** KRunner query parsing/execution feedback.
- **Risks:** One new untranslated guidance string (“Enter a common math function”).
- **Study notes:** Keep operator/function phrasing concise for command palette context.

### `sources/desktop/plasma-workspace/po/vi/plasma_runner_kill.po`
- **Purpose:** Localization for process-kill KRunner plugin and its config UI.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word (`kill`), sorting criteria in config (`CPU usage`, etc.).
- **Dependencies/integration:** Process management action from KRunner.
- **Risks:** Trigger word translated as `diet` in one string could affect expected behavior/documentation consistency.
- **Study notes:** Verify whether translated trigger is intended or should preserve English command ergonomics.

### `sources/desktop/plasma-workspace/po/vi/plasma_runner_locations.po`
- **Purpose:** Localization for location/path runner (files, network, URLs, mailto).
- **Important symbols/config:** Action verbs (`Open`, `Launch with`, `Go to`, `Send email to`), query-help description.
- **Dependencies/integration:** KRunner URI/path handling.
- **Risks:** Low; appears translated.
- **Study notes:** Useful for action-label normalization with file-centric runners.

### `sources/desktop/plasma-workspace/po/vi/plasma_runner_placesrunner.po`
- **Purpose:** Localization for places runner (file manager locations).
- **Important symbols/config:** `places` keyword, list-all and query-match descriptions.
- **Dependencies/integration:** KRunner integration with Places model.
- **Risks:** Minimal.
- **Study notes:** Keep `places` token strategy consistent with runner discoverability.

### `sources/desktop/plasma-workspace/po/vi/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent documents runner.
- **Important symbols/config:** Query-help and “Open Containing Folder” action.
- **Dependencies/integration:** KRunner + recent-documents source.
- **Risks:** Minimal.
- **Study notes:** Align with same action label in other files (`Open Containing Folder` appears widely).

### `sources/desktop/plasma-workspace/po/vi/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner.
- **Important symbols/config:** Jump-list result format `%1 - %2`, app name/description match help.
- **Dependencies/integration:** KRunner service discovery and action listing.
- **Risks:** Low; mostly stable.
- **Study notes:** Obsolete strings suggest old system-info shortcut coverage moved elsewhere.

### `sources/desktop/plasma-workspace/po/vi/plasma_runner_sessions.po`
- **Purpose:** Localization for session-control runner commands.
- **Important symbols/config:** Multi-keyword triggers (`logout`, `shutdown`, `restart`, `lock`, etc.) including Vietnamese transliterations in keyword lists.
- **Dependencies/integration:** KRunner to session/power actions.
- **Risks:** Fuzzy change in switch-user description; keyword changes can alter command matching behavior expectations.
- **Study notes:** Important file for multilingual command discoverability and alias strategy.

### `sources/desktop/plasma-workspace/po/vi/plasma_runner_shell.po`
- **Purpose:** Localization for shell-command runner.
- **Important symbols/config:** “Run in Terminal Window”, command-match description, `Run %1`.
- **Dependencies/integration:** KRunner shell execution path.
- **Risks:** Low.
- **Study notes:** Keep command-execution wording clearly distinct from application launchers.

### `sources/desktop/plasma-workspace/po/vi/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcuts/bang-search runner.
- **Important symbols/config:** `Search %1 for %2`, private/incognito actions, DuckDuckGo bang syntax description.
- **Dependencies/integration:** KRunner web search provider shortcuts.
- **Risks:** Low; mostly translated.
- **Study notes:** Verify browser-mode wording consistency (“private” vs “incognito”).

### `sources/desktop/plasma-workspace/po/vi/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Color label and background color picker action.
- **Dependencies/integration:** Wallpaper config UI.
- **Risks:** Minimal.
- **Study notes:** Short file; stable vocabulary.

### `sources/desktop/plasma-workspace/po/vi/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Localization for image/slideshow wallpaper plugin, CLI helper, and file-item actions.
- **Important symbols/config:** Fill/positioning modes, dynamic wallpaper switching modes, slideshow order/timing/folders, CLI error/success messages (`plasma-apply-wallpaperimage.cpp`), context actions (set desktop/lockscreen/both).
- **Dependencies/integration:** QML config + C++ backend + command-line tool + file manager integration.
- **Risks:** Multiple fuzzy/untranslated new UI entries; high functional breadth increases inconsistency risk.
- **Study notes:** Strong candidate for systematic audit due to cross-surface coverage (settings, CLI, file context menu).

### `sources/desktop/plasma-workspace/po/vi/plasmashell.po`
- **Purpose:** Core Plasma shell localization (desktop/panel/shell startup/OSD/actions).
- **Important symbols/config:** Preview banner/version labels, edit mode actions, startup failure/OpenGL messages, OSD states (audio/wifi/bluetooth/touchpad/power profiles), panel config toggles, global actions.
- **Dependencies/integration:** Central shell C++ components (`desktopview`, `panelview`, `shellcorona`, `osd`, `main`).
- **Risks:** Many new and critical strings remain fuzzy/untranslated; very high user impact.
- **Study notes:** Priority file for release readiness; also useful for tracking Plasma version branding transitions.

### `sources/desktop/plasma-workspace/po/vi/plasmashellprivateplugin.po`
- **Purpose:** Localization for internal shell private plugin features (calendar, battery naming, widget explorer, session settings, timezone selector).
- **Important symbols/config:** Widget category names, compatibility warnings for widgets, timezone selector UI, screen lock KConfig labels, calendar navigation labels.
- **Dependencies/integration:** Shared internal QML/C++ support components consumed by shell widgets/settings.
- **Risks:** Large number of untranslated strings in high-visibility explorer/category UIs.
- **Study notes:** Contains many taxonomy strings; consistency here affects widget discovery quality.

### `sources/desktop/plasma-workspace/po/vi/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt.
- **Important symbols/config:** Single access-password request string in `soliduiserver.cpp`.
- **Dependencies/integration:** Storage/device access auth prompt surface.
- **Risks:** Minimal, but prompt clarity is security-critical.
- **Study notes:** Small file; ensure polite but explicit credential-request phrasing remains intact.

