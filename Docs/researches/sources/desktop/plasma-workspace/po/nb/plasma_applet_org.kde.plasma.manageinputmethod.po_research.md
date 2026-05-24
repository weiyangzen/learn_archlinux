# Research: sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012908-d4c7f25ddde4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/nb/libkicker.po`
- **Purpose:** Norwegian Bokmål localization for `libkicker` (launcher/menu, favorites, recent usage, system/session actions).
- **Important symbols/config:** Heavy use of `msgctxt` for disambiguation; plural handling via `Plural-Forms: n != 1`; includes menu/root/recent models and system actions.
- **Dependencies/integration:** Binds UI text in `actionlist.cpp`, `appentry.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp` used by Plasma app launcher surfaces.
- **Risks/study notes:** Multiple `fuzzy` entries (e.g., “Forget Folder”, “Recent Places”, “Often Used Places”) indicate potential outdated translations; verify consistency of “recent/often used” taxonomy.

## `sources/desktop/plasma-workspace/po/nb/libkmpris.po`
- **Purpose:** Localization for MPRIS media control service shortcut labels.
- **Important symbols/config:** Shortcut-title contexts (`@title shortcut`), seek interval variants (5s/30s), volume actions.
- **Dependencies/integration:** Connected to `kded/mprisservice.cpp`; appears in global shortcuts category “Media Controller”.
- **Risks/study notes:** Wording quality risk (“Media avspilling …” phrasing is awkward); review consistency across play/pause/stop/seek labels.

## `sources/desktop/plasma-workspace/po/nb/libkworkspace.po`
- **Purpose:** Session/display-manager related localization (TTY/X login labels).
- **Important symbols/config:** Structured placeholders `%1/%2` with context-sensitive session/location formatting.
- **Dependencies/integration:** Used by `kdisplaymanager.cpp` for user/session listing UI.
- **Risks/study notes:** Small file, low surface; verify placeholder order in all session composition strings.

## `sources/desktop/plasma-workspace/po/nb/libnotificationmanager.po`
- **Purpose:** Localization for core notification/job progress model text.
- **Important symbols/config:** Dense pluralized copy/move status strings (`job_p.cpp`), unread notification summaries with Do Not Disturb context.
- **Dependencies/integration:** Shared notification backend texts consumed by notification applet and jobs UI.
- **Risks/study notes:** Check item/file plural distinctions (`item` vs `file`) for semantic correctness in Norwegian.

## `sources/desktop/plasma-workspace/po/nb/oom_notifier.po`
- **Purpose:** Localization for out-of-memory termination notifier.
- **Important symbols/config:** KUIT-rich messages with `<command>%1</command>` and restart action.
- **Dependencies/integration:** `module.cpp` likely emitted by OOM monitoring component and shown as system notification.
- **Risks/study notes:** High-impact wording; ensure user guidance remains clear and non-alarming.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Activity bar applet localization.
- **Important symbols/config:** Activity switch action `%1`, activity manager/configure menu actions.
- **Dependencies/integration:** QML-only entry points (`qml/main.qml`) for panel widget.
- **Risks/study notes:** Low risk; verify accelerator usage in `&Configure Activities…`.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock applet localization.
- **Important symbols/config:** Appearance/general settings, seconds-hand/timezone toggles, tooltip with time/date placeholders.
- **Dependencies/integration:** Driven by `qml/configGeneral.qml` and `qml/main.qml`.
- **Risks/study notes:** Ensure tooltip punctuation/style matches digital clock conventions.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Application menu applet localization.
- **Important symbols/config:** Search labels, single-button/full-menu options, multi-screen menu setting.
- **Dependencies/integration:** `appmenumodel.cpp` + QML config UI.
- **Risks/study notes:** One untranslated string (`"Show menus for apps on different screens"` has empty `msgstr`); fill required.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Calendar applet configuration localization.
- **Important symbols/config:** Calendar version, week-number visibility, compact icon content mode.
- **Dependencies/integration:** QML config pages for calendar plasmoid.
- **Risks/study notes:** Terminology consistency between “week number” here and digital clock calendar module should be checked.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Camera usage indicator applet localization.
- **Important symbols/config:** Device state taxonomy (Active/Idle/Error/Creating/Suspended/Unknown), plural camera-in-use tooltip.
- **Dependencies/integration:** Full representation + tray tooltip state in QML.
- **Risks/study notes:** Privacy-sensitive indicator; status wording should remain short and unambiguous.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Clipboard applet localization.
- **Important symbols/config:** Empty-state label, history clearing, config action.
- **Dependencies/integration:** QML main view for clipboard widget.
- **Risks/study notes:** Low complexity; keep wording aligned with system tray clipboard warnings elsewhere.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Removable-device notifier localization (mount/unmount/eject/repair workflows).
- **Important symbols/config:** Rich action/error/status vocabulary, plural blocking-app messages, device list category headings.
- **Dependencies/integration:** C++ action/message classes + QML device representations.
- **Risks/study notes:** Contains `fuzzy` entries and several nuanced authorization/error messages; high regression risk if mistranslated operational verbs (“remove”, “eject”, “repair”, “accessing”).

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Digital clock/calendar/timezone applet localization.
- **Important symbols/config:** Large settings surface (time/date formats, timezone switching, text style), tooltip and calendar event UI, clipboard time conversions.
- **Dependencies/integration:** Multiple QML config pages plus plugin models (`timezonemodel.cpp`, `clipboardmenu.cpp`).
- **Risks/study notes:** Several untranslated entries in `main.qml` offset strings and tooltip middle-click tip; verify all empty `msgstr` and timezone grammar consistency.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Icon widget localization for desktop shortcut-like plasmoid.
- **Important symbols/config:** File operation failures, properties dialogs, “Open Containing Folder”.
- **Dependencies/integration:** `iconapplet.cpp` backend and QML action menu.
- **Risks/study notes:** Error messages include paths/placeholders; ensure quoting style stays consistent.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Lock/logout widget localization.
- **Important symbols/config:** Action catalog in `data.js` (lock/switch user/shutdown/restart/logout/sleep/hibernate) plus availability indicator.
- **Dependencies/integration:** QML config + JS-provided action metadata.
- **Risks/study notes:** Ensure terms match session runner and system entry translations to avoid conflicting command vocabulary.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Virtual keyboard/input method manager applet localization.
- **Important symbols/config:** Availability/disabled/visible states and behavior modes for showing keyboard.
- **Dependencies/integration:** QML main view tied to system settings module link.
- **Risks/study notes:** Contains `fuzzy` entries for new behavior labels (“Show on non-mouse input”, “Show with all input devices”); likely needs translation update.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller plasmoid localization.
- **Important symbols/config:** Playback controls, shuffle/repeat, playback rate, dynamic tooltip instructions.
- **Dependencies/integration:** QML expanded/compact representations over MPRIS player data.
- **Risks/study notes:** Validate consistency between `libkmpris` shortcut vocabulary and in-widget playback terminology.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Notifications and job-progress applet localization.
- **Important symbols/config:** Reply UI, relative time labels, progress stats, Do Not Disturb scheduling, notification history/global shortcut labels.
- **Dependencies/integration:** QML components + helper C++ (`filemenu.cpp`, `globalshortcuts.cpp`) backed by `libnotificationmanager`.
- **Risks/study notes:** Several `fuzzy` strings in job counters and history-clear labels; large/high-visibility module with high consistency risk.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** System Monitor applet localization.
- **Important symbols/config:** Appearance/details config tabs, sensor key-value display label.
- **Dependencies/integration:** Package QML config + launcher action to open full System Monitor.
- **Risks/study notes:** Minimal surface; low risk beyond `%1` placeholder correctness.

## `sources/desktop/plasma-workspace/po/nb/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** System tray applet localization.
- **Important symbols/config:** Entry visibility modes, icon size/spacing/direction controls, risk warnings for disabling tray items.
- **Dependencies/integration:** QML config/expanded views and per-item action labels.
- **Risks/study notes:** Multiple untranslated/`fuzzy` entries (e.g., “Quit %1”, spacing/direction labels); broad settings UI makes incomplete localization noticeable.

## `sources/desktop/plasma-workspace/po/nb/plasma_containmentactions_applauncher.po`
- **Purpose:** Containment action plugin localization for app launcher actions.
- **Important symbols/config:** Config checkbox (“Show applications by name”), plugin configuration title.
- **Dependencies/integration:** `config.ui` + `launch.cpp` plugin config dialog.
- **Risks/study notes:** Small and stable; low risk.

## `sources/desktop/plasma-workspace/po/nb/plasma_containmentactions_contextmenu.po`
- **Purpose:** Desktop/panel context menu containment action localization.
- **Important symbols/config:** KRunner/terminal/lock/logout/display config actions; special pseudo-entries (`[Separator]`, `[Other Actions]`).
- **Dependencies/integration:** `menu.cpp` constructs contextual menu actions.
- **Risks/study notes:** Ensure bracketed pseudo-item labels remain intentionally technical/admin-facing.

## `sources/desktop/plasma-workspace/po/nb/plasma_containmentactions_switchwindow.po`
- **Purpose:** Window-switch containment action plugin localization.
- **Important symbols/config:** Three display modes for window list by desktop scope; “All Desktops” label.
- **Dependencies/integration:** `config.ui` + `switch.cpp` plugin behavior/config.
- **Risks/study notes:** PO revision is very old (2014) vs modern POT; likely stale phrasing and missing newer strings.

## `sources/desktop/plasma-workspace/po/nb/plasma_interactiveconsole.po`
- **Purpose:** Interactive scripting console localization (Plasma/KWin scripting).
- **Important symbols/config:** Execute/load/use/save flow, mode tabs, runtime output formatting.
- **Dependencies/integration:** `interactiveconsole.cpp` UI for script authoring/testing.
- **Risks/study notes:** Developer-facing tool; placeholder/filepath error strings should be reviewed for clarity.

## `sources/desktop/plasma-workspace/po/nb/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Look-and-feel package localization for logout/shutdown/restart splash flows.
- **Important symbols/config:** Countdown plurals, update-and-restart/shutdown actions, firmware/boot-loader messages.
- **Dependencies/integration:** `contents/logout/Logout.qml` and `contents/splash/Splash.qml`.
- **Risks/study notes:** Contains `fuzzy` UEFI wording update; shutdown-path messaging is high-impact and should be revalidated.

## `sources/desktop/plasma-workspace/po/nb/plasma_runner_appstream.po`
- **Purpose:** KRunner AppStream runner localization for non-installed software discovery.
- **Important symbols/config:** Query description with `:q:`, “Get %1…” action label.
- **Dependencies/integration:** `appstreamrunner.cpp`; integrates into KRunner results.
- **Risks/study notes:** Ensure wording clearly distinguishes installed vs discoverable components.

## `sources/desktop/plasma-workspace/po/nb/plasma_runner_baloosearch.po`
- **Purpose:** KRunner file-search runner localization (Baloo indexed content).
- **Important symbols/config:** Category filters (Audio, Images, Videos, etc.), “Open Containing Folder”.
- **Dependencies/integration:** `baloosearchrunner.cpp` with indexed-search backend.
- **Risks/study notes:** Category nouns should stay consistently plural and aligned with file manager terminology.

## `sources/desktop/plasma-workspace/po/nb/plasma_runner_bookmarksrunner.po`
- **Purpose:** KRunner bookmark search/list runner localization.
- **Important symbols/config:** Query help text and trigger/list keyword “bookmarks”.
- **Dependencies/integration:** `bookmarksrunner.cpp` with browser bookmark sources.
- **Risks/study notes:** Duplicate keyword contexts (“bookmarks”) should remain identical to avoid runner confusion.

## `sources/desktop/plasma-workspace/po/nb/plasma_runner_calculatorrunner.po`
- **Purpose:** KRunner calculator runner localization.
- **Important symbols/config:** Math-expression help with operator examples, approximation label, clipboard action.
- **Dependencies/integration:** `calculatorrunner.cpp` math parser/executor surfaced in KRunner.
- **Risks/study notes:** Technical symbols in help text should remain exact; avoid localizing operators.

## `sources/desktop/plasma-workspace/po/nb/plasma_runner_kill.po`
- **Purpose:** KRunner process-termination runner localization.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word config, sorting options in UI.
- **Dependencies/integration:** `killrunner.cpp` + `killrunner_config.*` plugin settings.
- **Risks/study notes:** High-risk action; command wording should clearly indicate termination severity.

## `sources/desktop/plasma-workspace/po/nb/plasma_runner_locations.po`
- **Purpose:** KRunner location runner localization (files, network paths, URLs, email).
- **Important symbols/config:** Action labels “Open/Launch with/Go to/Send email”.
- **Dependencies/integration:** `locationrunner.cpp` path/URI dispatch in KRunner.
- **Risks/study notes:** Keep URI/path/email verbs distinct to avoid wrong action expectations.

## `sources/desktop/plasma-workspace/po/nb/plasma_runner_placesrunner.po`
- **Purpose:** KRunner runner for file-manager places.
- **Important symbols/config:** Trigger keyword `places`, list/find descriptions.
- **Dependencies/integration:** `placesrunner.cpp` uses place/bookmark metadata.
- **Risks/study notes:** Very small; low risk.

## `sources/desktop/plasma-workspace/po/nb/plasma_runner_recentdocuments.po`
- **Purpose:** KRunner recent documents runner localization.
- **Important symbols/config:** Query description and “Open Containing Folder”.
- **Dependencies/integration:** `recentdocuments.cpp` with recent-docs history source.
- **Risks/study notes:** Ensure recency wording matches launcher “Recently Used” terminology.

## `sources/desktop/plasma-workspace/po/nb/plasma_runner_services.po`
- **Purpose:** KRunner services/app launcher runner localization.
- **Important symbols/config:** Jump-list format `%1 - %2`, query help for app name/description matching.
- **Dependencies/integration:** `servicerunner.cpp` application/service lookup.
- **Risks/study notes:** PO revision is old (2018); translation likely misses newer terminology refinements.

## `sources/desktop/plasma-workspace/po/nb/plasma_runner_sessions.po`
- **Purpose:** KRunner session-management runner localization.
- **Important symbols/config:** Semicolon-separated command keywords for logout/shutdown/restart/lock/save/switch user.
- **Dependencies/integration:** `sessionrunner.cpp` dispatches privileged session actions.
- **Risks/study notes:** Keywords are command triggers; translation changes can directly affect discoverability/behavior.

## `sources/desktop/plasma-workspace/po/nb/plasma_runner_shell.po`
- **Purpose:** KRunner shell command runner localization.
- **Important symbols/config:** “Run in Terminal Window”, query help for shell syntax.
- **Dependencies/integration:** `shellrunner.cpp` command discovery/execution path.
- **Risks/study notes:** Security/usability-sensitive; ensure command-run labels are explicit.

## `sources/desktop/plasma-workspace/po/nb/plasma_runner_webshortcuts.po`
- **Purpose:** KRunner web shortcut runner localization.
- **Important symbols/config:** Template “Search %1 for %2”, DuckDuckGo bang syntax, private/incognito variants.
- **Dependencies/integration:** `webshortcutrunner.cpp` with web shortcut providers and browser launch mode.
- **Risks/study notes:** Two alternative privacy-window labels exist; verify platform/browser-appropriate exposure.

## `sources/desktop/plasma-workspace/po/nb/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Solid-color wallpaper plugin localization.
- **Important symbols/config:** Color selector label/button text.
- **Dependencies/integration:** `contents/ui/config.qml` for wallpaper config UI.
- **Risks/study notes:** Very old revision (2018), but tiny surface.

## `sources/desktop/plasma-workspace/po/nb/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Image/slideshow wallpaper plugin + CLI helper localization.
- **Important symbols/config:** Fill modes, dynamic wallpaper switching modes, slideshow order/timing, folder/image management actions, CLI error/success messages.
- **Dependencies/integration:** QML config views, `plasma-apply-wallpaperimage.cpp`, backend plugins, file item action plugin.
- **Risks/study notes:** Large mixed UI/CLI surface; validate technical terms (`fill mode`, dynamic variants, DBus/config errors) and keep consistency across desktop/lockscreen actions.

## `sources/desktop/plasma-workspace/po/nb/plasmashell.po`
- **Purpose:** Core Plasma shell localization (startup, OSDs, panel/shell actions, edit mode, bug-report/banner UX).
- **Important symbols/config:** Version banner strings, command-line options, crash/OpenGL failure messaging, many short OSD labels (audio/network/power profiles).
- **Dependencies/integration:** Central shell code (`main.cpp`, `desktopview.cpp`, `shellcorona.cpp`, `osd.cpp`, `panelview.cpp`).
- **Risks/study notes:** High-impact core module; includes potentially stale hardcoded version labels (e.g., Plasma 6.0 pre-release strings) that should be audited against current codepaths.

## `sources/desktop/plasma-workspace/po/nb/plasmashellprivateplugin.po`
- **Purpose:** Localization for private shell plugin components (calendar helpers, widget explorer, timezone selector, battery/session internals).
- **Important symbols/config:** Widget compatibility error templates, applet category names, timezone selector labels, lock settings descriptions from `.kcfg`.
- **Dependencies/integration:** Multiple subsystems (`calendar/*`, `shellprivate/*`, `timezoneselector/*`, session settings).
- **Risks/study notes:** Several `fuzzy` widget compatibility strings; this module is integration-heavy and prone to terminology drift across subsystems.

## `sources/desktop/plasma-workspace/po/nb/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` executable (run plasmoids in standalone windows).
- **Important symbols/config:** CLI options (debugger, keep-alive tray mode, shell plugin, applet args), close-window action.
- **Dependencies/integration:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Risks/study notes:** Developer/power-user facing; CLI wording should stay precise.

## `sources/desktop/plasma-workspace/po/nb/session-shortcuts-kded.po`
- **Purpose:** KDED session shortcut actions localization.
- **Important symbols/config:** Action names for logout/shutdown/reboot, with/without confirmation, logout screen action.
- **Dependencies/integration:** `main.cpp` of session-shortcuts daemon module, global shortcut registration.
- **Risks/study notes:** Action strings must align with session runner and lock/logout widget for consistent UX.

## `sources/desktop/plasma-workspace/po/nb/soliduiserver.po`
- **Purpose:** Localization for Solid UI password prompt for protected devices/resources.
- **Important symbols/config:** Single access/password prompt with `%1` placeholder.
- **Dependencies/integration:** `soliduiserver.cpp` authentication prompt path in hardware/storage access flow.
- **Risks/study notes:** Very old translation vintage (2008); wording should be reviewed for modern terminology and tone.

