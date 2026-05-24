# Research: sources/desktop/plasma-workspace/po/bs/plasma_applet_org.kde.plasma.mediacontroller.po

Source group: `group-012722-7f34beaa50dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/bs/klipper.po`
- **Purpose:** Bosnian localization for Klipper (clipboard manager), covering config dialogs, action system, history UI, and clipboard QML views.
- **Important symbols/config:** Strings map to `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.kcfg`, and multiple `declarative/qml/*` files; includes plural forms and tooltip/help text for selection-vs-clipboard behavior.
- **Dependencies:** Klipper core, Plasma applet/QML UI, KDE i18n (`kde-format`, `kde-kuit-format`), KConfig (`klipper.kcfg` keys).
- **Integration role:** Supplies user-visible text for clipboard history, actions, QR generation, and runtime prompts (clear history, delete action/command, etc.).
- **Risks/study notes:** Many `#, fuzzy` and empty `msgstr` entries indicate partial/outdated translation versus 2026 POT; high risk of English fallback or incorrect wording in new UI paths.

### FILE: `sources/desktop/plasma-workspace/po/bs/krdb.po`
- **Purpose:** Bosnian localization for KRDB-generated GTK color-integration header text.
- **Important symbols/config:** Main active message from `krdb.cpp:262` (“created by KDE Plasma…” comment block).
- **Dependencies:** Plasma color-sync pipeline to non-Qt apps.
- **Integration role:** Localizes explanatory comments written into generated config files.
- **Risks/study notes:** Very small file; active translation currently empty and old fuzzy obsolete block suggests stale migration from KDE4 wording.

### FILE: `sources/desktop/plasma-workspace/po/bs/krunner.po`
- **Purpose:** Bosnian localization for KRunner app metadata, CLI options, and main QML interface strings.
- **Important symbols/config:** `main.cpp` options (`clipboard query`, `background`, `replace instance`, `plugin filter/list`), `qml/RunCommand.qml` actions (`Configure`, `Pin`, `Recent Queries`).
- **Dependencies:** KRunner core, plugin system, QML frontend.
- **Integration role:** Localizes both terminal-facing output and interactive search UI.
- **Risks/study notes:** Translator placeholders (`Your names/emails`) and many empty translations; potential mixed-language experience in core launcher UI.

### FILE: `sources/desktop/plasma-workspace/po/bs/ksmserver.po`
- **Purpose:** Bosnian localization for Plasma session manager (logout/startup/session restoration).
- **Important symbols/config:** Startup diagnostics in `main.cpp`, logout status in `logout.cpp`, resource exhaustion notifications in `server.cpp`.
- **Dependencies:** XSMP session management, lock screen integration, Plasma startup path.
- **Integration role:** Provides critical system-session messaging (errors, restoration failures, authorization/status notices).
- **Risks/study notes:** Contains new failure-mode strings (resource exhaustion/broken app restore) with empty translations; these are high-visibility during instability.

### FILE: `sources/desktop/plasma-workspace/po/bs/libkicker.po`
- **Purpose:** Bosnian localization for launcher/menu backend library (`libkicker`) used by app launcher widgets.
- **Important symbols/config:** Actions in `actionlist.cpp`, app/category models (`appsmodel`, `rootmodel`, `recentusagemodel`), system actions (`systementry.cpp`).
- **Dependencies:** Kicker models, recent usage tracking, task manager pinning, system/session actions.
- **Integration role:** Feeds labels and menu actions for Applications/Favorites/Recent/Power sections.
- **Risks/study notes:** Many newer menu concepts (“Often Used”, “Forget All Files”, “Pin to Task Manager”) are untranslated/fuzzy; likely inconsistent launcher UX.

### FILE: `sources/desktop/plasma-workspace/po/bs/libkworkspace.po`
- **Purpose:** Bosnian localization for workspace/session display-management strings.
- **Important symbols/config:** `kdisplaymanager.cpp` session descriptors (`TTY login`, `X login`, `Unused`, `session (location)` formats).
- **Dependencies:** Display manager/session listing subsystem.
- **Integration role:** Human-readable session/user location labels in user/session switching flows.
- **Risks/study notes:** Small surface area; some fuzzy markers imply punctuation/context drift, but low functional risk.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Bosnian localization for Analog Clock plasmoid config and tooltip text.
- **Important symbols/config:** `configGeneral.qml` options (“Show seconds hand”, “Show time zone”), tooltip format in `main.qml`.
- **Dependencies:** Analog clock QML applet.
- **Integration role:** Localized settings and hover text for panel/desktop analog clock.
- **Risks/study notes:** Minimal file; several core strings still empty.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Bosnian localization for standalone calendar applet configuration.
- **Important symbols/config:** `configGeneral.qml` entries for calendar version, week numbers, compact icon mode.
- **Dependencies:** Calendar plasmoid QML config.
- **Integration role:** Localizes settings UI controlling calendar icon/behavior.
- **Risks/study notes:** Most active strings untranslated; old removed agenda-related strings indicate feature evolution not reflected in locale.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Bosnian localization for clipboard applet shell UI.
- **Important symbols/config:** `qml/main.qml` basic states/actions (`Clipboard Contents`, `Clipboard is empty`, `Clear History`, `Configure Clipboard…`).
- **Dependencies:** Klipper backend + clipboard plasmoid frontend.
- **Integration role:** Surface-level status and quick actions in system tray/popup.
- **Risks/study notes:** Small but includes fuzzy old wording (“Clear history”); may diverge from current Klipper terminology.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Bosnian localization for removable-device notifier actions/status/errors.
- **Important symbols/config:** Device actions (`Mount`, `Eject`, `Safely remove`, `Check for Errors`, `Try to Fix`), status messages in `messageinfo.cpp`, device card states in `qml/DeviceItem.qml`.
- **Dependencies:** Solid/UDisks-like storage stack, authorization/polkit, QML notifier UI.
- **Integration role:** User feedback and action labels for mount/unmount/repair and blocking-process explanations.
- **Risks/study notes:** Many new safety/error strings untranslated/fuzzy; this can degrade clarity in high-risk operations (data loss prevention).

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Bosnian localization for Digital Clock applet, including calendar/events/time-zone features.
- **Important symbols/config:** Multiple config panes (`configAppearance`, `configCalendar`, `configTimeZones`), tooltip and offset text, clipboard-format conversions.
- **Dependencies:** Calendar/event providers, timezone model plugin, regional settings KCM links.
- **Integration role:** Localizes one of the most-used panel widgets, including advanced date/time formatting UI.
- **Risks/study notes:** Very large and heavily evolved; many untranslated/fuzzy entries imply mixed-language configuration and tooltip output.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Bosnian localization for lock/logout plasmoid quick actions.
- **Important symbols/config:** `data.js` actions (`Lock`, `Switch user…`, `Shut down`, `Restart`, `Log out`, `Sleep`, `Hibernate`) and tooltips.
- **Dependencies:** Session management and power-management actions exposed via applet.
- **Integration role:** Maps critical session/power commands to localized labels.
- **Risks/study notes:** Several updated strings are empty/fuzzy; ambiguity here is UX-sensitive due to destructive actions.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Bosnian localization for media controller applet (MPRIS-like controls).
- **Important symbols/config:** Playback controls in `ExpandedRepresentation.qml`/`main.qml` (play/pause/next/previous/stop/shuffle/repeat/rate).
- **Dependencies:** Media player integration, applet compact/expanded UIs.
- **Integration role:** Presents transport controls, tooltips, and player-selection options.
- **Risks/study notes:** Newer controls (playback rate, open/quit, automatic player selection) mostly untranslated; inconsistent media UX likely.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Bosnian localization for notifications/jobs center.
- **Important symbols/config:** Actions (`Reply`, `Configure`, `Close`, `Clear All`), job progress units, Do Not Disturb durations/states, global shortcuts OSD text.
- **Dependencies:** Notification service, file transfer jobs, reply-capable notifications, QML components.
- **Integration role:** Core system feedback hub for active jobs and message history.
- **Risks/study notes:** Large set with many empty/fuzzy pluralized strings; risk of broken grammar for counts/time-remaining and reduced clarity in notification controls.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Bosnian localization for system tray config and expanded view.
- **Important symbols/config:** Entry visibility policies (“Show when relevant”, “Always show”, etc.), icon size/spacing/direction options, safety warnings about disabling tray items.
- **Dependencies:** System tray host, status notifier items, panel geometry/touch mode behavior.
- **Integration role:** Governs tray behavior and categorization of app/service/hardware entries.
- **Risks/study notes:** Many critical config labels are untranslated; may hinder user control over tray visibility and behavior.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_containmentactions_contextmenu.po`
- **Purpose:** Bosnian localization for desktop/panel context-menu containment actions.
- **Important symbols/config:** Actions in `menu.cpp` (`Show KRunner`, `Open Terminal`, `Lock Screen`, `Show Logout Screen`, `Display Configuration`).
- **Dependencies:** Plasma containment actions plugin framework.
- **Integration role:** Provides right-click contextual action labels.
- **Risks/study notes:** Small file; some primary items still empty/fuzzy.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_containmentactions_switchwindow.po`
- **Purpose:** Bosnian localization for window-switch containment action plugin.
- **Important symbols/config:** `config.ui` modes (all windows, submenu per desktop, current desktop only), menu labels in `switch.cpp`.
- **Dependencies:** Window/task listing and virtual desktop info.
- **Integration role:** Localizes plugin configuration and runtime submenu labels.
- **Risks/study notes:** Mostly translated; comparatively low risk.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Bosnian localization for look-and-feel package UI (logout/reboot/shutdown dialogs, splash text).
- **Important symbols/config:** Countdown/status strings in `contents/logout/Logout.qml`, update-aware power actions, firmware/bootloader notices.
- **Dependencies:** Session/power stack, update manager integration, look-and-feel package.
- **Integration role:** User-facing confirmation flows during log out and power transitions.
- **Risks/study notes:** High-impact strings (shutdown/restart/update) have many empty/fuzzy translations; potential misunderstandings during critical actions.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_runner_baloosearch.po`
- **Purpose:** Bosnian localization for KRunner file-search runner.
- **Important symbols/config:** Category labels (`Audio`, `Images`, `Videos`, `Documents`, etc.), action `Open Containing Folder`.
- **Dependencies:** Baloo index/search backend and KRunner.
- **Integration role:** Names file result groups and actions in runner output.
- **Risks/study notes:** Several categories untranslated/fuzzy; classification labels may appear mixed-language.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_runner_bookmarksrunner.po`
- **Purpose:** Bosnian localization for browser-bookmark KRunner runner.
- **Important symbols/config:** Query description/help strings and `bookmarks` keyword.
- **Dependencies:** Browser bookmark providers + KRunner.
- **Integration role:** Localized discoverability/help for bookmark search.
- **Risks/study notes:** Small and mostly translated; low maintenance burden.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_runner_calculatorrunner.po`
- **Purpose:** Bosnian localization for calculator runner.
- **Important symbols/config:** Feature description includes operators (`+ - / * ! ^`), action `Copy to Clipboard`, result qualifier `Approximation`.
- **Dependencies:** KRunner math parser/evaluator.
- **Integration role:** Explains capabilities and labels actions/results.
- **Risks/study notes:** Key newer strings are untranslated; users may miss features (factorial, approximation semantics).

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_runner_kill.po`
- **Purpose:** Bosnian localization for process-termination runner.
- **Important symbols/config:** Actions `Send SIGTERM`, `Send SIGKILL`, trigger word `kill`, config sorting options.
- **Dependencies:** Process listing/control, KRunner, plugin config UI (`killrunner_config.ui`).
- **Integration role:** Provides text for dangerous process-management operations.
- **Risks/study notes:** Mostly translated; verify clarity between graceful (`SIGTERM`) vs force kill (`SIGKILL`) in Bosnian wording.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_runner_locations.po`
- **Purpose:** Bosnian localization for location/URL/path runner.
- **Important symbols/config:** Actions `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`; matcher description for local/network/internet paths.
- **Dependencies:** KIO/location parsing, app launching, email handlers.
- **Integration role:** Localized action verbs for heterogeneous location targets.
- **Risks/study notes:** Compact and generally complete.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_runner_placesrunner.po`
- **Purpose:** Bosnian localization for file-manager Places runner.
- **Important symbols/config:** Trigger `places`, list/search help strings.
- **Dependencies:** Places model (bookmarked locations), KRunner.
- **Integration role:** Discoverability and command help for quick place access.
- **Risks/study notes:** Small and stable.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_runner_recentdocuments.po`
- **Purpose:** Bosnian localization for recent-documents runner.
- **Important symbols/config:** Action `Open Containing Folder` and query description.
- **Dependencies:** Recent documents data source + KRunner.
- **Integration role:** Labeling for recent-file lookup actions.
- **Risks/study notes:** Minimal file; one key action untranslated.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_runner_services.po`
- **Purpose:** Bosnian localization for application/service runner.
- **Important symbols/config:** Match description for app name/description; jump-list format `%1 - %2`.
- **Dependencies:** Service/app metadata database, KRunner.
- **Integration role:** Core app-launch search labeling.
- **Risks/study notes:** Main behavior text translated; newer jump-list formatting string untranslated.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_runner_sessions.po`
- **Purpose:** Bosnian localization for session/power control runner.
- **Important symbols/config:** Keyword aliases for logout/shutdown/restart/lock/save/switch user; command result labels.
- **Dependencies:** Session manager/power stack and KRunner command matching.
- **Integration role:** Enables natural-language command entry for session actions.
- **Risks/study notes:** Several keywords marked fuzzy; alias quality directly affects command discoverability and match success perception.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_runner_shell.po`
- **Purpose:** Bosnian localization for shell-command runner.
- **Important symbols/config:** Action `Run in Terminal Window`, match description using shell syntax, action `Run %1`.
- **Dependencies:** Shell command resolution/execution in KRunner.
- **Integration role:** Labels execution mode and result actions.
- **Risks/study notes:** Small; one core action still fuzzy.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_runner_webshortcuts.po`
- **Purpose:** Bosnian localization for web-shortcut runner (including DuckDuckGo bangs/private search).
- **Important symbols/config:** `Search %1 for %2`, provider-specific description, private/incognito action labels.
- **Dependencies:** Web shortcuts provider list and browser invocation.
- **Integration role:** Localized web query actions from KRunner.
- **Risks/study notes:** New privacy-window strings are untranslated.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Bosnian localization for solid-color wallpaper plugin settings.
- **Important symbols/config:** `Color:` and `Select Background Color`.
- **Dependencies:** Wallpaper config QML for color backend.
- **Integration role:** Minimal UI for choosing plain-color background.
- **Risks/study notes:** Tiny file; one active string untranslated.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Bosnian localization for image/slideshow wallpaper plugin and wallpaper CLI helper.
- **Important symbols/config:** Layout modes (`Scaled`, `Centered`, etc.), dynamic wallpaper switching, slideshow ordering/timing, folder/image management actions, CLI messages in `plasma-apply-wallpaperimage.cpp`.
- **Dependencies:** Wallpaper image/slideshow backends, file dialogs, KPackage, D-Bus apply tool.
- **Integration role:** Localizes both GUI wallpaper configuration and command-line status/error output.
- **Risks/study notes:** Broad feature coverage with many fuzzy/empty strings; high chance of inconsistent terminology across UI and CLI.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasmashell.po`
- **Purpose:** Bosnian localization for top-level Plasma shell UX (startup errors, edit mode, OSD, panel/desktop actions).
- **Important symbols/config:** `desktopview.cpp` version/preview banner strings, `main.cpp` startup options and failure dialogs, `osd.cpp` short status OSDs (audio/network/power profiles), panel warnings/config toggles, shell global actions.
- **Dependencies:** Core `plasmashell`, panel/containment management, OSD subsystem, user feedback metrics.
- **Integration role:** Central translation layer for core shell runtime messaging and controls.
- **Risks/study notes:** Mix of old translations and many new empty/fuzzy entries; critical because these strings appear system-wide and during failure modes (OpenGL/startup).

