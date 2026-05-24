# Research: sources/desktop/plasma-workspace/po/tg/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-013051-48f11749a855`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/tg/klipper.po`
- **Purpose:** Tajik localization for Klipper (clipboard manager), covering config dialogs, history UI, action/command editing, QML clipboard menu, and `klipper.kcfg` option text.
- **Important symbols/config:** Selection vs clipboard sync, history retention/size, action popup timeout, regex-based actions, command output modes (`Ignore`/`Replace`/`Append`), shortcuts, QR-code actions.
- **Integration/risks/study notes:** Tied to C++ (`configdialog.cpp`, `historymodel.cpp`, `klipper.cpp`) and QML delegates; many empty/fuzzy entries and old `PO-Revision-Date` vs 2026 POT suggest incomplete coverage and potential mixed-language UX.

## `sources/desktop/plasma-workspace/po/tg/krdb.po`
- **Purpose:** Localization for `krdb` text written into generated GTK/Plasma integration config comments.
- **Important symbols/config:** Main active string is file header text `# created by KDE Plasma, %1`.
- **Integration/risks/study notes:** Very small surface area; older richer comment block is obsolete; low runtime risk but translation completeness appears minimal.

## `sources/desktop/plasma-workspace/po/tg/krunner.po`
- **Purpose:** Tajik strings for KRunner shell app (CLI options + QML command UI).
- **Important symbols/config:** CLI flags for clipboard query, background start, plugin filtering/listing, query input; UI actions like Configure/Pin/Recent Queries.
- **Integration/risks/study notes:** Bridges `main.cpp` and `qml/RunCommand.qml`; many newer strings untranslated, so command/help UX likely partially English.

## `sources/desktop/plasma-workspace/po/tg/ksmserver.po`
- **Purpose:** Localization for Plasma session manager (login/logout lifecycle and startup diagnostics).
- **Important symbols/config:** Access checks, startup failure messages, XSMP description, options for restore/remote/locked/no-lockscreen, session-resource exhaustion notifications.
- **Integration/risks/study notes:** Connected to `main.cpp`, `logout.cpp`, `server.cpp`; untranslated fault/error strings can reduce clarity in critical session-failure paths.

## `sources/desktop/plasma-workspace/po/tg/libkicker.po`
- **Purpose:** Localization for launcher/menu backend library (apps, favorites, recents, system actions).
- **Important symbols/config:** Action menu entries (pin, desktop, panel), root/recent usage models, power/session verbs, “show KRunner”, “forget” actions.
- **Integration/risks/study notes:** Used by kickoff/kicker-style menus via model classes; untranslated/fuzzy newer entries may create inconsistent navigation labels.

## `sources/desktop/plasma-workspace/po/tg/libkworkspace.po`
- **Purpose:** Tajik strings for display/session labeling in `kdisplaymanager`.
- **Important symbols/config:** Session location/state phrases (`TTY login`, `Unused`, remote X login, `%1 (%2)` formatters).
- **Integration/risks/study notes:** Small but user-visible in multi-session/switch-user contexts; minor fuzzy markers indicate wording may need cleanup.

## `sources/desktop/plasma-workspace/po/tg/libnotificationmanager.po`
- **Purpose:** Core notification/job-progress localization for notification backend models.
- **Important symbols/config:** File/item count pluralization, job summaries, unread notification aggregates, “Show Notifications”.
- **Integration/risks/study notes:** Shared by notifications UI and job tracking; several empty plural translations are a correctness risk for counts and summaries.

## `sources/desktop/plasma-workspace/po/tg/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock applet localization.
- **Important symbols/config:** Appearance/general options, show seconds hand, show time zone, tooltip with current time/date.
- **Integration/risks/study notes:** Simple QML config surface; mostly translated but some newer tooltip text remains untranslated.

## `sources/desktop/plasma-workspace/po/tg/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Global app menu applet localization.
- **Important symbols/config:** Search field labels, single-button mode, full menu toggle, cross-screen menu display.
- **Integration/risks/study notes:** Connected to app menu model/QML delegates; several core strings still empty.

## `sources/desktop/plasma-workspace/po/tg/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Removable-device notifier localization (mount/eject/repair/check flows).
- **Important symbols/config:** Device actions, authorization failures, busy-device diagnostics, repair status messages, popup/group filters.
- **Integration/risks/study notes:** Integrates action classes + QML device list; many operational/error strings are untranslated/fuzzy, risky for troubleshooting and safe-removal guidance.

## `sources/desktop/plasma-workspace/po/tg/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Digital clock/calendar/time-zone applet localization.
- **Important symbols/config:** Date/time display modes, seconds policy, timezone list/switching, calendar add-ons, custom date format docs link, tooltip/warning when timezone unset.
- **Integration/risks/study notes:** Spans multiple QML pages and plugin helpers (`timezonemodel`, clipboard menu); large untranslated area in new UX features (manual font, timezone switching hints).

## `sources/desktop/plasma-workspace/po/tg/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for desktop icon applet operations.
- **Important symbols/config:** Error messages for widget-folder/file creation, properties, open containing folder.
- **Integration/risks/study notes:** C++/QML mixed; mostly translated and low complexity.

## `sources/desktop/plasma-workspace/po/tg/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Lock/logout widget localization for quick session power actions.
- **Important symbols/config:** Action catalog in `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate) and related tooltips.
- **Integration/risks/study notes:** Used in panel widgets; many newly phrased strings still empty/fuzzy, affecting action clarity.

## `sources/desktop/plasma-workspace/po/tg/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Frontend notification plasmoid localization (notification cards + transfer jobs + DND controls).
- **Important symbols/config:** Reply field, copy/select context menu, elapsed/remaining time labels, job details/speed, clear history, DND schedules, global shortcut labels.
- **Integration/risks/study notes:** Depends on libnotificationmanager semantics; partial translation and empty plurals can break consistency in high-frequency UI.

## `sources/desktop/plasma-workspace/po/tg/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** System tray plasmoid localization, including tray item visibility policy and panel icon behavior.
- **Important symbols/config:** Visibility modes (relevant/always/popup/disabled), icon size/spacing/direction, category grouping, risk warnings for disabling clipboard/notifications.
- **Integration/risks/study notes:** QML-heavy settings with safety messaging; many important explanatory texts untranslated.

## `sources/desktop/plasma-workspace/po/tg/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for desktop containment action plugin that launches applications.
- **Important symbols/config:** Option to show applications by name; plugin configuration title.
- **Integration/risks/study notes:** Small plugin surface; some strings still empty.

## `sources/desktop/plasma-workspace/po/tg/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop right-click contextual menu actions.
- **Important symbols/config:** KRunner, terminal, lock/logout screen, display configuration, wallpaper/other action placeholders.
- **Integration/risks/study notes:** Connected to containment context menu plugin; core actions mostly present, but some fuzzy remnants indicate wording drift.

## `sources/desktop/plasma-workspace/po/tg/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for “switch window” containment action plugin.
- **Important symbols/config:** Modes for listing windows (flat/by desktop/current desktop), labels for all desktops/windows.
- **Integration/risks/study notes:** Compact and largely translated; low risk.

## `sources/desktop/plasma-workspace/po/tg/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Look-and-feel package localization, mainly logout/reboot/shutdown screen and splash text.
- **Important symbols/config:** Timed countdown variants, update-and-restart/shutdown actions, firmware/bootloader restart hints, multi-user warning text.
- **Integration/risks/study notes:** Critical power/session UX; several new update-related strings untranslated and one fuzzy firmware wording change.

## `sources/desktop/plasma-workspace/po/tg/plasma_runner_appstream.po`
- **Purpose:** KRunner AppStream runner localization (discover non-installed software).
- **Important symbols/config:** Query help text and “Get %1…” action.
- **Integration/risks/study notes:** Minimal plugin vocabulary; mostly translated except fuzzy punctuation variant.

## `sources/desktop/plasma-workspace/po/tg/plasma_runner_bookmarksrunner.po`
- **Purpose:** KRunner bookmarks runner localization.
- **Important symbols/config:** Keyword `bookmarks`, listing behavior, query-match description.
- **Integration/risks/study notes:** Small stable plugin; one translation line reads awkward (“hide list”) and may need linguistic review.

## `sources/desktop/plasma-workspace/po/tg/plasma_runner_calculatorrunner.po`
- **Purpose:** KRunner calculator runner localization.
- **Important symbols/config:** Math expression help text (includes `!` now), “Copy to Clipboard”, approximation label, hint about math functions.
- **Integration/risks/study notes:** Functional text mostly present; updated operator description is partially fuzzy and should be reviewed for accuracy.

## `sources/desktop/plasma-workspace/po/tg/plasma_runner_locations.po`
- **Purpose:** KRunner locations runner localization (files/dirs/URLs/email-like targets).
- **Important symbols/config:** Actions: open, launch with app, go to, send email.
- **Integration/risks/study notes:** Core runner seems translated and coherent; low risk.

## `sources/desktop/plasma-workspace/po/tg/plasma_runner_placesrunner.po`
- **Purpose:** KRunner places runner localization (file manager places).
- **Important symbols/config:** Keyword `places`, list-all and search descriptions.
- **Integration/risks/study notes:** Very small scope; likely stable and low-risk.

## `sources/desktop/plasma-workspace/po/tg/plasma_runner_recentdocuments.po`
- **Purpose:** KRunner recent documents runner localization.
- **Important symbols/config:** Query description and “Open Containing Folder”.
- **Integration/risks/study notes:** Minimal plugin text; appears mostly translated.

## `sources/desktop/plasma-workspace/po/tg/plasma_runner_services.po`
- **Purpose:** KRunner services/app launcher runner localization.
- **Important symbols/config:** Match-by-name/description text and jump-list result format `%1 - %2`.
- **Integration/risks/study notes:** Core functionality text present; some old obsolete entries suggest historical scope changes.

## `sources/desktop/plasma-workspace/po/tg/plasma_runner_sessions.po`
- **Purpose:** KRunner session-control runner localization (logout/power/restart/lock/save/switch user).
- **Important symbols/config:** Command keywords (semicolon-separated), action descriptions, displayed command labels.
- **Integration/risks/study notes:** Security/power-sensitive actions; many active strings remain untranslated, which can impair command discoverability.

## `sources/desktop/plasma-workspace/po/tg/plasma_runner_shell.po`
- **Purpose:** KRunner shell command runner localization.
- **Important symbols/config:** “Run in Terminal Window”, command matching description, “Run %1”.
- **Integration/risks/study notes:** Small but critical command UX; key help strings are untranslated.

## `sources/desktop/plasma-workspace/po/tg/plasma_runner_webshortcuts.po`
- **Purpose:** KRunner web shortcuts runner localization.
- **Important symbols/config:** “Search %1 for %2”, provider query description, DuckDuckGo bang syntax hint, private/incognito actions.
- **Integration/risks/study notes:** New privacy/bang features are untranslated; baseline search strings are translated.

## `sources/desktop/plasma-workspace/po/tg/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Solid-color wallpaper plugin localization.
- **Important symbols/config:** Color selector labels.
- **Integration/risks/study notes:** Tiny and stable; low risk.

## `sources/desktop/plasma-workspace/po/tg/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Image/slideshow wallpaper plugin + CLI tool localization.
- **Important symbols/config:** Positioning/fill modes, dynamic light/dark/day-night switching, slide order/timer/folders, add/get/select controls, CLI errors/success for `plasma-apply-wallpaperimage`.
- **Integration/risks/study notes:** Broad integration across QML, backend, file actions, command-line utility; many new strings untranslated/fuzzy, especially dynamic wallpaper and error-handling paths.

## `sources/desktop/plasma-workspace/po/tg/plasmashell.po`
- **Purpose:** Core Plasma shell localization (desktop/panel shell UI, OSDs, startup errors, global actions).
- **Important symbols/config:** Version/preview banner controls, edit mode toggles, shell CLI options, OSD statuses (audio/network/power/touchpad), panel config visibility, “Show Desktop”, activity/task actions.
- **Integration/risks/study notes:** Highest-impact file with wide module touchpoints (`desktopview`, `main`, `osd`, `panelview`, `shellcorona`); many modern Plasma 6 strings are untranslated, causing mixed-language shell UX.

## `sources/desktop/plasma-workspace/po/tg/soliduiserver.po`
- **Purpose:** Localization for Solid UI server device-auth prompts.
- **Important symbols/config:** Password request text for accessing protected device `%1`.
- **Integration/risks/study notes:** Small, security-relevant prompt surface; active string is translated, low risk.

