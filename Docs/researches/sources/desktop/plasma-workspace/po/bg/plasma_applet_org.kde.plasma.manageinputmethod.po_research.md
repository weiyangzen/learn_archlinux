# Research: sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012715-d557eb8eb193`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/bg/kfontinst.po`
- **Purpose:** Bulgarian localization for KDE Font Installer stack (`apps/*`, `kcmfontinst/*`, `kio/KioFonts`, `viewpart/*`, `lib/*`).
- **Important symbols/config:** Heavy use of `msgctxt`, plural forms (`nplurals=2`), HTML/KUIT fragments, Unicode block/script labels, font-weight/style taxonomy.
- **Dependencies/integration role:** Binds UI/CLI text for font install/remove/enable/print/view flows, backend errors, and Unicode preview metadata.
- **Risks/study notes:** Very large surface; consistency risk across repeated terms (“enable/disable”, “viewer”, “backend”). Some legacy phrasing and punctuation spacing may need QA.

### `sources/desktop/plasma-workspace/po/bg/kio_applications.po`
- **Purpose:** Localization for `kio_applications` virtual “Applications/Programs” folder.
- **Important symbols/config:** Minimal catalog; one main label pair and one error string.
- **Dependencies/integration role:** Used by KIO browsing of app entries in file-manager-like contexts.
- **Risks/study notes:** `PO-Revision-Date` (2008) is very old vs modern POT; likely stale terminology.

### `sources/desktop/plasma-workspace/po/bg/kio_desktop.po`
- **Purpose:** Localization for `kio_desktop` desktop-folder label.
- **Important symbols/config:** Single user-facing string (`Desktop Folder`).
- **Dependencies/integration role:** Appears where virtual desktop path is exposed through KIO.
- **Risks/study notes:** Tiny file, low risk; still worth checking consistency with other “Desktop” translations.

### `sources/desktop/plasma-workspace/po/bg/klipper.po`
- **Purpose:** Bulgarian strings for Klipper (clipboard manager), including config dialogs, QML applet pages, action/command editor, history model, and global actions.
- **Important symbols/config:** `klipper.kcfg` option text, KUIT tooltips, pluralized durations/counts, action-pattern/regex guidance, old obsolete entries retained as `#~`.
- **Dependencies/integration role:** Drives both classic QWidget settings and Plasma QML UI behavior text.
- **Risks/study notes:** Security-sensitive semantics around command execution/output replacement must remain precise; some mixed older/newer terminology.

### `sources/desktop/plasma-workspace/po/bg/krdb.po`
- **Purpose:** Localization of generated header comment text in `krdb` output.
- **Important symbols/config:** One multi-line comment template string with `%1`.
- **Dependencies/integration role:** Injected into generated config/resource files.
- **Risks/study notes:** Formatting spaces/newlines must be preserved exactly.

### `sources/desktop/plasma-workspace/po/bg/krunner.po`
- **Purpose:** Bulgarian localization for KRunner app shell and QML front-end.
- **Important symbols/config:** CLI flags descriptions (`--clipboard`, plugin filtering/listing), query placeholder text, pin/keep-open/configure strings.
- **Dependencies/integration role:** Used in runner invocation UX and command-line help.
- **Risks/study notes:** Plugin-related phrasing should stay consistent with runner plugin catalogs elsewhere.

### `sources/desktop/plasma-workspace/po/bg/ksecretprompter.po`
- **Purpose:** Localization for wallet unlock/create secret prompt service.
- **Important symbols/config:** Window titles, auth labels with `<resource>%1</resource>`, main app metadata.
- **Dependencies/integration role:** Presented by password-prompt service used by wallet/secret workflows.
- **Risks/study notes:** Security UX text should be explicit and unambiguous.

### `sources/desktop/plasma-workspace/po/bg/ksmserver.po`
- **Purpose:** Session manager (`ksmserver`) messages for startup checks, logout state, and resource-exhaustion notifications.
- **Important symbols/config:** CLI descriptions (`restore`, remote connections, locked mode), installation failure prose, notification KUIT strings.
- **Dependencies/integration role:** Core session lifecycle messaging (start, restore, exit, fault conditions).
- **Risks/study notes:** Error diagnostics must remain technically accurate; mistranslation can hinder support triage.

### `sources/desktop/plasma-workspace/po/bg/libkicker.po`
- **Purpose:** Localization for launcher/menu backend models (favorites, recent usage, system actions).
- **Important symbols/config:** Action list verbs, model section labels, system power/session entries.
- **Dependencies/integration role:** Shared by Kickoff/Kicker style app launchers and related Plasma components.
- **Risks/study notes:** Contains unfinished markers (`#, fuzzy`) and an empty translation (`Places`), indicating QA debt.

### `sources/desktop/plasma-workspace/po/bg/libkmpris.po`
- **Purpose:** Strings for MPRIS global shortcut service (media control).
- **Important symbols/config:** Shortcut names for play/pause/seek ±5s/±30s/volume.
- **Dependencies/integration role:** Visible in global shortcuts KCM and media-control bindings.
- **Risks/study notes:** Must align wording with media applet and OSD terms for user recognition.

### `sources/desktop/plasma-workspace/po/bg/libkworkspace.po`
- **Purpose:** Localization for display manager session descriptors (`TTY`, remote `X` login, session formatting).
- **Important symbols/config:** Context-sensitive formatting with `%1/%2`.
- **Dependencies/integration role:** Used in user/session switcher surfaces.
- **Risks/study notes:** Compact strings; correctness of session/location composition is key.

### `sources/desktop/plasma-workspace/po/bg/libnotificationmanager.po`
- **Purpose:** Core notification/job progress text localization.
- **Important symbols/config:** Extensive pluralized copy progress patterns (`file/item`, `to %1`), unread notification summary.
- **Dependencies/integration role:** Backend model text feeding notification plasmoid and job cards.
- **Risks/study notes:** High plural/grammar complexity; small mistakes become very visible in file-copy UX.

### `sources/desktop/plasma-workspace/po/bg/oom_notifier.po`
- **Purpose:** OOM notifier messages when kernel kills processes.
- **Important symbols/config:** Title, contextual info for app/service termination, restart action.
- **Dependencies/integration role:** User-facing memory-pressure mitigation notifications.
- **Risks/study notes:** Needs calm but precise wording to avoid panic and guide action.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Activity bar applet strings.
- **Important symbols/config:** Switch-to-activity action and configuration menu actions.
- **Dependencies/integration role:** Plasma Activities quick-switch UI.
- **Risks/study notes:** Low volume; check consistency with “Activities” terms used globally.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock applet config and tooltip text.
- **Important symbols/config:** Appearance options (seconds hand, time zone), tooltip date/time sentence.
- **Dependencies/integration role:** Clock plasmoid settings and hover UX.
- **Risks/study notes:** Needs consistency with digital clock timezone terminology.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Global application menu applet localization.
- **Important symbols/config:** Search labels, appearance options, multi-screen menu behavior.
- **Dependencies/integration role:** Menubar export/integration in panel widgets.
- **Risks/study notes:** Newer file; verify menu-specific terminology against desktop conventions.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Calendar applet basic configuration labels.
- **Important symbols/config:** Calendar version, week number visibility, compact icon content mode.
- **Dependencies/integration role:** Config UI for standalone calendar plasmoid.
- **Risks/study notes:** Header still has template placeholders (`SOME DESCRIPTIVE TITLE`), indicating maintenance backlog.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Camera usage indicator applet localization.
- **Important symbols/config:** Camera status states (`Active/Idle/Error/...`) and plural tooltip for cameras in use.
- **Dependencies/integration role:** Privacy/status tray-type indicator.
- **Risks/study notes:** Status vocabulary should stay short and distinct for rapid scanning.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Minimal strings for clipboard applet shell.
- **Important symbols/config:** Empty-state text, clear-history action, open configuration action.
- **Dependencies/integration role:** Panel widget wrapper around Klipper functionality.
- **Risks/study notes:** Ensure consistent “clipboard/buffer” term with full Klipper catalog.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Device notifier applet messages for mount/eject/repair/safe-remove flows.
- **Important symbols/config:** Action labels, rich error explanations, short status labels (`Checking…`, `Accessing…`), auth failures, per-app unmount blockers.
- **Dependencies/integration role:** Ties Solid/UDisks events to Plasma UI and notifications.
- **Risks/study notes:** Operational/safety text is critical; mistranslation could cause unsafe unplug behavior.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Full digital clock/calendar/timezone applet localization.
- **Important symbols/config:** Extensive configuration vocabulary (time format, date format, font style, multi-timezone, first day of week), offset annotations, clipboard calendar conversions.
- **Dependencies/integration role:** Central panel clock popup and settings experience.
- **Risks/study notes:** Contains untranslated English link text and one empty translation (`Middle-click to open %1`), so partial coverage exists.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Icon widget/plasmoid operational messages.
- **Important symbols/config:** File-copy/create failure diagnostics, context actions (properties, open containing folder).
- **Dependencies/integration role:** Desktop/panel icon applet behavior feedback.
- **Risks/study notes:** Error strings should preserve source/target path placeholders exactly.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Lock/Logout applet action labels and descriptions.
- **Important symbols/config:** Action definitions in `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate).
- **Dependencies/integration role:** Compact power/session control widget.
- **Risks/study notes:** Old obsolete strings retained; confirm active strings match current UX and power policy wording.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Virtual keyboard management applet text.
- **Important symbols/config:** State labels (unavailable/disabled/visible) and behavior toggles for non-mouse/all-input modes.
- **Dependencies/integration role:** Input method tray controls and KCM launcher link.
- **Risks/study notes:** Contains `fuzzy` markers on newer options; likely needs review for accuracy.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller applet localization.
- **Important symbols/config:** Playback controls, shuffle/repeat, playback rate menu, player-selection mode, rich tooltips.
- **Dependencies/integration role:** Front-end over MPRIS sessions in panel/popup form.
- **Risks/study notes:** Ensure parity with libkmpris shortcut naming and consistent “track/media” terminology.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Notification center applet UI text including jobs, replies, DND, history.
- **Important symbols/config:** Dense pluralization for counts/time remaining, action labels, file context menu, DND timers and reasons.
- **Dependencies/integration role:** Primary user interface over `libnotificationmanager`.
- **Risks/study notes:** High complexity and visibility; small grammar issues scale across many contexts.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** System monitor applet basic labels and open-action text.
- **Important symbols/config:** Appearance/details sections and `%1: %2` sensor format.
- **Dependencies/integration role:** Lightweight panel widget linking to full System Monitor.
- **Risks/study notes:** Older revision date; verify with current sensor naming conventions.

### `sources/desktop/plasma-workspace/po/bg/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** System tray applet and configuration localization.
- **Important symbols/config:** Visibility policies, category labels, warning tips for disabling tray items, icon size/spacing/direction controls.
- **Dependencies/integration role:** Governs tray composition and hidden-item popup behavior.
- **Risks/study notes:** Contains empty translation (`Quit %1`) and many nuanced warnings; good candidate for focused QA pass.

### `sources/desktop/plasma-workspace/po/bg/plasma_containmentactions_applauncher.po`
- **Purpose:** Containment action plugin for app launcher.
- **Important symbols/config:** Config option to show apps by name; plugin configure action label.
- **Dependencies/integration role:** Desktop/panel mouse-action plugin mapping.
- **Risks/study notes:** Small and stable; terminology should match launcher modules.

### `sources/desktop/plasma-workspace/po/bg/plasma_containmentactions_contextmenu.po`
- **Purpose:** Context-menu containment action plugin localization.
- **Important symbols/config:** Entries for KRunner, terminal, lock/logout, display config, separators/other actions placeholders.
- **Dependencies/integration role:** Right-click desktop contextual actions.
- **Risks/study notes:** Must stay synchronized with actual available actions on each platform/session type.

### `sources/desktop/plasma-workspace/po/bg/plasma_containmentactions_switchwindow.po`
- **Purpose:** Window-switch containment action plugin strings.
- **Important symbols/config:** Config radio options for window listing scope/grouping; labels for all desktops.
- **Dependencies/integration role:** Desktop action to surface window lists.
- **Risks/study notes:** Old revision; verify “desktop” terminology against current virtual desktop wording.

### `sources/desktop/plasma-workspace/po/bg/plasma_interactiveconsole.po`
- **Purpose:** Plasma interactive scripting console localization.
- **Important symbols/config:** Mode switch buttons (Plasma/KWin), load/save/open script, runtime output text.
- **Dependencies/integration role:** Developer/admin tool for scripting desktop shell behavior.
- **Risks/study notes:** Execution/error strings should remain clear for debugging workflows.

### `sources/desktop/plasma-workspace/po/bg/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Look-and-feel package strings for logout/splash screens.
- **Important symbols/config:** Timed shutdown/restart/logout countdowns, update-install variants, firmware/boot-loader notices, action buttons.
- **Dependencies/integration role:** Shared session-end UX across lock/logout flows.
- **Risks/study notes:** Time-sensitive messaging and plural forms are critical; safety implications when warning about other logged-in users.

### `sources/desktop/plasma-workspace/po/bg/plasma_runner_appstream.po`
- **Purpose:** Runner plugin strings for discovering non-installed software components.
- **Important symbols/config:** Query-description text and “Get %1…” action.
- **Dependencies/integration role:** KRunner integration with AppStream/software center.
- **Risks/study notes:** Keep “component/get” phrasing aligned with distro software center wording.

### `sources/desktop/plasma-workspace/po/bg/plasma_runner_baloosearch.po`
- **Purpose:** Baloo-backed file search runner localization.
- **Important symbols/config:** Category filters (Audio/Images/Videos/Documents/etc.), action to open containing folder.
- **Dependencies/integration role:** KRunner file search result labeling.
- **Risks/study notes:** Category names should match file manager/system monitor vocabulary.

### `sources/desktop/plasma-workspace/po/bg/plasma_runner_bookmarksrunner.po`
- **Purpose:** Runner for browser bookmarks discovery/listing.
- **Important symbols/config:** Trigger keyword `bookmarks`; query/list-all help text.
- **Dependencies/integration role:** KRunner bookmark indexing integration.
- **Risks/study notes:** Very old revision (2011) vs new POT; likely outdated phrasing.

### `sources/desktop/plasma-workspace/po/bg/plasma_runner_calculatorrunner.po`
- **Purpose:** Calculator runner labels/help.
- **Important symbols/config:** Copy-to-clipboard action; supported operator help; “Approximation” indicator.
- **Dependencies/integration role:** KRunner math evaluation UX.
- **Risks/study notes:** Math symbol help should remain exact; mistranslation can mislead expression support.

### `sources/desktop/plasma-workspace/po/bg/plasma_runner_kill.po`
- **Purpose:** Process-termination runner and its config UI strings.
- **Important symbols/config:** `SIGTERM`/`SIGKILL`, trigger word `kill`, sorting options in config UI.
- **Dependencies/integration role:** KRunner administrative process-kill workflow.
- **Risks/study notes:** High-stakes actions; wording should clearly differentiate graceful vs force kill.

### `sources/desktop/plasma-workspace/po/bg/plasma_runner_locations.po`
- **Purpose:** Runner for local/network/URL location matching.
- **Important symbols/config:** Action verbs (`Open`, `Launch with`, `Go to`, `Send email`).
- **Dependencies/integration role:** Generic URI/path intent resolution from KRunner.
- **Risks/study notes:** Needs clean distinction between file opening and URI navigation intents.

### `sources/desktop/plasma-workspace/po/bg/plasma_runner_placesrunner.po`
- **Purpose:** Runner for file-manager “Places”.
- **Important symbols/config:** Trigger keyword `places`; list-all and match query help.
- **Dependencies/integration role:** Exposes bookmarked places in KRunner.
- **Risks/study notes:** Keep term aligned with Dolphin/Plasma “Places” UI to avoid confusion.

### `sources/desktop/plasma-workspace/po/bg/plasma_runner_recentdocuments.po`
- **Purpose:** Runner for recently used documents.
- **Important symbols/config:** Open-containing-folder action and query help.
- **Dependencies/integration role:** KRunner quick access to recent files.
- **Risks/study notes:** Old revision; verify consistency with current “Recent Files/Documents” vocabulary.

### `sources/desktop/plasma-workspace/po/bg/plasma_runner_services.po`
- **Purpose:** Application/service runner strings.
- **Important symbols/config:** Jump-list result format `%1 - %2`; match-by-name/description help.
- **Dependencies/integration role:** Core app-launch search provider in KRunner.
- **Risks/study notes:** Formatting string is structural; separator and placeholders must stay intact.

### `sources/desktop/plasma-workspace/po/bg/plasma_runner_sessions.po`
- **Purpose:** Session-control runner keywords and action labels.
- **Important symbols/config:** Keyword maps (`logout`, `shutdown`, `restart`, `lock`, `save session`, `switch user`) and descriptions.
- **Dependencies/integration role:** Enables power/session commands via KRunner.
- **Risks/study notes:** Keyword localization affects discoverability directly; short aliases should be tested.

### `sources/desktop/plasma-workspace/po/bg/plasma_runner_shell.po`
- **Purpose:** Shell command runner localization.
- **Important symbols/config:** “Run in Terminal Window” and query-help for shell syntax matching.
- **Dependencies/integration role:** Executes commands from KRunner.
- **Risks/study notes:** Wording should signal execution risk and terminal-vs-direct behavior clearly.

### `sources/desktop/plasma-workspace/po/bg/plasma_runner_webshortcuts.po`
- **Purpose:** Web-shortcuts runner strings.
- **Important symbols/config:** “Search %1 for %2”, DuckDuckGo bang syntax, private/incognito search action.
- **Dependencies/integration role:** KRunner web query dispatch to browser/provider shortcuts.
- **Risks/study notes:** Privacy-mode terminology should match browser-localized labels.

### `sources/desktop/plasma-workspace/po/bg/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Solid-color wallpaper plugin config text.
- **Important symbols/config:** Color selector label/dialog title.
- **Dependencies/integration role:** Wallpaper KCM option set.
- **Risks/study notes:** Template-like header indicates aging metadata; functional risk is low.

### `sources/desktop/plasma-workspace/po/bg/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Image/slideshow wallpaper plugin and CLI helper localization.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching policy, slideshow ordering/timing, folder/image management actions, CLI `plasma-apply-wallpaperimage` diagnostics.
- **Dependencies/integration role:** Desktop and lockscreen wallpaper management across GUI and command-line paths.
- **Risks/study notes:** Large, feature-rich domain; placeholders and mode names must stay exact. Potential terminology drift between GUI and CLI sections.

### `sources/desktop/plasma-workspace/po/bg/plasmashell.po`
- **Purpose:** Core Plasma shell localization: startup/runtime errors, OSD states, panel/desktop actions, preview banners, shell CLI options.
- **Important symbols/config:** Extensive status/action strings (audio/mic/wifi/bluetooth/touchpad/power profile), version banners (`Dev/Beta/RC`), panel config toggles, feedback actions.
- **Dependencies/integration role:** Central text layer for shell UX, notifications, and global shortcuts.
- **Risks/study notes:** High impact file; includes hard-coded preview-version strings and technical warnings (OpenGL/software renderer). Requires regular sync with changing shell behavior.

