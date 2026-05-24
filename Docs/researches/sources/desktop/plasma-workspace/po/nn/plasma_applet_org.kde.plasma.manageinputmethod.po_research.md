# Research: sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012931-ebcfc35efe53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/nn/libkicker.po`
- **Purpose / integration role:** Nynorsk UI text for `libkicker` (launcher/start menu, favorites, recent usage, system actions) used across Plasma app-launching surfaces.
- **Important symbols/config:** Strings map to `actionlist.cpp`, `appsmodel.cpp`, `computermodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`; includes context-sensitive labels (`msgctxt`) and plural behavior via PO header.
- **Dependencies:** KDE i18n pipeline (`kde-format`), C++ models in Kicker, and QML/UI consumers expecting stable source `msgid`s.
- **Risks / study notes:** Multiple `fuzzy`/incomplete entries (`Places`, `Forget Folder`, `Recent/Often Used Places`) indicate potential mixed-language UI or wrong semantics in new features.

### `sources/desktop/plasma-workspace/po/nn/libkmpris.po`
- **Purpose / integration role:** Translations for media-control global shortcuts in `libkmpris` (`kded/mprisservice.cpp`).
- **Important symbols/config:** Shortcut names for play/pause/next/previous/seek/volume; category label “Media Controller”.
- **Dependencies:** MPRIS service module, KDE global shortcuts registration, desktop shortcut settings UI.
- **Risks / study notes:** Newly added seek strings are `fuzzy` and currently mapped to old “next/previous” text, likely misleading users about 5s/30s seek actions.

### `sources/desktop/plasma-workspace/po/nn/libkworkspace.po`
- **Purpose / integration role:** Session/login state labels for display/session management (`kdisplaymanager.cpp`).
- **Important symbols/config:** Formats for TTY login, X login remote host, session location tuple formatting.
- **Dependencies:** KWorkspace session discovery and display-manager integration.
- **Risks / study notes:** Small file but old `PO-Revision-Date` vs newer POT suggests likely untranslated future additions elsewhere.

### `sources/desktop/plasma-workspace/po/nn/libnotificationmanager.po`
- **Purpose / integration role:** Core notification/job-progress message text for Notification Manager backend.
- **Important symbols/config:** Heavy pluralized copy/move progress strings (`job_p.cpp`), unread notification summaries, DND summary, action button labels.
- **Dependencies:** Notification backend models (`abstractnotificationsmodel`, `jobsmodel`, `notifications.cpp`) and Plasma notification UI.
- **Risks / study notes:** Complex plural/context patterns are error-prone; verify `%1/%2/%3` ordering consistency across singular/plural forms.

### `sources/desktop/plasma-workspace/po/nn/oom_notifier.po`
- **Purpose / integration role:** User-facing OOM killer notification module text (`module.cpp`).
- **Important symbols/config:** Title, two explanatory `<command>` rich-text bodies, restart action.
- **Dependencies:** OOM notifier module, kernel OOM event handling, notification subsystem.
- **Risks / study notes:** Critical strings (title/body) are untranslated (`msgstr ""`), so fallback language will appear during high-severity memory events.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose / integration role:** Activity Bar applet text (switch activity, open manager/configure activities).
- **Important symbols/config:** `qml/main.qml` action labels and menu items with context markers.
- **Dependencies:** Plasma Activities framework and applet context menu.
- **Risks / study notes:** Small surface; low risk except future activity feature additions.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose / integration role:** Analog clock widget config and tooltip localization.
- **Important symbols/config:** Appearance section, seconds hand toggle, timezone toggle, formatted current time/date tooltip.
- **Dependencies:** Clock QML config pages and datetime formatting.
- **Risks / study notes:** Old revision date relative to POT implies potential missing newer options.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose / integration role:** AppMenu widget labels/search/config text.
- **Important symbols/config:** Search prompts, single-button/full-menu options, cross-screen menu visibility.
- **Dependencies:** AppMenu model (`appmenumodel.cpp`) + QML config.
- **Risks / study notes:** One empty translation (“Show menus for apps on different screens”) leaves partial English UI.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose / integration role:** Calendar applet configuration text.
- **Important symbols/config:** Week numbers, compact icon display mode, calendar version.
- **Dependencies:** Calendar applet QML config.
- **Risks / study notes:** Revision is very old (2019) vs 2026 POT; likely gaps if file excerpt is incomplete.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose / integration role:** Camera usage indicator applet status and tooltip strings.
- **Important symbols/config:** Device-in-use plural tooltip, camera state enum labels (Active/Idle/Error/etc).
- **Dependencies:** Camera session tracking backend + system tray/plasmoid UI.
- **Risks / study notes:** Good coverage; verify plural rendering for `%1 cameras are in use`.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose / integration role:** Clipboard plasmoid headline, empty-state, clear/config actions.
- **Important symbols/config:** `qml/main.qml` minimal string set.
- **Dependencies:** Klipper/clipboard service integration.
- **Risks / study notes:** Small file; low risk.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose / integration role:** Removable-device notifier/action messages (mount/eject/repair/status/errors).
- **Important symbols/config:** Action classes (`mountaction`, `checkaction`), detailed error diagnostics in `messageinfo.cpp`, device status strings in QML.
- **Dependencies:** Solid hardware stack, polkit permissions, file manager launch actions, notifier UI.
- **Risks / study notes:** Contains `fuzzy` entries and several newly nuanced action/status texts; high UX risk if mistranslated during device safety operations.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose / integration role:** Main Digital Clock applet localization (display, calendar popup, timezone management, formatting UI).
- **Important symbols/config:** Extensive QML config pages (`configAppearance`, `configCalendar`, `configTimeZones`), plugin strings (`clipboardmenu.cpp`, `timezonemodel.cpp`), tooltip/warning texts.
- **Dependencies:** Qt date/time formatting, Plasma calendar plugins, timezone selector/model, regional settings KCM.
- **Risks / study notes:** Several new timezone offset strings and tooltip text are untranslated; broad file means regressions can affect many common user flows.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.icon.po`
- **Purpose / integration role:** Icon widget operations (properties, folder open, setup failures).
- **Important symbols/config:** Error messages for icon widget file/folder creation and desktop file copy.
- **Dependencies:** File operations, desktop entry handling, icon applet QML/C++.
- **Risks / study notes:** Older PO likely misses newer UX strings.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose / integration role:** Lock/logout applet actions and descriptions.
- **Important symbols/config:** `data.js` action catalog (lock, switch user, shutdown, restart, logout, sleep, hibernate) and config screen baseline text.
- **Dependencies:** Session management backend, power management actions.
- **Risks / study notes:** Recently revised; coverage appears current.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose / integration role:** Virtual keyboard/input method tray applet status and actions.
- **Important symbols/config:** States (unavailable/disabled/visible/show modes), settings launcher action.
- **Dependencies:** Input method framework and virtual keyboard availability signals.
- **Risks / study notes:** Two new mode strings remain `fuzzy`, likely inaccurate semantics.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose / integration role:** Media controller plasmoid text for playback control and tooltip hints.
- **Important symbols/config:** Expanded controls (shuffle/repeat/speed/player selection), compact controls (open/prev/play/pause/next/stop/quit), status tooltips.
- **Dependencies:** MPRIS player metadata/control, QML UI state machine.
- **Risks / study notes:** Broadly complete; ensure typography/negative time glyph handling (`-%1`) renders correctly.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose / integration role:** Front-end notification center strings (actions, job details, DND controls, summary states).
- **Important symbols/config:** Many component-level QML strings plus C++ helpers (`filemenu.cpp`, `globalshortcuts.cpp`), plural-heavy progress/time texts.
- **Dependencies:** `libnotificationmanager`, notification service, file actions, global shortcuts/OSD.
- **Risks / study notes:** Several `fuzzy` conversions around new `%3 of %2` formats and “clear history” action can produce wrong placeholders or ambiguous wording.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose / integration role:** System Monitor applet shell labels and config tab names.
- **Important symbols/config:** Appearance/details/sensors sections, open full System Monitor action.
- **Dependencies:** Systemmonitor sensors backend + applet package UI.
- **Risks / study notes:** Narrow surface; low risk.

### `sources/desktop/plasma-workspace/po/nn/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose / integration role:** System tray applet config/UI text, entry visibility rules, warnings, layout controls.
- **Important symbols/config:** Entry modes (relevant/always/popup/disabled), icon size/spacing/direction, risk confirmations for disabling core entries.
- **Dependencies:** Tray host models, app status notifiers, panel geometry/orientation logic.
- **Risks / study notes:** Multiple empty/`fuzzy` strings in critical settings; could confuse users when hiding/disabling tray icons.

### `sources/desktop/plasma-workspace/po/nn/plasma_containmentactions_applauncher.po`
- **Purpose / integration role:** Desktop containment action plugin for launching apps.
- **Important symbols/config:** Config option “Show applications by name”, plugin configuration title.
- **Dependencies:** Containment action plugin framework and launcher integration.
- **Risks / study notes:** Minimal, stable.

### `sources/desktop/plasma-workspace/po/nn/plasma_containmentactions_contextmenu.po`
- **Purpose / integration role:** Desktop right-click contextual menu plugin strings.
- **Important symbols/config:** Actions for KRunner/Terminal/Lock/Logout/Display config and special placeholders (`[Separator]`, `[Other Actions]`).
- **Dependencies:** Containment actions + system action providers.
- **Risks / study notes:** Good coverage; verify placeholder semantics remain internal-only.

### `sources/desktop/plasma-workspace/po/nn/plasma_containmentactions_switchwindow.po`
- **Purpose / integration role:** Window-switch containment action plugin labels and config.
- **Important symbols/config:** Window listing modes (all/submenu/current desktop), plugin config title, “All Desktops”.
- **Dependencies:** Window/task models by virtual desktop.
- **Risks / study notes:** Very old revision; check for missing modern desktop concepts.

### `sources/desktop/plasma-workspace/po/nn/plasma_interactiveconsole.po`
- **Purpose / integration role:** Plasma interactive scripting console UI.
- **Important symbols/config:** Execute/load/save/editor/output, mode toggles (Plasma/KWin), runtime status/error texts.
- **Dependencies:** Scripting engine, file dialogs, script execution logging.
- **Risks / study notes:** Developer-facing tool; translation clarity matters for debugging workflows.

### `sources/desktop/plasma-workspace/po/nn/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose / integration role:** Look-and-feel package strings for logout/restart/shutdown flows and splash text.
- **Important symbols/config:** Countdown plural strings, update+power actions, multi-user warning, firmware/boot-entry hints, button labels.
- **Dependencies:** Logout QML screen, power/session manager, update-state signaling.
- **Risks / study notes:** Some `fuzzy` lines around UEFI/boot-target wording; high impact because shown in critical shutdown paths.

### `sources/desktop/plasma-workspace/po/nn/plasma_runner_appstream.po`
- **Purpose / integration role:** KRunner plugin text for discovering not-installed software via AppStream.
- **Important symbols/config:** Query description and “Get %1…” action label.
- **Dependencies:** AppStream metadata and software center handoff.
- **Risks / study notes:** Old revision; validate modern phrasing for discovery flows.

### `sources/desktop/plasma-workspace/po/nn/plasma_runner_baloosearch.po`
- **Purpose / integration role:** File-search runner labels and category filters.
- **Important symbols/config:** Runner name “File Search”, result action “Open Containing Folder”, file-type buckets.
- **Dependencies:** Baloo index/search backend.
- **Risks / study notes:** “File Search” is untranslated; user-facing runner list may be mixed language.

### `sources/desktop/plasma-workspace/po/nn/plasma_runner_bookmarksrunner.po`
- **Purpose / integration role:** KRunner browser-bookmark search/listing plugin text.
- **Important symbols/config:** Trigger keyword `bookmarks`, list-all and match-query descriptions.
- **Dependencies:** Browser/KIO bookmark providers.
- **Risks / study notes:** Very old translation; likely stale style but functional.

### `sources/desktop/plasma-workspace/po/nn/plasma_runner_calculatorrunner.po`
- **Purpose / integration role:** KRunner calculator plugin prompts and result metadata.
- **Important symbols/config:** Clipboard action, supported expression explanation, approximation marker.
- **Dependencies:** Math parser/evaluator used by runner.
- **Risks / study notes:** Good coverage; ensure operator names remain accurate.

### `sources/desktop/plasma-workspace/po/nn/plasma_runner_kill.po`
- **Purpose / integration role:** KRunner process termination plugin (SIGTERM/SIGKILL).
- **Important symbols/config:** Trigger word config, sort options (`CPU usage`, inverted), action labels with PID.
- **Dependencies:** Process model, signal sending permissions.
- **Risks / study notes:** Safety-sensitive; unclear tooltip translation (“not sure this takes effect”) may reduce trust.

### `sources/desktop/plasma-workspace/po/nn/plasma_runner_locations.po`
- **Purpose / integration role:** Runner for local paths/network URLs/email targets.
- **Important symbols/config:** Actions “Open/Launch with/Go to/Send email to”.
- **Dependencies:** URL handling, file manager, app association launcher.
- **Risks / study notes:** Old but straightforward.

### `sources/desktop/plasma-workspace/po/nn/plasma_runner_placesrunner.po`
- **Purpose / integration role:** Runner exposing file manager “Places”.
- **Important symbols/config:** Keyword `places/stadar`, list-all and query-match descriptions.
- **Dependencies:** Places model (bookmarks/removable/network locations).
- **Risks / study notes:** Very old; terminology may diverge from current Plasma UI terms.

### `sources/desktop/plasma-workspace/po/nn/plasma_runner_recentdocuments.po`
- **Purpose / integration role:** Runner for recently used documents.
- **Important symbols/config:** Query description and containing-folder action.
- **Dependencies:** Recent documents store and launcher integration.
- **Risks / study notes:** Old revision; low complexity.

### `sources/desktop/plasma-workspace/po/nn/plasma_runner_services.po`
- **Purpose / integration role:** Application/service search runner, including jump-list actions.
- **Important symbols/config:** Result formatting `%1 - %2`, service match description.
- **Dependencies:** Service desktop entries/app metadata; jump-list providers.
- **Risks / study notes:** Check punctuation style consistency in locales using en dash.

### `sources/desktop/plasma-workspace/po/nn/plasma_runner_sessions.po`
- **Purpose / integration role:** Session-management runner for logout/shutdown/restart/lock/save/switch user.
- **Important symbols/config:** Semicolon-separated keyword triggers per command and action labels.
- **Dependencies:** Session manager and power actions callable from KRunner.
- **Risks / study notes:** Recently revised; verify keyword aliases still match expected search behavior.

### `sources/desktop/plasma-workspace/po/nn/plasma_runner_shell.po`
- **Purpose / integration role:** Shell command runner text and terminal-execution action.
- **Important symbols/config:** “Run in Terminal Window”, syntax description, `Run %1`.
- **Dependencies:** Command discovery/execution path and terminal launcher.
- **Risks / study notes:** Old revision; ensure command safety messaging is still acceptable.

### `sources/desktop/plasma-workspace/po/nn/plasma_runner_webshortcuts.po`
- **Purpose / integration role:** Web shortcut runner (including DuckDuckGo bang syntax/private mode).
- **Important symbols/config:** “Search %1 for %2”, query description, private/incognito variants.
- **Dependencies:** Web shortcuts provider and browser launch integration.
- **Risks / study notes:** Old PO date vs newer POT; likely missing newer engines/options beyond excerpt.

### `sources/desktop/plasma-workspace/po/nn/plasma_wallpaper_org.kde.color.po`
- **Purpose / integration role:** Solid-color wallpaper plugin config labels.
- **Important symbols/config:** Color picker labels.
- **Dependencies:** Wallpaper plugin config UI.
- **Risks / study notes:** Tiny file; minimal maintenance burden.

### `sources/desktop/plasma-workspace/po/nn/plasma_wallpaper_org.kde.image.po`
- **Purpose / integration role:** Image/slideshow wallpaper plugin and CLI tool (`plasma-apply-wallpaperimage`) localization.
- **Important symbols/config:** Positioning/fill modes, dynamic wallpaper switching modes, slideshow order/timing/folders, set-as-wallpaper file action plugin, CLI errors/success.
- **Dependencies:** QML wallpaper UI, KPackage wallpapers, file dialogs, DBus/set-wallpaper APIs, lockscreen config access.
- **Risks / study notes:** Some new selection strings are untranslated; file includes many technical/error messages where precise placeholder handling is important.

### `sources/desktop/plasma-workspace/po/nn/plasmashell.po`
- **Purpose / integration role:** Core Plasma shell runtime/UI strings: version banners, edit mode, OSD notifications, panel/screen labeling, startup errors, global actions.
- **Important symbols/config:** `desktopview.cpp`, `main.cpp`, `osd.cpp`, `shellcorona.cpp`, `panelview.cpp` messages; includes preview-banner controls and telemetry labels.
- **Dependencies:** Plasmashell core, power/network/touchpad/media OSD hooks, panel manager, config files (`kdeglobals`).
- **Risks / study notes:** High-impact file with many user-visible states; version-label strings referencing historical prerelease tags may need periodic cleanup.

### `sources/desktop/plasma-workspace/po/nn/plasmashellprivateplugin.po`
- **Purpose / integration role:** Private plugin/shared components for shell widgets: battery naming, calendar sections, widget explorer categories, timezone selector, session settings.
- **Important symbols/config:** `widgetexplorer.cpp` categories/filters, compatibility warnings in `plasmaappletitemmodel.cpp`, timezone selector labels/tooltips, lock settings KCFG labels.
- **Dependencies:** Shell private QML/C++ modules, calendar/timezone components, widget installation flows.
- **Risks / study notes:** Multiple empty/`fuzzy` entries in timezone and widget-filter areas can degrade discoverability and settings clarity.

### `sources/desktop/plasma-workspace/po/nn/plasmawindowed.po`
- **Purpose / integration role:** `plasmawindowed` app text (running plasmoids in standalone windows).
- **Important symbols/config:** CLI options (QML debugger, keep alive in tray, force shell plugin), applet argument descriptions, close-window label.
- **Dependencies:** Plasma windowed corona/view and plasmoid host process.
- **Risks / study notes:** Mostly complete; verify punctuation consistency (one source string ends with period).

### `sources/desktop/plasma-workspace/po/nn/session-shortcuts-kded.po`
- **Purpose / integration role:** KDED session-management shortcut action labels.
- **Important symbols/config:** Global actions for logout/shutdown/reboot with and without confirmation.
- **Dependencies:** Session management daemon and global shortcut registry.
- **Risks / study notes:** Good coverage; ensure command naming matches other session UIs for consistency.

### `sources/desktop/plasma-workspace/po/nn/soliduiserver.po`
- **Purpose / integration role:** Solid UI server prompt for password-protected device/resource access.
- **Important symbols/config:** Single high-value auth prompt with `%1` placeholder.
- **Dependencies:** Solid hardware/resource access stack and password dialog flow.
- **Risks / study notes:** Very old translation metadata; verify modern terminology and security tone remain appropriate.

