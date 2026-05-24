# Research: sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012708-cc229af62cf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/az/kio_desktop.po`
- **Purpose:** Azerbaijani localization for KIO Desktop plugin UI text.
- **Important symbols/config:** Single active string from `kio_desktop.cpp:172` (`"Desktop Folder"`), standard PO header (`Plural-Forms: nplurals=2`).
- **Dependencies/integration:** Loaded by KDE i18n at runtime for the `kio_desktop` domain.
- **Risks/study notes:** Very low complexity; verify capitalization consistency with other folder labels.

## `sources/desktop/plasma-workspace/po/az/klipper.po`
- **Purpose:** Main Azerbaijani translation set for Klipper (clipboard manager), covering C++ dialogs and QML applet UI.
- **Important symbols/config:** Large set of `msgctxt`/plural entries, `klipper.kcfg` option labels/tooltips, action-pattern/command editing strings, history/starred-item flows.
- **Dependencies/integration:** Integrates with Klipper core (`configdialog.cpp`, `historymodel.cpp`, `klipper.cpp`) plus declarative UI (`declarative/qml/*`).
- **Risks/study notes:** Contains untranslated/fuzzy entries (e.g., some QR/star/history labels) and old obsolete strings; high regression risk in UX clarity if placeholders/contexts are mistranslated.

## `sources/desktop/plasma-workspace/po/az/krdb.po`
- **Purpose:** Localization for KRDB-generated header comment text.
- **Important symbols/config:** One multiline format string with `%1` timestamp/version placeholder.
- **Dependencies/integration:** Used when KDE writes resource database data/comments.
- **Risks/study notes:** Placeholder preservation is critical; otherwise minimal functional risk.

## `sources/desktop/plasma-workspace/po/az/krunner.po`
- **Purpose:** Azerbaijani translations for KRunner executable and RunCommand QML shell.
- **Important symbols/config:** CLI option descriptions (`-c`, plugin filtering/listing), UI commands (`Configure`, `Pin`, `Recent Queries`).
- **Dependencies/integration:** Bound to `main.cpp`, `view.cpp`, and `qml/RunCommand.qml`.
- **Risks/study notes:** Query/placeholder strings must stay concise; check consistency between command-line and UI terminology.

## `sources/desktop/plasma-workspace/po/az/ksmserver.po`
- **Purpose:** Session manager/logout flow localization (ksmserver).
- **Important symbols/config:** Startup error diagnostics, session restoration/resource exhaustion notifications, lock/remote/restore mode options.
- **Dependencies/integration:** Used in `main.cpp`, `logout.cpp`, `server.cpp` for runtime notices and CLI docs.
- **Risks/study notes:** High user-impact messages; ensure technical wording (read/write access, resource exhaustion) remains accurate.

## `sources/desktop/plasma-workspace/po/az/libkicker.po`
- **Purpose:** Localization for kickoff/kicker models and action lists (favorites, recent items, power/session actions).
- **Important symbols/config:** App/file/folder forget actions, root model section titles, system actions, “pin/add to panel/task manager” entries.
- **Dependencies/integration:** Used by menu models (`appsmodel`, `recentusagemodel`, `rootmodel`, `systementry`).
- **Risks/study notes:** Some fuzzy entries remain (places/folder forget variants); taxonomy consistency matters across launcher views.

## `sources/desktop/plasma-workspace/po/az/libkmpris.po`
- **Purpose:** Localization for MPRIS service/global media shortcuts.
- **Important symbols/config:** Shortcut names for play/pause/next/previous, seek ±5s/±30s, volume up/down.
- **Dependencies/integration:** Consumed in `kded/mprisservice.cpp`.
- **Risks/study notes:** Several seek strings marked fuzzy; shortcut labels should remain short and action-specific.

## `sources/desktop/plasma-workspace/po/az/libkworkspace.po`
- **Purpose:** Localization for display manager/session listing labels.
- **Important symbols/config:** Session descriptors (`TTY login`, `Unused`, remote X login, `%1 (%2)` composites).
- **Dependencies/integration:** Used by `kdisplaymanager.cpp` session enumeration UI.
- **Risks/study notes:** Placeholder ordering must match source semantics to avoid wrong user/session pairing.

## `sources/desktop/plasma-workspace/po/az/libnotificationmanager.po`
- **Purpose:** Core notification/job progress text localization.
- **Important symbols/config:** Job copy progress plural patterns, unread notification summaries, Do Not Disturb summary, crash notice.
- **Dependencies/integration:** Shared by notification backend models (`abstractnotificationsmodel`, `jobsmodel`, `notifications.cpp`).
- **Risks/study notes:** Plural and `%1/%2/%3` order is sensitive; mistranslation can corrupt progress readability.

## `sources/desktop/plasma-workspace/po/az/oom_notifier.po`
- **Purpose:** Out-of-memory notifier localization.
- **Important symbols/config:** OOM-killed app/service messages and “Restart Application” action.
- **Dependencies/integration:** Used by `module.cpp` for kernel OOM event notifications.
- **Risks/study notes:** Messaging should stay clear and non-alarmist; typo-level language quality affects trust in critical alerts.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Activity bar applet localization.
- **Important symbols/config:** “Switch to activity %1”, “Show Activity Manager”, “Configure Activities”.
- **Dependencies/integration:** Used in activity bar QML context menu and action wiring.
- **Risks/study notes:** `%1` (activity name/index) placeholder correctness is key.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock applet localization.
- **Important symbols/config:** Appearance/general settings, seconds hand/timezone toggles, tooltip with time/date placeholders.
- **Dependencies/integration:** Used by applet config and main tooltip QML.
- **Risks/study notes:** Tooltip formatting must preserve both `%1` and `%2`.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** AppMenu applet localization.
- **Important symbols/config:** Search labels, single-button/full-menu toggles, multi-screen menu option.
- **Dependencies/integration:** Bound to appmenu model and config QML.
- **Risks/study notes:** One untranslated string (“Show menus for apps on different screens”); should be completed.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Calendar applet configuration localization.
- **Important symbols/config:** Week numbers, compact icon content mode, calendar version label.
- **Dependencies/integration:** Used in calendar applet config QML.
- **Risks/study notes:** “week number/day” phrasing should be reviewed for semantic accuracy.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Camera usage indicator applet localization.
- **Important symbols/config:** Device status states (Active/Idle/Error/Creating/etc.), plural camera-in-use tooltip.
- **Dependencies/integration:** Used in camera indicator main/full representation QML.
- **Risks/study notes:** Plural forms and status terms should stay short for tray UI constraints.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Clipboard applet top-level localization (separate from full Klipper domain).
- **Important symbols/config:** Main status text, clear history, configure action.
- **Dependencies/integration:** Used by `qml/main.qml` for tray popup shell.
- **Risks/study notes:** Small file; ensure terms match `klipper.po` for consistency.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Removable device notifier localization.
- **Important symbols/config:** Mount/eject/repair/check actions, authorization errors, busy-device diagnostics, device list section labels.
- **Dependencies/integration:** Integrates with action classes (`mountaction`, `checkaction`) and notifier QML UI.
- **Risks/study notes:** Multiple empty/fuzzy strings and technical error cases; high UX risk during safe-remove/repair flows.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Large localization set for digital clock applet, calendar popup, timezone management.
- **Important symbols/config:** Time/date display modes, timezone switching, event actions, custom format docs link, tooltip texts, clipboard date formats.
- **Dependencies/integration:** Used across many QML files plus plugin C++ helpers (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Risks/study notes:** Some new offset strings are untranslated; very high placeholder/plural sensitivity.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Icon widget applet localization.
- **Important symbols/config:** Error messages for widget folder/file creation, properties/open-containing-folder actions.
- **Dependencies/integration:** Used by `iconapplet.cpp` and `qml/main.qml`.
- **Risks/study notes:** File-operation error wording should stay explicit for troubleshooting.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Lock/logout quick-actions applet localization.
- **Important symbols/config:** Action metadata in `data.js` (lock/switch user/shutdown/restart/logout/sleep/hibernate), config availability label.
- **Dependencies/integration:** Drives action labels/tooltips shown in widget UI.
- **Risks/study notes:** Contains untranslated and fuzzy entries; action capitalization/style should be normalized.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Virtual keyboard/input-method applet localization.
- **Important symbols/config:** States (unavailable/disabled/visible), show behavior modes, settings entry.
- **Dependencies/integration:** Used in manage-input-method QML.
- **Risks/study notes:** Two fuzzy strings for new visibility policies; important for touchscreen UX clarity.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller widget localization.
- **Important symbols/config:** Playback controls, repeat/shuffle, rate labels, tray tooltip interaction hints.
- **Dependencies/integration:** Used in compact/expanded media controller QML tied to MPRIS players.
- **Risks/study notes:** Tooltip multiline readability and action consistency (play/pause/stop/open/quit) are key.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Notifications applet UI localization (history, jobs, reply, DND controls).
- **Important symbols/config:** Relative-time strings, transfer/job details, notification actions, DND duration presets, global shortcut labels.
- **Dependencies/integration:** Covers many QML components and C++ helpers (`filemenu.cpp`, `globalshortcuts.cpp`).
- **Risks/study notes:** Several fuzzy progress strings; placeholder index changes (`%3 of %2`) require careful translator updates.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** System monitor applet localization.
- **Important symbols/config:** Appearance/details labels, sensor detail titles, open-system-monitor action.
- **Dependencies/integration:** Used by package config and main UI QML.
- **Risks/study notes:** Low risk; ensure `%1 Details` remains natural in Azerbaijani.

## `sources/desktop/plasma-workspace/po/az/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** System tray applet/config localization.
- **Important symbols/config:** Visibility policies, categories, icon size/spacing/direction settings, risk warnings for disabling tray items.
- **Dependencies/integration:** Used by system tray config and expanded representation QML.
- **Risks/study notes:** Multiple untranslated/fuzzy entries; this file has high behavioral guidance text, so precision matters.

## `sources/desktop/plasma-workspace/po/az/plasma_containmentactions_applauncher.po`
- **Purpose:** Containment action plugin localization for app launcher action.
- **Important symbols/config:** Checkbox “Show applications by name”, plugin config title.
- **Dependencies/integration:** Used by plugin `launch.cpp` and `config.ui`.
- **Risks/study notes:** Minimal; wording should match launcher terminology elsewhere.

## `sources/desktop/plasma-workspace/po/az/plasma_containmentactions_contextmenu.po`
- **Purpose:** Desktop/panel context-menu containment action localization.
- **Important symbols/config:** Entries for KRunner, terminal, lock/logout screen, display config, separators/other actions labels.
- **Dependencies/integration:** Driven by `menu.cpp`.
- **Risks/study notes:** Action verbs should be consistent with plasmashell global actions.

## `sources/desktop/plasma-workspace/po/az/plasma_containmentactions_switchwindow.po`
- **Purpose:** Containment action plugin for window-switching menu.
- **Important symbols/config:** Mode options (all windows, submenu per desktop, current desktop only), plugin config title.
- **Dependencies/integration:** Used by `switch.cpp` and `config.ui`.
- **Risks/study notes:** Desktop/window terminology consistency affects discoverability.

## `sources/desktop/plasma-workspace/po/az/plasma_interactiveconsole.po`
- **Purpose:** Plasma interactive scripting console localization.
- **Important symbols/config:** Execute/load/save/use/output/editor labels, mode switches (Plasma/KWin), runtime and file-error messages.
- **Dependencies/integration:** Used in `interactiveconsole.cpp`.
- **Risks/study notes:** Technical users rely on exact file/error wording; keep messages unambiguous.

## `sources/desktop/plasma-workspace/po/az/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Look-and-feel package localization for logout/splash/lock-related QML texts.
- **Important symbols/config:** Shutdown/restart/logout countdowns, update-install variants, UEFI/bootloader notes, action buttons.
- **Dependencies/integration:** Used by `contents/logout/Logout.qml` and splash text.
- **Risks/study notes:** Contains fuzzy new firmware/boot-entry strings; critical path text should be polished and accurate.

## `sources/desktop/plasma-workspace/po/az/plasma_runner_appstream.po`
- **Purpose:** KRunner AppStream runner localization (discover non-installed apps/components).
- **Important symbols/config:** Runner description and “Get %1…” action.
- **Dependencies/integration:** Used by `appstreamrunner.cpp`.
- **Risks/study notes:** Query token `:q:` meaning should stay clear for users.

## `sources/desktop/plasma-workspace/po/az/plasma_runner_baloosearch.po`
- **Purpose:** KRunner Baloo file-search runner localization.
- **Important symbols/config:** Category names (Audio/Images/Videos/etc.) and “Open Containing Folder”.
- **Dependencies/integration:** Used by `baloosearchrunner.cpp`, depends on Baloo indexing backend.
- **Risks/study notes:** One empty translation (`File Search`); category naming consistency with Dolphin/search UI is useful.

## `sources/desktop/plasma-workspace/po/az/plasma_runner_bookmarksrunner.po`
- **Purpose:** KRunner bookmarks runner localization.
- **Important symbols/config:** Search/list bookmarks commands and descriptions.
- **Dependencies/integration:** Used by `bookmarksrunner.cpp` for browser bookmark providers.
- **Risks/study notes:** Duplicate keyword mapping (“bookmarks”) should stay exact.

## `sources/desktop/plasma-workspace/po/az/plasma_runner_calculatorrunner.po`
- **Purpose:** KRunner calculator runner localization.
- **Important symbols/config:** Calculation description, clipboard copy action, “Approximation” label.
- **Dependencies/integration:** Used by `calculatorrunner.cpp`.
- **Risks/study notes:** Operator examples and math-function hint text should remain understandable and compact.

## `sources/desktop/plasma-workspace/po/az/plasma_runner_kill.po`
- **Purpose:** KRunner process-kill runner localization plus config UI.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word, sort mode labels, process ID output.
- **Dependencies/integration:** Used by `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Risks/study notes:** Safety-sensitive actions; translation must clearly distinguish terminate vs force-kill.

## `sources/desktop/plasma-workspace/po/az/plasma_runner_locations.po`
- **Purpose:** KRunner locations/path runner localization.
- **Important symbols/config:** Open/launch/go-to/email actions based on typed paths/URLs.
- **Dependencies/integration:** Used in `locationrunner.cpp` with file/network/URL handling.
- **Risks/study notes:** Verb precision matters to avoid launching wrong action semantics.

## `sources/desktop/plasma-workspace/po/az/plasma_runner_placesrunner.po`
- **Purpose:** KRunner “places” runner localization for file-manager places.
- **Important symbols/config:** `places` keyword/listing and match description.
- **Dependencies/integration:** Used by `placesrunner.cpp`, tied to KDE Places model.
- **Risks/study notes:** Low risk; keep “places” concept aligned with Dolphin sidebar term.

## `sources/desktop/plasma-workspace/po/az/plasma_runner_recentdocuments.po`
- **Purpose:** KRunner recent documents runner localization.
- **Important symbols/config:** Search description and “Open Containing Folder” action.
- **Dependencies/integration:** Used by `recentdocuments.cpp`.
- **Risks/study notes:** Minimal; ensure “recently used” phrase is natural.

## `sources/desktop/plasma-workspace/po/az/plasma_runner_services.po`
- **Purpose:** KRunner services/applications runner localization.
- **Important symbols/config:** App match description and jump-list formatted result `%1 - %2`.
- **Dependencies/integration:** Used by `servicerunner.cpp`.
- **Risks/study notes:** Placeholder order in jump-list entries must be preserved.

## `sources/desktop/plasma-workspace/po/az/plasma_runner_sessions.po`
- **Purpose:** KRunner session-control runner localization (logout/shutdown/restart/lock/save/switch user).
- **Important symbols/config:** Trigger keyword lists separated by semicolons; command labels and descriptions.
- **Dependencies/integration:** Used by `sessionrunner.cpp`, bridges KRunner to session manager actions.
- **Risks/study notes:** Keyword quality directly affects discoverability; typos/spacing in keyword lists can break matching.

## `sources/desktop/plasma-workspace/po/az/plasma_runner_shell.po`
- **Purpose:** KRunner shell command runner localization.
- **Important symbols/config:** “Run in Terminal Window”, match description, “Run %1”.
- **Dependencies/integration:** Used by `shellrunner.cpp`.
- **Risks/study notes:** Security-sensitive domain; action text should clearly indicate execution.

## `sources/desktop/plasma-workspace/po/az/plasma_runner_webshortcuts.po`
- **Purpose:** KRunner web shortcuts runner localization.
- **Important symbols/config:** `%1/%2` search templates, DuckDuckGo bang syntax hint, private/incognito window action.
- **Dependencies/integration:** Used by `webshortcutrunner.cpp`; integrates with browser launching.
- **Risks/study notes:** Must preserve query placeholders and provider names exactly.

## `sources/desktop/plasma-workspace/po/az/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Solid-color wallpaper plugin localization.
- **Important symbols/config:** Background color label and picker action.
- **Dependencies/integration:** Used in wallpaper color config QML.
- **Risks/study notes:** Very low risk.

## `sources/desktop/plasma-workspace/po/az/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Comprehensive localization for image/slideshow wallpaper plugin and CLI tool.
- **Important symbols/config:** Positioning/fill modes, dynamic wallpaper switching modes, slideshow ordering/timing/folders, file actions, CLI tool errors/options.
- **Dependencies/integration:** Spans QML UI, `plasma-apply-wallpaperimage.cpp`, backend/plugin code, file manager action plugin.
- **Risks/study notes:** Multiple untranslated/fuzzy new options; many placeholders and mode names require strict consistency with actual behavior.

## `sources/desktop/plasma-workspace/po/az/plasmashell.po`
- **Purpose:** Core Plasma Shell localization for desktop/panel/shell actions, OSD messages, startup/runtime diagnostics.
- **Important symbols/config:** Edit mode toggles, preview banner controls, shell startup failure text, hardware OSD strings (audio/wifi/bluetooth/touchpad/power profile), panel warnings.
- **Dependencies/integration:** Used across `desktopview.cpp`, `panelview.cpp`, `shellcorona.cpp`, `main.cpp`, `osd.cpp`, and related shell modules.
- **Risks/study notes:** High-impact file: any poor translation is system-wide visible; versioned strings and `%1` placeholders need careful maintenance across releases.

