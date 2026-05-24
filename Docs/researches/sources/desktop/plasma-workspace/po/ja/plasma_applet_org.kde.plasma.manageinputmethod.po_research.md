# Research: sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012873-13b6437531f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/ja/klipper.po`
- **Purpose:** Japanese localization for Klipper (clipboard manager) UI, actions, dialogs, and QML views.
- **Important symbols/config:** `klipper.kcfg` keys visible in strings (`KeepClipboardContents`, `PreventEmptyClipboard`, `SyncClipboards`, `IgnoreSelection`, `IgnoreImages`, action popup timeout/history size); action-command placeholders `%s`, `%0-%9`.
- **Dependencies/integration:** Maps to C++ (`configdialog.cpp`, `editactiondialog.cpp`, `historymodel.cpp`, `klipper.cpp`) and QML (`declarative/qml/*`) in plasma-workspace.
- **Risks:** Several untranslated/fuzzy entries (e.g., `Collapse/Expand`, multiple kcfg help strings); old/new wording drift possible between selection vs clipboard semantics.
- **Study notes:** High-impact file for behavior comprehension because text mirrors feature policy and safety prompts.

## `sources/desktop/plasma-workspace/po/ja/krdb.po`
- **Purpose:** Localization for `krdb` (resource database/X resources integration messaging).
- **Important symbols/config:** Only one runtime-generated header string from `krdb.cpp:262`.
- **Dependencies/integration:** Used when KDE Plasma writes generated config comments.
- **Risks:** `msgstr` empty; user-visible comment may remain English.
- **Study notes:** Tiny file; likely low UI impact but good signal of stale translation maintenance.

## `sources/desktop/plasma-workspace/po/ja/krunner.po`
- **Purpose:** Japanese strings for KRunner executable UI and CLI.
- **Important symbols/config:** Command-line options (`-c` clipboard query, background mode, replace instance, plugin filtering/listing), `RunCommand.qml` controls.
- **Dependencies/integration:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`; central to launcher/search UX.
- **Risks:** Multiple untranslated CLI/help strings; PO revision is older than POT.
- **Study notes:** Useful for understanding KRunner startup modes and plugin-scoped querying.

## `sources/desktop/plasma-workspace/po/ja/ksmserver.po`
- **Purpose:** Session manager (logout/shutdown/session restore) localization.
- **Important symbols/config:** Startup access checks, XSMP description, lockscreen support flags, session resource exhaustion notifications.
- **Dependencies/integration:** `main.cpp`, `logout.cpp`, `server.cpp`; ties into Plasma login/logout lifecycle.
- **Risks:** Many empty/fuzzy strings in critical shutdown/recovery paths.
- **Study notes:** Good source for failure-mode messaging and session restoration safeguards.

## `sources/desktop/plasma-workspace/po/ja/libkicker.po`
- **Purpose:** Localization for Kicker/menu models (app launcher, recent usage, system actions).
- **Important symbols/config:** Models (`appsmodel`, `recentusagemodel`, `rootmodel`, `systementry`), actions like pin/hide/forget.
- **Dependencies/integration:** Backend library consumed by launcher applets.
- **Risks:** Several fuzzy/untranslated entries (`Places`, `Folders`, “Forget Folder”, internal warning strings).
- **Study notes:** Reveals taxonomy of launcher categories and “recent/often used” behavior.

## `sources/desktop/plasma-workspace/po/ja/libkmpris.po`
- **Purpose:** Localization for global media control service shortcuts.
- **Important symbols/config:** Shortcut names for play/pause/seek ±5s/±30s/volume.
- **Dependencies/integration:** `kded/mprisservice.cpp`; integrates with global shortcut system and MPRIS players.
- **Risks:** Low; mostly complete and recent.
- **Study notes:** Useful map of exposed media shortcut surface.

## `sources/desktop/plasma-workspace/po/ja/libkworkspace.po`
- **Purpose:** Localization for display manager/session location labels.
- **Important symbols/config:** TTY/X login labels, “Unused”, user/session formatting `%1: %2`, `%1 (%2)`.
- **Dependencies/integration:** `kdisplaymanager.cpp`; used by session/user-switch UIs.
- **Risks:** Small scope; mainly formatting correctness.
- **Study notes:** Key for understanding session list labeling conventions.

## `sources/desktop/plasma-workspace/po/ja/libnotificationmanager.po`
- **Purpose:** Core notification/job-model localization.
- **Important symbols/config:** File-copy progress plural forms, unread-notification summary title/body/actions.
- **Dependencies/integration:** `abstractnotificationsmodel`, `jobsmodel`, `notifications.cpp`.
- **Risks:** Untranslated newer strings (Unread Notifications, Show Notifications), potential mixed-language summaries.
- **Study notes:** Central backend strings reused by notification applet and jobs UI.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Activity Bar applet localization.
- **Important symbols/config:** “Switch to activity %1”, menu actions to open/configure Activity Manager.
- **Dependencies/integration:** `qml/main.qml`; integrates with Activities subsystem.
- **Risks:** One untranslated context-menu action.
- **Study notes:** Small but directly user-facing in panel widgets.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock applet localization.
- **Important symbols/config:** Appearance/general config toggles (`Show seconds hand`, `Show time zone`), tooltip with time/date.
- **Dependencies/integration:** QML config and main view.
- **Risks:** Low; appears complete.
- **Study notes:** Simple reference for clock applet option naming consistency.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Application menu applet localization.
- **Important symbols/config:** Search labels, single-button/full-menu options, multi-screen menu option.
- **Dependencies/integration:** `appmenumodel.cpp`, QML config/delegate.
- **Risks:** Untranslated newer options/usagetip.
- **Study notes:** Indicates appmenu behavior flags for panel integration.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Calendar applet configuration localization.
- **Important symbols/config:** Calendar version mode, week numbers, compact icon content options.
- **Dependencies/integration:** QML config files.
- **Risks:** Largely untranslated; very old PO revision.
- **Study notes:** High staleness marker; likely needs full refresh.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Camera usage indicator applet localization.
- **Important symbols/config:** Camera states (`Active/Idle/Error/...`), tooltip plural for cameras in use.
- **Dependencies/integration:** `qml/main.qml`, `FullRepresentation.qml`; privacy/status integration.
- **Risks:** Mostly untranslated; privacy-critical messages may show English.
- **Study notes:** Good target for translation completeness due to security/privacy UX.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Clipboard applet localization (panel entry to Klipper history/config).
- **Important symbols/config:** Basic actions: clear history, open config; legacy removed strings retained as obsolete.
- **Dependencies/integration:** `qml/main.qml`, links to Klipper.
- **Risks:** Current active strings seem translated; obsolete entries indicate feature moves.
- **Study notes:** Complements `klipper.po`; applet is thin wrapper.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Removable device notifier/localization.
- **Important symbols/config:** Mount/eject/remove/repair/check actions, auth errors, busy-device app list, device status labels.
- **Dependencies/integration:** C++ action/message classes + QML device list UI.
- **Risks:** Many untranslated/fuzzy strings in error/repair paths; could reduce recoverability for users.
- **Study notes:** Rich operational-state vocabulary; useful for storage workflow auditing.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Digital clock applet localization (display, calendar, timezone management).
- **Important symbols/config:** Time/date format controls, timezone switching, DND/missing-timezone warnings, tooltip offsets.
- **Dependencies/integration:** Multiple QML config/pages + plugin C++ (`timezonemodel`, clipboard menu).
- **Risks:** Some untranslated/fuzzy newer strings (timezone missing, offset labels, buttons).
- **Study notes:** High-surface applet; translation quality strongly affects daily UX.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Icon widget localization (desktop/file icon plasmoid operations).
- **Important symbols/config:** Error messages for widget folder/desktop file copy, properties/open folder actions.
- **Dependencies/integration:** `iconapplet.cpp`, QML main.
- **Risks:** Key runtime errors untranslated.
- **Study notes:** Small file but important for troubleshooting icon widget setup failures.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Lock/logout applet localization.
- **Important symbols/config:** Action catalog in `data.js` (lock/switch user/shutdown/restart/logout/sleep/hibernate), config availability state.
- **Dependencies/integration:** QML + JS action model, session/power backends.
- **Risks:** Several fuzzy/untranslated key actions/tooltips.
- **Study notes:** Overlaps semantically with session runner and look-and-feel logout screen.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Virtual keyboard/input-method management applet localization.
- **Important symbols/config:** States (`unavailable/disabled/visible`), mode toggles (non-mouse/all devices), settings link.
- **Dependencies/integration:** `qml/main.qml`, system settings module.
- **Risks:** New mode labels are fuzzy; potential ambiguity in behavior.
- **Study notes:** Useful for touch/tablet UX pathways.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller applet localization.
- **Important symbols/config:** Playback controls, repeat/shuffle, playback-rate menu, tooltip gesture hints.
- **Dependencies/integration:** QML views tied to MPRIS player data.
- **Risks:** Untranslated/fuzzy playback-rate and auto-player-selection strings.
- **Study notes:** Good complement to `libkmpris.po` (global shortcuts vs widget controls).

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Notifications applet localization (popup/history/jobs/DND).
- **Important symbols/config:** Action buttons, job progress strings, DND durations, group expansion, global shortcut labels.
- **Dependencies/integration:** QML components + C++ helpers (`filemenu.cpp`, `globalshortcuts.cpp`).
- **Risks:** Some fuzzy/untranslated recent additions (`Resume`, `Speed`, `View`, “active notifications”, clear-history OSD).
- **Study notes:** High complexity; includes both generic notifications and file operation jobs.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** System Monitor applet localization.
- **Important symbols/config:** Appearance/details/sensors config tabs; open full system monitor action.
- **Dependencies/integration:** Applet QML package.
- **Risks:** Low, mostly complete.
- **Study notes:** Minimal surface; primarily labels.

## `sources/desktop/plasma-workspace/po/ja/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** System tray applet localization and configuration UX.
- **Important symbols/config:** Per-entry visibility policies, icon size/spacing/direction, risk warnings for disabling tray/clipboard/notifications.
- **Dependencies/integration:** QML config and expanded view components.
- **Risks:** Some fuzzy labels for new panel icon size/direction text; one untranslated quit action.
- **Study notes:** Contains important guardrail text explaining unsupported app icon disabling.

## `sources/desktop/plasma-workspace/po/ja/plasma_containmentactions_applauncher.po`
- **Purpose:** Containment action plugin localization for app launcher mouse action.
- **Important symbols/config:** `config.ui` option “Show applications by name”; plugin configure label.
- **Dependencies/integration:** Desktop/panel right-click/mouse action plugin system.
- **Risks:** Untranslated active strings.
- **Study notes:** Tiny but part of configurable mouse-action pipeline.

## `sources/desktop/plasma-workspace/po/ja/plasma_containmentactions_contextmenu.po`
- **Purpose:** Context-menu containment action localization.
- **Important symbols/config:** Menu entries (KRunner, terminal, lock, logout screen, display config), plugin configuration labels.
- **Dependencies/integration:** `menu.cpp`; desktop contextual menu composition.
- **Risks:** Low; appears well maintained.
- **Study notes:** Useful to map default desktop context actions and separators.

## `sources/desktop/plasma-workspace/po/ja/plasma_containmentactions_switchwindow.po`
- **Purpose:** Window-switch containment action localization.
- **Important symbols/config:** Display mode radio buttons (all windows/submenu per desktop/current desktop), “All Desktops”.
- **Dependencies/integration:** `switch.cpp`, `config.ui`.
- **Risks:** Low.
- **Study notes:** Captures behavior of window list generation from containment actions.

## `sources/desktop/plasma-workspace/po/ja/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Look-and-feel package localization, especially logout/restart/shutdown screen.
- **Important symbols/config:** Countdown messaging with/without updates, multi-user warning, firmware/boot-entry notices, action button labels.
- **Dependencies/integration:** `contents/logout/Logout.qml`, `contents/splash/Splash.qml`.
- **Risks:** Some fuzzy strings around firmware/boot-entry wording.
- **Study notes:** Critical for power/session confirmation UX.

## `sources/desktop/plasma-workspace/po/ja/plasma_runner_appstream.po`
- **Purpose:** KRunner AppStream runner localization (discover not-installed software).
- **Important symbols/config:** Query description and “Get %1…” result action.
- **Dependencies/integration:** `appstreamrunner.cpp`.
- **Risks:** Untranslated strings.
- **Study notes:** Runner bridges search to software install flow.

## `sources/desktop/plasma-workspace/po/ja/plasma_runner_baloosearch.po`
- **Purpose:** KRunner file-content/index search runner localization.
- **Important symbols/config:** Category labels (Audio/Images/Videos/Documents/etc), “Open Containing Folder”.
- **Dependencies/integration:** `baloosearchrunner.cpp`, Baloo index.
- **Risks:** Mostly untranslated, including translator metadata placeholders.
- **Study notes:** Important for search category facet clarity.

## `sources/desktop/plasma-workspace/po/ja/plasma_runner_bookmarksrunner.po`
- **Purpose:** KRunner bookmarks runner localization.
- **Important symbols/config:** Trigger keyword `bookmarks`, list-all behavior.
- **Dependencies/integration:** Browser/Konqueror bookmarks providers.
- **Risks:** Legacy “skip-rule” comments indicate trigger may require English literal.
- **Study notes:** Good example of command keyword that intentionally stays untranslated.

## `sources/desktop/plasma-workspace/po/ja/plasma_runner_calculatorrunner.po`
- **Purpose:** KRunner calculator runner localization.
- **Important symbols/config:** Supported operators mention (`+ - / * ! ^`), copy result action, approximation label.
- **Dependencies/integration:** `calculatorrunner.cpp`.
- **Risks:** Some untranslated/fuzzy strings.
- **Study notes:** String text documents accepted math syntax/features.

## `sources/desktop/plasma-workspace/po/ja/plasma_runner_kill.po`
- **Purpose:** KRunner process-kill runner localization.
- **Important symbols/config:** `kill` trigger, SIGTERM/SIGKILL actions, sort settings in config UI.
- **Dependencies/integration:** `killrunner.cpp`, `killrunner_config.*`.
- **Risks:** One untranslated field (`Process ID`), some config tooltip quality issues.
- **Study notes:** Security-sensitive runner; wording should be explicit to avoid accidental termination.

## `sources/desktop/plasma-workspace/po/ja/plasma_runner_locations.po`
- **Purpose:** KRunner location/path runner localization.
- **Important symbols/config:** Open/launch/go-to/email actions from matched paths/URLs.
- **Dependencies/integration:** `locationrunner.cpp`.
- **Risks:** Minor untranslated action (`Send email to %1`).
- **Study notes:** Clarifies that runner spans local files, network paths, and internet URLs.

## `sources/desktop/plasma-workspace/po/ja/plasma_runner_placesrunner.po`
- **Purpose:** KRunner places runner localization.
- **Important symbols/config:** `places` trigger keyword and description/listing behavior.
- **Dependencies/integration:** File manager places model.
- **Risks:** Low.
- **Study notes:** Another trigger-driven runner with English keyword retained.

## `sources/desktop/plasma-workspace/po/ja/plasma_runner_recentdocuments.po`
- **Purpose:** KRunner recent-documents runner localization.
- **Important symbols/config:** Query description and open-containing-folder action.
- **Dependencies/integration:** Recent documents store.
- **Risks:** One untranslated action string.
- **Study notes:** Minimal file; behavior mostly documented by description string.

## `sources/desktop/plasma-workspace/po/ja/plasma_runner_services.po`
- **Purpose:** KRunner application/services runner localization.
- **Important symbols/config:** Jump-list format `%1 - %2`, app name/description matching description.
- **Dependencies/integration:** Service metadata and app launcher database.
- **Risks:** Jump-list format string untranslated.
- **Study notes:** Core runner for app launching and action search.

## `sources/desktop/plasma-workspace/po/ja/plasma_runner_sessions.po`
- **Purpose:** KRunner session control runner localization.
- **Important symbols/config:** Keyword sets (`logout`, `shutdown`, `restart`, `lock`, `save session`, `switch user`), command labels.
- **Dependencies/integration:** `sessionrunner.cpp` with session/power services.
- **Risks:** Several fuzzy keyword/command translations; keyword quality directly affects discoverability.
- **Study notes:** Strong source for localized trigger vocabulary policy.

## `sources/desktop/plasma-workspace/po/ja/plasma_runner_shell.po`
- **Purpose:** KRunner shell-command runner localization.
- **Important symbols/config:** “Run in Terminal Window”, generic shell-syntax matching, “Run %1”.
- **Dependencies/integration:** `shellrunner.cpp`.
- **Risks:** Low.
- **Study notes:** Documents distinction between command suggestion and terminal execution action.

## `sources/desktop/plasma-workspace/po/ja/plasma_runner_webshortcuts.po`
- **Purpose:** KRunner web shortcuts runner localization.
- **Important symbols/config:** Search templates `Search %1 for %2`, DuckDuckGo bang syntax, private/incognito action.
- **Dependencies/integration:** `webshortcutrunner.cpp`, browser integration.
- **Risks:** New private/incognito strings untranslated.
- **Study notes:** Indicates runner gained browser privacy-mode launch variants.

## `sources/desktop/plasma-workspace/po/ja/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Solid-color wallpaper plugin localization.
- **Important symbols/config:** Color picker labels.
- **Dependencies/integration:** Wallpaper config QML.
- **Risks:** Low.
- **Study notes:** Minimal file, stable semantics.

## `sources/desktop/plasma-workspace/po/ja/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Image/slideshow wallpaper plugin and CLI tool localization.
- **Important symbols/config:** Fill modes, dynamic wallpaper switching policy, slideshow order/interval, add/select actions, `plasma-apply-wallpaperimage` CLI errors/options.
- **Dependencies/integration:** QML UI, backend/plugin C++, file-item action plugin, D-Bus/config writes.
- **Risks:** Multiple untranslated CLI/runtime error strings and new selection actions.
- **Study notes:** High functional breadth; useful for both GUI and scripting paths.

## `sources/desktop/plasma-workspace/po/ja/plasmashell.po`
- **Purpose:** Core Plasma shell localization (desktop/panel/shell OSD/errors/actions).
- **Important symbols/config:** Edit mode toggles, preview banner management, startup failure/OpenGL fallback, OSD states (audio/network/touchpad/power profile), panel/per-screen labels.
- **Dependencies/integration:** `main.cpp`, `desktopview`, `shellcorona`, `panelview`, `osd`, etc.
- **Risks:** Hardcoded historical version-label strings may age; one untranslated `%1%` OSD string.
- **Study notes:** Central file for shell-level UX and diagnostics messaging.

## `sources/desktop/plasma-workspace/po/ja/plasmashellprivateplugin.po`
- **Purpose:** Private shell plugin/local components localization (calendar bits, widget explorer, session/timezone helpers, battery naming).
- **Important symbols/config:** Widget category taxonomy, compatibility error messages for widget API versions, timezone selector labels, screen-lock settings descriptions.
- **Dependencies/integration:** Multiple internal modules (`shellprivate/*`, `calendar/*`, `sessionsprivate/*`, QML controls).
- **Risks:** Some fuzzy compatibility strings/category labels.
- **Study notes:** Valuable for understanding internal shared components that many applets reuse.

## `sources/desktop/plasma-workspace/po/ja/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` host application.
- **Important symbols/config:** CLI flags (QML debugger, force shell plugin), tray-persistence mode, applet arguments.
- **Dependencies/integration:** `main.cpp`, `plasmawindowedcorona.cpp`, view close action.
- **Risks:** Almost entirely untranslated.
- **Study notes:** Useful when debugging standalone plasmoid hosting behavior.

## `sources/desktop/plasma-workspace/po/ja/session-shortcuts-kded.po`
- **Purpose:** KDED session-management global shortcuts localization.
- **Important symbols/config:** Shortcut actions for logout/shutdown/reboot with and without confirmation.
- **Dependencies/integration:** `main.cpp` in session-shortcuts daemon.
- **Risks:** Low; complete and recent.
- **Study notes:** Defines authoritative shortcut action names shown in shortcut settings.

## `sources/desktop/plasma-workspace/po/ja/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt.
- **Important symbols/config:** Device access/password prompt template with `%1`.
- **Dependencies/integration:** `soliduiserver.cpp`; device authentication dialogs.
- **Risks:** Low, but PO is very old.
- **Study notes:** Tiny file, yet important because it appears during hardware access flows.

