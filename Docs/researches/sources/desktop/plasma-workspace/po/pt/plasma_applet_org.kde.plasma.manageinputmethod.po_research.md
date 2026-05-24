# Research: sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012941-3f79491bf80d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/pt/klipper.po`
- **Purpose:** Portuguese localization for Klipper (clipboard manager) UI, settings, actions, and QML clipboard popup flows.
- **Important symbols/config:** Covers `klipper.kcfg` options (history size, sync selection/clipboard, image handling), action/command editing placeholders (`%s`, `%0..%9`), and many `@info/@action` context-specific strings.
- **Dependencies/integration:** Bound to `configdialog.cpp`, `historymodel.cpp`, `klipper.cpp`, and declarative QML files (`ClipboardMenu.qml`, `BarcodePage.qml`, etc.); consumed by KI18n at runtime.
- **Risks/study notes:** Multiple `fuzzy` and empty `msgstr` entries indicate incomplete PT coverage for newer QR/starred/history UX; old removed strings (`#~`) show feature churn (window exclusion, legacy prompts).

## `sources/desktop/plasma-workspace/po/pt/krdb.po`
- **Purpose:** PT localization for `krdb` (very small surface).
- **Important symbols/config:** Single formatted header string generated in `krdb.cpp:262`.
- **Dependencies/integration:** Used when krdb writes KDE-generated config/script headers.
- **Risks/study notes:** Minimal risk; translation is old but scope is tiny.

## `sources/desktop/plasma-workspace/po/pt/krunner.po`
- **Purpose:** Portuguese strings for KRunner app and QML interface.
- **Important symbols/config:** CLI option descriptions (`-c`, replace instance, plugin filtering/listing), query placeholder text, configure/pin/recent queries actions.
- **Dependencies/integration:** `main.cpp`, `view.cpp`, and `qml/RunCommand.qml`.
- **Risks/study notes:** Some newer plugin-related strings are untranslated; PO revision (2022) lags 2026 POT.

## `sources/desktop/plasma-workspace/po/pt/ksmserver.po`
- **Purpose:** PT localization for Plasma session manager (logout/startup/session restore notifications).
- **Important symbols/config:** Startup access checks, lock-screen mode flags, XSMP description, resource exhaustion warnings in `server.cpp`.
- **Dependencies/integration:** `main.cpp`, `logout.cpp`, `server.cpp`; surfaced during login/logout/session restore.
- **Risks/study notes:** Several recent reliability/resource messages are untranslated; translator metadata fields are empty.

## `sources/desktop/plasma-workspace/po/pt/libkicker.po`
- **Purpose:** Portuguese strings for Kicker/launcher models and actions.
- **Important symbols/config:** Application actions (pin, add to panel, uninstall), recent usage buckets (apps/files/folders/places), system power/session entries.
- **Dependencies/integration:** `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `recentusagemodel.cpp`, `systementry.cpp`.
- **Risks/study notes:** Newer labels (places/folders and some “forget” variants) have fuzzy/untranslated status; impacts launcher polish.

## `sources/desktop/plasma-workspace/po/pt/libkworkspace.po`
- **Purpose:** PT localization for display/session naming in libkworkspace.
- **Important symbols/config:** Session location formatting (`TTY`, remote X login, `%1 (%2)` patterns).
- **Dependencies/integration:** `kdisplaymanager.cpp`; shown in session switch/login contexts.
- **Risks/study notes:** Small, stable file; low translation risk.

## `sources/desktop/plasma-workspace/po/pt/libnotificationmanager.po`
- **Purpose:** Portuguese core notification/job-progress text shared by notification UI.
- **Important symbols/config:** Pluralized copy/move progress templates and unread-notification summary titles.
- **Dependencies/integration:** `job_p.cpp`, `jobsmodel.cpp`, `notifications.cpp`.
- **Risks/study notes:** Unread notification summary/action strings are empty in PT; user-facing DND summary may fall back to source language.

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** PT strings for Activity Bar applet.
- **Important symbols/config:** “Switch to activity %1”, context menu entries for Activity Manager and configuration.
- **Dependencies/integration:** `qml/main.qml`.
- **Risks/study notes:** One menu item untranslated; otherwise small surface.

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Portuguese localization for Analog Clock applet configuration and tooltip.
- **Important symbols/config:** Appearance/general options (seconds hand, timezone), tooltip format with current time/date.
- **Dependencies/integration:** `qml/config*.qml`, `qml/main.qml`.
- **Risks/study notes:** Functional strings are mostly stable; huge spell-extra list is maintenance-heavy noise but not runtime-critical.

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** PT strings for global application menu applet.
- **Important symbols/config:** Search field labels, appearance toggles (single button/full menu/cross-screen behavior).
- **Dependencies/integration:** `appmenumodel.cpp`, `qml/configGeneral.qml`, `qml/MenuDelegate.qml`.
- **Risks/study notes:** “Show menus for apps on different screens” remains untranslated.

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Portuguese strings for compact calendar applet settings.
- **Important symbols/config:** Week numbers and compact icon content selection.
- **Dependencies/integration:** `qml/configGeneral.qml`.
- **Risks/study notes:** Old PO revision but very small/stable option set.

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** PT strings for clipboard applet shell entry points (title/empty/clear/configure).
- **Important symbols/config:** Minimal top-level menu actions.
- **Dependencies/integration:** `qml/main.qml`; works alongside Klipper localization.
- **Risks/study notes:** Many richer strings moved to obsolete `#~` entries, indicating logic/UI migration to other PO domains.

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Portuguese localization for removable-device notifier actions and status/error flows.
- **Important symbols/config:** Mount/eject/remove/repair/check actions, auth failures, busy-device diagnostics, and device status messages.
- **Dependencies/integration:** C++ action handlers (`mountaction`, `checkaction`, `messageinfo`) and QML device list UI.
- **Risks/study notes:** Many new filesystem-check/repair and authorization strings are untranslated/fuzzy; high visible impact in error paths.

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** PT localization for digital clock/calendar popup and extensive configuration UI.
- **Important symbols/config:** Time/date format controls, timezone management, DND-style timezone missing warnings, “Copy to Clipboard”, add-ons list, Qt6 doc link.
- **Dependencies/integration:** Multiple QML files plus plugin C++ (`timezonemodel`, `clipboardmenu`).
- **Risks/study notes:** Several new strings (timezone missing, offset phrases, button labels) are fuzzy/empty; potential mixed-language UX.

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** PT strings for icon widget file operations and properties dialogs.
- **Important symbols/config:** Error reporting for widget-folder creation/copy and “Open Containing Folder”.
- **Dependencies/integration:** `iconapplet.cpp`, `qml/main.qml`.
- **Risks/study notes:** Very old PO revision; small surface so low risk.

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** PT localization for lock/logout widget actions.
- **Important symbols/config:** Action catalog from `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate), plus availability label.
- **Dependencies/integration:** QML config and JS action metadata.
- **Risks/study notes:** Several key user-facing labels are fuzzy or empty (“Log out”, tooltip strings).

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** PT strings for virtual keyboard/input method control applet.
- **Important symbols/config:** States (`unavailable/disabled/visible`) and behavior toggles (“show on non-mouse input”, “show with all input devices”).
- **Dependencies/integration:** `qml/main.qml`, system settings module launch.
- **Risks/study notes:** New mode labels are fuzzy; could confuse input-mode behavior.

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Portuguese localization for media controller widget.
- **Important symbols/config:** Transport controls, playback rate strings, shuffle/repeat, player selection policy.
- **Dependencies/integration:** `ExpandedRepresentation.qml`, `main.qml`; likely MPRIS-backed UI.
- **Risks/study notes:** Some new playback-rate and player-selection labels are untranslated/fuzzy.

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** PT localization for notifications applet (full UI + job progress).
- **Important symbols/config:** DND presets, notification/job summaries, action menus, reply field, speed chart, global shortcuts text.
- **Dependencies/integration:** QML components and helper C++ (`filemenu.cpp`, `globalshortcuts.cpp`).
- **Risks/study notes:** Generally fresh (2026) and complete; check fuzzy `%3 of %2` job-progress placeholder changes for correctness.

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** PT strings for system monitor widget wrapper.
- **Important symbols/config:** Config tabs and “Open System Monitor…” action.
- **Dependencies/integration:** `package/contents/ui/main.qml` and config pages.
- **Risks/study notes:** One sensor format string appears untranslated (`%1: %2`).

## `sources/desktop/plasma-workspace/po/pt/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Portuguese localization for System Tray and its configuration UX.
- **Important symbols/config:** Visibility policies, icon sizing/spacing/direction, risk warnings for disabling tray entries (clipboard/notifications), category labels.
- **Dependencies/integration:** Multiple tray QML views (`ConfigGeneral.qml`, `ExpandedRepresentation.qml`, etc.).
- **Risks/study notes:** Many newer safety/tooling strings are untranslated or fuzzy; this file has high configuration-surface impact.

## `sources/desktop/plasma-workspace/po/pt/plasma_containmentactions_applauncher.po`
- **Purpose:** PT strings for containment action plugin that opens app launcher.
- **Important symbols/config:** Single checkbox “Show applications by name” and plugin config title.
- **Dependencies/integration:** `config.ui`, `launch.cpp`.
- **Risks/study notes:** Small and stable.

## `sources/desktop/plasma-workspace/po/pt/plasma_containmentactions_contextmenu.po`
- **Purpose:** Portuguese localization for desktop context menu containment actions.
- **Important symbols/config:** Actions for KRunner, terminal, lock/logout screen, display configuration, separators/sections.
- **Dependencies/integration:** `menu.cpp`.
- **Risks/study notes:** Some newer action labels are fuzzy/untranslated.

## `sources/desktop/plasma-workspace/po/pt/plasma_containmentactions_switchwindow.po`
- **Purpose:** PT strings for window-switch containment action.
- **Important symbols/config:** Display mode radio options (all windows, per desktop submenu, current desktop).
- **Dependencies/integration:** `config.ui`, `switch.cpp`.
- **Risks/study notes:** Very old translation date; terminology may lag current Plasma wording.

## `sources/desktop/plasma-workspace/po/pt/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Portuguese strings for look-and-feel package (logout/splash/lock-related shell UI).
- **Important symbols/config:** Timed shutdown/restart/logout text, update-aware actions, firmware/boot-loader notices, short button labels with accelerators.
- **Dependencies/integration:** `contents/logout/Logout.qml`, `contents/splash/Splash.qml`.
- **Risks/study notes:** New update-action labels and some firmware text are fuzzy/empty; high-visibility power-session UX.

## `sources/desktop/plasma-workspace/po/pt/plasma_runner_appstream.po`
- **Purpose:** PT localization for AppStream runner (discover non-installed components).
- **Important symbols/config:** Query help text and “Get %1…” action.
- **Dependencies/integration:** `appstreamrunner.cpp` within KRunner plugins.
- **Risks/study notes:** Small and straightforward.

## `sources/desktop/plasma-workspace/po/pt/plasma_runner_baloosearch.po`
- **Purpose:** Portuguese strings for Baloo file search runner.
- **Important symbols/config:** Category nouns (Audio, Images, Videos, etc.) and “Open Containing Folder”.
- **Dependencies/integration:** `baloosearchrunner.cpp` + Baloo indexing backend.
- **Risks/study notes:** Translator metadata empty; at least one category marked fuzzy.

## `sources/desktop/plasma-workspace/po/pt/plasma_runner_bookmarksrunner.po`
- **Purpose:** PT localization for browser bookmarks runner.
- **Important symbols/config:** Trigger keyword `bookmarks`, list-all action, query description.
- **Dependencies/integration:** `bookmarksrunner.cpp`.
- **Risks/study notes:** Old translation but low complexity.

## `sources/desktop/plasma-workspace/po/pt/plasma_runner_calculatorrunner.po`
- **Purpose:** Portuguese strings for calculator runner.
- **Important symbols/config:** Query syntax hint, clipboard action, approximation label.
- **Dependencies/integration:** `calculatorrunner.cpp`.
- **Risks/study notes:** New help line (“Enter a common math function”) is untranslated.

## `sources/desktop/plasma-workspace/po/pt/plasma_runner_kill.po`
- **Purpose:** PT localization for process-kill runner and its config UI.
- **Important symbols/config:** Actions (`SIGTERM`, `SIGKILL`), trigger word `kill`, sort modes (`CPU usage` variants), config labels.
- **Dependencies/integration:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Risks/study notes:** One tooltip translation seems semantically off (“not sure…”); verify intent in UI.

## `sources/desktop/plasma-workspace/po/pt/plasma_runner_locations.po`
- **Purpose:** Portuguese strings for file/network/web location runner.
- **Important symbols/config:** Actions for open/launch/go/email based on matched URI/path.
- **Dependencies/integration:** `locationrunner.cpp`.
- **Risks/study notes:** Stable legacy runner text, low risk.

## `sources/desktop/plasma-workspace/po/pt/plasma_runner_placesrunner.po`
- **Purpose:** PT localization for Places runner.
- **Important symbols/config:** Trigger keyword `places`, list and search descriptions.
- **Dependencies/integration:** `placesrunner.cpp` and file manager places model.
- **Risks/study notes:** Small, old but stable.

## `sources/desktop/plasma-workspace/po/pt/plasma_runner_recentdocuments.po`
- **Purpose:** PT strings for recent documents runner.
- **Important symbols/config:** Query description and “Open Containing Folder”.
- **Dependencies/integration:** `recentdocuments.cpp`.
- **Risks/study notes:** Minimal surface.

## `sources/desktop/plasma-workspace/po/pt/plasma_runner_services.po`
- **Purpose:** Portuguese localization for application/service runner.
- **Important symbols/config:** Jump-list result formatting `%1 - %2`, app/name-description query hint.
- **Dependencies/integration:** `servicerunner.cpp`.
- **Risks/study notes:** Mostly stable; obsolete entries indicate prior scope trimming.

## `sources/desktop/plasma-workspace/po/pt/plasma_runner_sessions.po`
- **Purpose:** PT localization for session-control runner commands.
- **Important symbols/config:** Trigger keywords for logout/shutdown/restart/lock/save/switch user; command display labels.
- **Dependencies/integration:** `sessionrunner.cpp`, session manager/power backend actions.
- **Risks/study notes:** Some newer keyword expansions and descriptions are fuzzy; command discoverability may degrade.

## `sources/desktop/plasma-workspace/po/pt/plasma_runner_shell.po`
- **Purpose:** Portuguese strings for shell command runner.
- **Important symbols/config:** “Run in Terminal Window”, query syntax guidance, “Run %1”.
- **Dependencies/integration:** `shellrunner.cpp`.
- **Risks/study notes:** Legacy obsolete strings show removed run-as-user UI; current scope is clean.

## `sources/desktop/plasma-workspace/po/pt/plasma_runner_webshortcuts.po`
- **Purpose:** PT localization for web shortcut runner (including DuckDuckGo bangs).
- **Important symbols/config:** `Search %1 for %2`, private/incognito variants, query help description.
- **Dependencies/integration:** `webshortcutrunner.cpp`, browser invocation behavior.
- **Risks/study notes:** Stable and mostly complete.

## `sources/desktop/plasma-workspace/po/pt/plasma_wallpaper_org.kde.color.po`
- **Purpose:** PT strings for solid-color wallpaper plugin.
- **Important symbols/config:** Color picker labels.
- **Dependencies/integration:** `contents/ui/config.qml`.
- **Risks/study notes:** Very old translation; terminology style may differ from newer files.

## `sources/desktop/plasma-workspace/po/pt/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Portuguese localization for image/slideshow/dynamic wallpaper plugin and CLI setter.
- **Important symbols/config:** Positioning/fill modes, dynamic switching policies (light/dark/day-night), folder/image management actions, CLI `fill mode` and error messages.
- **Dependencies/integration:** QML config/components, `plasma-apply-wallpaperimage.cpp`, file item action plugin, image backend/slideshow package.
- **Risks/study notes:** Many new UI strings are fuzzy/untranslated; verify placeholder correctness in CLI errors and action menus.

## `sources/desktop/plasma-workspace/po/pt/plasmashell.po`
- **Purpose:** Core Plasma Shell PT localization (desktop/panel shell, OSD, startup errors, edit mode, bug banner).
- **Important symbols/config:** Version banner labels, bug-report/help actions, OSD events (audio/network/power profiles), panel warnings, global shell actions.
- **Dependencies/integration:** `desktopview.cpp`, `shellcorona.cpp`, `panelview.cpp`, `osd.cpp`, `main.cpp`.
- **Risks/study notes:** Multiple new strings are fuzzy/untranslated; includes hardcoded preview-version labels and high-visibility status messages.

## `sources/desktop/plasma-workspace/po/pt/plasmashellprivateplugin.po`
- **Purpose:** PT strings for private shell plugin utilities (widget explorer, calendar helpers, timezone selector, session models).
- **Important symbols/config:** Widget category taxonomy, install/download flows, compatibility warning templates, calendar navigation labels, timezone selector controls.
- **Dependencies/integration:** `widgetexplorer.cpp`, `plasmaappletitemmodel.cpp`, `calendar/qml/*`, `timezoneselector/TimezoneSelector.qml`, session kcfg.
- **Risks/study notes:** Many category/selector/compatibility strings are untranslated; could heavily affect widget browser UX.

## `sources/desktop/plasma-workspace/po/pt/soliduiserver.po`
- **Purpose:** Portuguese localization for Solid UI server prompts.
- **Important symbols/config:** Password-required prompt for device/resource access.
- **Dependencies/integration:** `soliduiserver.cpp` device interaction notifications.
- **Risks/study notes:** Small scope; old translation but low churn.

