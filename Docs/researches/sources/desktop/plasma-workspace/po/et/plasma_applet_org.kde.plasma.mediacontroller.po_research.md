# Research: sources/desktop/plasma-workspace/po/et/plasma_applet_org.kde.plasma.mediacontroller.po

Source group: `group-012792-ead2ce7270b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/et/kfontinst.po`
- **Purpose:** Estonian localization for the full KDE font management stack (`kfontinst`): installer, printer, viewer, KCM UI, font groups, duplicate scanner, KIO backend errors, Unicode previews.
- **Important symbols/config:** Rich use of `msgctxt`, plural forms (`nplurals=2`), many `#, fuzzy` entries, old `PO-Revision-Date` (2019) vs much newer POT date (2026).
- **Dependencies/integration:** Tied to many modules (`apps/*`, `kcmfontinst/*`, `kio/*`, `lib/*`, `viewpart/*`), so this PO affects multiple executables and settings pages.
- **Risks:** High drift risk (old translation vs new source), fuzzy/empty modernized ellipsis strings and newer UI wording can produce mixed-language UI.
- **Study notes:** This is a high-priority translation maintenance file due size, breadth, and user-facing error/confirmation flows.

## FILE: `sources/desktop/plasma-workspace/po/et/kio_applications.po`
- **Purpose:** Estonian strings for `kio_applications` virtual location.
- **Important symbols/config:** Minimal set: “Applications/Programs”, unknown-folder error.
- **Dependencies/integration:** Used by KIO layer when browsing application entries.
- **Risks:** Very old revision (2008); likely missing newer messages.
- **Study notes:** Small file, easy to fully refresh.

## FILE: `sources/desktop/plasma-workspace/po/et/kio_desktop.po`
- **Purpose:** Translation for desktop-folder KIO exposure.
- **Important symbols/config:** Single core label (`Desktop Folder`).
- **Dependencies/integration:** Used by `kio_desktop.cpp`.
- **Risks:** Low volume but stale revision (2019).
- **Study notes:** Low effort, low complexity.

## FILE: `sources/desktop/plasma-workspace/po/et/klipper.po`
- **Purpose:** Large localization for Klipper clipboard manager (classic config dialogs + QML UI + actions/regex command system).
- **Important symbols/config:** Many new strings for action menu behavior, history policies, QR code, starred items; numerous fuzzy and untranslated entries.
- **Dependencies/integration:** Covers C++ backend (`klipper.cpp`, models) and QML frontend (`ClipboardMenu.qml`, edit pages, barcode page).
- **Risks:** Behavior-setting text is complex; mistranslation can change user understanding of clipboard privacy/history semantics.
- **Study notes:** Priority file for QA because it mixes legacy and modern UI surfaces.

## FILE: `sources/desktop/plasma-workspace/po/et/krdb.po`
- **Purpose:** Translation for `krdb` generated configuration comments.
- **Important symbols/config:** Header text for generated files.
- **Dependencies/integration:** Used when Plasma writes theme/color-related config artifacts.
- **Risks:** Low functional risk; mostly comment text.
- **Study notes:** Straightforward maintenance.

## FILE: `sources/desktop/plasma-workspace/po/et/krunner.po`
- **Purpose:** Localization of KRunner app shell and QML UI.
- **Important symbols/config:** CLI options (`--clipboard`, background mode, plugin filtering/listing), UI labels for search/pinning/config/recent queries.
- **Dependencies/integration:** Connects command-line entrypoint (`main.cpp`) and `qml/RunCommand.qml`.
- **Risks:** Several empty translations for new UX strings.
- **Study notes:** Important for discoverability and command-line usability.

## FILE: `sources/desktop/plasma-workspace/po/et/ksmserver.po`
- **Purpose:** Session manager/logout flow translation.
- **Important symbols/config:** Startup access checks, session-exit status, resource exhaustion notifications.
- **Dependencies/integration:** `logout.cpp`, `server.cpp`, `main.cpp`.
- **Risks:** New operational warnings are untranslated; impacts critical shutdown/session messaging.
- **Study notes:** High correctness importance due system/session impact.

## FILE: `sources/desktop/plasma-workspace/po/et/libkicker.po`
- **Purpose:** Localization for application launcher/menu models and system action entries.
- **Important symbols/config:** Actions like pinning, favorites, recent usage categories, power/session entries.
- **Dependencies/integration:** `actionlist`, `appsmodel`, `rootmodel`, `recentusagemodel`, `systementry`.
- **Risks:** Multiple new/fuzzy strings (ellipses, places/folders distinctions) may cause inconsistent menu wording.
- **Study notes:** Broad UI exposure in launcher; high user visibility.

## FILE: `sources/desktop/plasma-workspace/po/et/libkworkspace.po`
- **Purpose:** Translation for display/session labeling in workspace library.
- **Important symbols/config:** Session/location formatting (`%1: %2`, `Unused`, TTY/X login labels).
- **Dependencies/integration:** `kdisplaymanager.cpp`.
- **Risks:** Mostly low; fuzzy context updates exist.
- **Study notes:** Small but foundational in multi-session UIs.

## FILE: `sources/desktop/plasma-workspace/po/et/libnotificationmanager.po`
- **Purpose:** Core notification/job text localization (copy/move progress, unread summaries).
- **Important symbols/config:** Job progress pluralization, “from %2” summaries, unread notification rollups.
- **Dependencies/integration:** Backend models (`abstractnotificationsmodel`, `jobsmodel`, `notifications.cpp`).
- **Risks:** Some plural msgstr are empty; progress grammar may break in UI.
- **Study notes:** Needs plural-form QA across file/item counters.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock widget translation.
- **Important symbols/config:** Appearance options, seconds hand, timezone visibility, tooltip date/time string.
- **Dependencies/integration:** QML config + main.
- **Risks:** New tooltip string untranslated.
- **Study notes:** Small, easy cleanup.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** AppMenu widget translation.
- **Important symbols/config:** Search labels, single-button mode, cross-screen menu display.
- **Dependencies/integration:** `appmenumodel.cpp` + QML config/delegates.
- **Risks:** Missing translations for core search/help text.
- **Study notes:** Moderate user impact on global menu users.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Calendar applet configuration strings.
- **Important symbols/config:** Calendar version, week numbers, compact icon mode.
- **Dependencies/integration:** QML config pages.
- **Risks:** Low; mostly translated.
- **Study notes:** Stable, limited scope.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Clipboard applet wrapper translations.
- **Important symbols/config:** Empty-state, clear history, open config.
- **Dependencies/integration:** QML front-end for clipboard plasmoid.
- **Risks:** Minor fuzzy entries remain.
- **Study notes:** Small; depends on `klipper.po` for deeper functionality text.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Device notifier translation for mount/eject/remove/repair flows.
- **Important symbols/config:** New filesystem error checking/repair strings, authorization errors, busy-device diagnostics.
- **Dependencies/integration:** C++ actions/message layer + QML device list/status UI.
- **Risks:** Several safety-critical messages untranslated/fuzzy; can confuse data-loss-sensitive operations.
- **Study notes:** High-priority QA file.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Major digital clock/calendar/timezone UI translation.
- **Important symbols/config:** Time/date display modes, manual font style, timezone switching, missing-timezone warnings, tooltip formats.
- **Dependencies/integration:** Multiple QML config pages + plugin C++ helpers.
- **Risks:** Many newer labels/tooltips untranslated; complex settings text may degrade UX.
- **Study notes:** Large and high-visibility; prioritize consistency and terminology.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Icon widget translation (desktop/file icon plasmoid).
- **Important symbols/config:** Folder creation/copy failure errors, properties, open containing folder.
- **Dependencies/integration:** `iconapplet.cpp` + QML main.
- **Risks:** Low-moderate; error clarity matters.
- **Study notes:** Small, focused.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Lock/logout applet actions and descriptions.
- **Important symbols/config:** Action list from `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate).
- **Dependencies/integration:** QML config + JS action metadata.
- **Risks:** Several new concise action strings missing/changed.
- **Study notes:** Keep wording aligned with `ksmserver`/look-and-feel logout UI.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller plasmoid translation.
- **Important symbols/config:** Playback controls, rate/shuffle/repeat, tooltip interaction hints.
- **Dependencies/integration:** QML player controls and compact/expanded views.
- **Risks:** New playback-rate and tooltip strings untranslated.
- **Study notes:** Medium visibility for media users.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Notification plasmoid UI localization (history, jobs, DND controls, actions).
- **Important symbols/config:** Job details/plurals, DND durations, clear history/all notifications, inline reply/send.
- **Dependencies/integration:** QML components + C++ file menu helpers + global shortcuts.
- **Risks:** Mixed fuzzy/legacy text in high-frequency surfaces; plural and timer wording must be accurate.
- **Study notes:** High-priority consistency target with `libnotificationmanager.po`.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** System monitor applet translation.
- **Important symbols/config:** Appearance/details pages, sensor-value summary, “Open System Monitor…”.
- **Dependencies/integration:** QML package config/ui.
- **Risks:** Some newer action strings untranslated.
- **Study notes:** Small-medium scope.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** System tray plasmoid translation.
- **Important symbols/config:** Per-item visibility modes, icon size/spacing/direction, safety warnings for disabling key entries, expander labels.
- **Dependencies/integration:** QML config + expanded/hidden views.
- **Risks:** New advisory text untranslated; could mislead users when disabling clipboard/notifications.
- **Study notes:** High UX sensitivity; translation clarity matters.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_containmentactions_applauncher.po`
- **Purpose:** Containment action plugin translation for app launcher invocation.
- **Important symbols/config:** Config checkbox (`Show applications by name`), plugin configure title.
- **Dependencies/integration:** `config.ui`, `launch.cpp`.
- **Risks:** Minimal.
- **Study notes:** Very small file.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_containmentactions_contextmenu.po`
- **Purpose:** Desktop/panel context-menu action plugin translation.
- **Important symbols/config:** KRunner, terminal, lock/logout screen, display config, separators/wallpaper actions.
- **Dependencies/integration:** `menu.cpp`.
- **Risks:** Some new entries untranslated.
- **Study notes:** Moderate visibility via right-click menus.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_containmentactions_switchwindow.po`
- **Purpose:** Containment action plugin for window list switching.
- **Important symbols/config:** Layout options (flat list/submenu/current desktop), titles (`Windows`, `All Desktops`).
- **Dependencies/integration:** `config.ui`, `switch.cpp`.
- **Risks:** Low.
- **Study notes:** Legacy but stable.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Look-and-feel package translation for logout/splash/session screens.
- **Important symbols/config:** Countdown phrasing, update+restart/shutdown actions, firmware/bootloader notices, logout button labels.
- **Dependencies/integration:** `contents/logout/Logout.qml`, splash.
- **Risks:** Some critical action labels untranslated/fuzzy; impacts shutdown confirmation UX.
- **Study notes:** High importance for system-level flows.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_runner_appstream.po`
- **Purpose:** KRunner AppStream runner translation for non-installed software discovery.
- **Important symbols/config:** Runner description, “Get %1…” action.
- **Dependencies/integration:** `appstreamrunner.cpp`.
- **Risks:** Minor fuzzy update.
- **Study notes:** Small runner-specific file.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_runner_baloosearch.po`
- **Purpose:** KRunner file search runner localization.
- **Important symbols/config:** Category names (Audio, Images, Videos, etc.), containing-folder action.
- **Dependencies/integration:** `baloosearchrunner.cpp`.
- **Risks:** Translator placeholder metadata still empty (“Your names/emails”), and some category terms changed.
- **Study notes:** Keep taxonomy consistent with file manager/search UI.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_runner_bookmarksrunner.po`
- **Purpose:** KRunner bookmark search/list runner translation.
- **Important symbols/config:** Keyword `bookmarks`, query help text.
- **Dependencies/integration:** `bookmarksrunner.cpp`.
- **Risks:** Very old revision (2009).
- **Study notes:** Small; easy modernization pass.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_runner_calculatorrunner.po`
- **Purpose:** KRunner calculator runner translation.
- **Important symbols/config:** Clipboard copy action, expression syntax description (`+ - / * ! ^`), approximation label.
- **Dependencies/integration:** `calculatorrunner.cpp`.
- **Risks:** New helper text untranslated.
- **Study notes:** Verify technical math terminology consistency.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_runner_kill.po`
- **Purpose:** KRunner process-kill runner + its config UI translation.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word, sorting preferences.
- **Dependencies/integration:** `killrunner.cpp`, `killrunner_config.*`, `killrunner_config.ui`.
- **Risks:** Safety-sensitive wording; must clearly distinguish gentle terminate vs force kill.
- **Study notes:** Good candidate for terminology audit.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_runner_locations.po`
- **Purpose:** KRunner location/path runner translation.
- **Important symbols/config:** Actions for open/launch/go/send email.
- **Dependencies/integration:** `locationrunner.cpp`.
- **Risks:** Old translation but low complexity.
- **Study notes:** Ensure URI/path verbs stay consistent with file manager wording.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_runner_placesrunner.po`
- **Purpose:** KRunner places runner translation.
- **Important symbols/config:** Trigger `places`, listing and matching description.
- **Dependencies/integration:** `placesrunner.cpp`.
- **Risks:** Minimal.
- **Study notes:** Tiny file.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_runner_recentdocuments.po`
- **Purpose:** KRunner recent-documents runner translation.
- **Important symbols/config:** Search description, containing-folder action.
- **Dependencies/integration:** `recentdocuments.cpp`.
- **Risks:** Old revision; small surface.
- **Study notes:** Keep aligned with launcher “recent files” terminology.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_runner_services.po`
- **Purpose:** KRunner services/app-launch runner translation.
- **Important symbols/config:** App/jump-list result formatting and search description.
- **Dependencies/integration:** `servicerunner.cpp`.
- **Risks:** Moderate visibility in default app search.
- **Study notes:** Important for natural phrasing in result lines.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_runner_sessions.po`
- **Purpose:** KRunner session/power commands runner translation.
- **Important symbols/config:** Keyword aliases (`logout`, `shutdown`, `restart`, `lock`, `save session`, `switch user`) and command labels.
- **Dependencies/integration:** `sessionrunner.cpp`.
- **Risks:** Critical action vocabulary; mistakes can trigger wrong expectations.
- **Study notes:** High-priority correctness for command keywords and verbs.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_runner_shell.po`
- **Purpose:** KRunner shell command runner translation.
- **Important symbols/config:** “Run in Terminal Window”, command-match description, run action.
- **Dependencies/integration:** `shellrunner.cpp`.
- **Risks:** Low, mostly stable.
- **Study notes:** Keep imperative style concise.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_runner_webshortcuts.po`
- **Purpose:** KRunner web shortcuts runner translation.
- **Important symbols/config:** Search action template, runner description, private/incognito search action, DuckDuckGo bang note.
- **Dependencies/integration:** `webshortcutrunner.cpp`.
- **Risks:** New features partially untranslated.
- **Study notes:** Verify consistent terms for private/incognito modes.

## FILE: `sources/desktop/plasma-workspace/po/et/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Solid-color wallpaper plugin translation.
- **Important symbols/config:** Color selector label and dialog title.
- **Dependencies/integration:** `contents/ui/config.qml`.
- **Risks:** Very low.
- **Study notes:** Stable micro-file.

**Cross-file pattern note:** Most files have POT dates in 2025–2026 but PO revisions from 2019–2021, with many `fuzzy`/empty entries. The main risk is translation drift across modernized Plasma UI text (ellipsis style, new safety warnings, new settings/tooltips).

