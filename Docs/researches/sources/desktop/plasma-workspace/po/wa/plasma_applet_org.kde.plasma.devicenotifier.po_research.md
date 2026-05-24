# Research: sources/desktop/plasma-workspace/po/wa/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-013098-e8e18b8af902`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/wa/ksmserver.po`
- **Purpose:** Walloon localization for Plasma session manager (`ksmserver`) UI/messages (logout flow, session startup checks, XSMP/session restore errors).
- **Important symbols/config:** `msgctxt` usage for status/labels; plural form `nplurals=2`; multiple entries mapped to `logout.cpp`, `main.cpp`, `server.cpp`.
- **Dependencies:** Runtime strings consumed by ksmserver C++ sources; KDE i18n stack (`kde-format`, `kde-kuit-format`).
- **Integration role:** Provides user-facing text for session exit/restore/resource-exhaustion notifications and startup permission diagnostics.
- **Risks:** Very old `PO-Revision-Date` (2011) vs recent template date (2025) leaves many untranslated empty `msgstr` and fuzzy entries; UX likely falls back to English for newer features.
- **Study notes:** Resource-exhaustion messages in `server.cpp` indicate newer robustness logic (app/session resource caps) that translation has not caught up with.

## `sources/desktop/plasma-workspace/po/wa/libkworkspace.po`
- **Purpose:** Walloon strings for `libkworkspace` session/display-manager labels.
- **Important symbols/config:** Context-heavy labels (`user: …`, `… location`, `session (location)`), especially around TTY/X login descriptors.
- **Dependencies:** `kdisplaymanager.cpp` formatting and session listing UI.
- **Integration role:** Human-readable session and seat/location text in login/session management views.
- **Risks:** Fuzzy markers on key labels; stale translation date may degrade clarity for modern wording/context punctuation changes.
- **Study notes:** File is small and mostly stable, but context-sensitive strings should be reviewed first to avoid ambiguous translation.

## `sources/desktop/plasma-workspace/po/wa/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Walloon localization for Analog Clock plasmoid configuration and tooltip text.
- **Important symbols/config:** Config labels in QML (`config.qml`, `configGeneral.qml`), tooltip format `Current time is %1; Current date is %2`.
- **Dependencies:** QML UI for analog clock applet.
- **Integration role:** Exposes clock appearance options (seconds hand, timezone) and runtime tooltip.
- **Risks:** Several untranslated/fuzzy modern strings; old/obsolete block is large and may hide drift from current UI.
- **Study notes:** Prioritize active entries only; ignore removed legacy HTML-heavy strings during modernization.

## `sources/desktop/plasma-workspace/po/wa/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Walloon translations for Device Notifier plasmoid actions/status/errors.
- **Important symbols/config:** Action verbs (`Mount`, `Eject`, `Safely remove`), authorization/error messaging, pluralized app-blocking unmount text, short status texts in `DeviceItem.qml`.
- **Dependencies:** C++ action/message classes plus QML representations.
- **Integration role:** Critical removable-media UX (mounting, repairing FS errors, safe removal, policy/permission failures).
- **Risks:** Many empty/fuzzy strings in safety-critical flows; mistranslations here can cause unsafe unplug behavior or poor error comprehension.
- **Study notes:** Highest-value review targets are status microcopy (`Accessing…`, `Removing…`, transfer warning) and permission/error distinctions.

## `sources/desktop/plasma-workspace/po/wa/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Walloon localization for lock/logout applet actions and tooltips.
- **Important symbols/config:** Action catalog in `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate); config/general labels.
- **Dependencies:** Plasmoid JS/QML action model.
- **Integration role:** Entry point for session/power actions from panel/widget.
- **Risks:** Several empty/fuzzy translations for core actions; ambiguous wording could mislead destructive actions (shutdown/logout).
- **Study notes:** Ensure imperative verbs are consistent with other session-related PO files (`ksmserver`, `sessions`).

## `sources/desktop/plasma-workspace/po/wa/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Walloon translations for Notifications + Jobs plasmoid (history, DND, transfer jobs, quick actions).
- **Important symbols/config:** Extensive QML component coverage (`HeadingButtons`, `JobDetails`, `Summary`, `FullRepresentation`, `main.qml`) plus C++ file menu/shortcuts.
- **Dependencies:** Notification daemon integration, job-tracking UI, global shortcuts.
- **Integration role:** Major cross-cutting desktop surface for alerts, file operation progress, and DND state.
- **Risks:** Large volume of untranslated/fuzzy strings; plural/short-label contexts are sensitive and easy to break; old translation date means heavy drift from modern feature set.
- **Study notes:** Focus on time/remaining formats, DND reason strings, and action labels (`View`, `Clear`, `Configure`) to preserve compact UI semantics.

## `sources/desktop/plasma-workspace/po/wa/plasma_containmentactions_contextmenu.po`
- **Purpose:** Walloon localization for desktop/panel contextual menu containment actions.
- **Important symbols/config:** Menu entries like `Show KRunner`, `Open Terminal`, `Lock Screen`, `Show Logout Screen`, display config, separators/action groups.
- **Dependencies:** `menu.cpp` containment-action plugin.
- **Integration role:** Right-click desktop interaction surface and plugin configuration labels.
- **Risks:** Some key modern entries untranslated/fuzzy; mismatches here reduce discoverability of system actions.
- **Study notes:** Context string `plasma_containmentactions_contextmenu` should remain aligned across related actions to avoid translator ambiguity.

## `sources/desktop/plasma-workspace/po/wa/plasma_containmentactions_switchwindow.po`
- **Purpose:** Walloon strings for “switch window” containment action plugin and its config UI.
- **Important symbols/config:** Window listing mode options (all windows, per-desktop submenu, current desktop only), plugin config title, `All Desktops`.
- **Dependencies:** `config.ui` and `switch.cpp`.
- **Integration role:** Determines how window-switch menu is presented from containment actions.
- **Risks:** Mostly translated but fuzzy flags remain; subtle desktop/window terms can become inconsistent with other workspace modules.
- **Study notes:** Good candidate for terminology harmonization pass (`desktop` vs `session` vocabulary).

## `sources/desktop/plasma-workspace/po/wa/plasma_runner_bookmarksrunner.po`
- **Purpose:** Walloon localization for KRunner bookmarks runner.
- **Important symbols/config:** Trigger keyword `bookmarks`; description for query matching.
- **Dependencies:** `bookmarksrunner.cpp`.
- **Integration role:** Enables bookmark discovery/listing via KRunner.
- **Risks:** Minimal surface; low functional risk, but duplicated keyword context should stay consistent.
- **Study notes:** Check keyword translation strategy (localized vs canonical command token expectations).

## `sources/desktop/plasma-workspace/po/wa/plasma_runner_calculatorrunner.po`
- **Purpose:** Walloon strings for KRunner calculator runner.
- **Important symbols/config:** Action `Copy to Clipboard`; operator list includes `!` and `^`; approximation label.
- **Dependencies:** `calculatorrunner.cpp`.
- **Integration role:** Inline math evaluation and result actions in KRunner.
- **Risks:** Empty/fuzzy strings on user-visible actions can reduce utility; operator-description drift may confuse capabilities.
- **Study notes:** Verify terminology for approximation and function-entry prompt, since these guide advanced usage.

## `sources/desktop/plasma-workspace/po/wa/plasma_runner_kill.po`
- **Purpose:** Walloon localization for KRunner process-kill runner and its config.
- **Important symbols/config:** Signals (`SIGTERM`, `SIGKILL`), trigger word `kill`, sort criteria (`CPU usage`, inverted, nothing), config UI labels.
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Integration role:** Process termination workflow from launcher.
- **Risks:** Action strings are security/safety-sensitive; unclear translation may cause accidental hard-kill choice.
- **Study notes:** Ensure distinction between graceful terminate and force kill remains explicit.

## `sources/desktop/plasma-workspace/po/wa/plasma_runner_locations.po`
- **Purpose:** Walloon translations for KRunner location/file/path runner.
- **Important symbols/config:** Actions `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`.
- **Dependencies:** `locationrunner.cpp`.
- **Integration role:** Resolves local paths, URLs, and likely mailto targets from KRunner queries.
- **Risks:** One modern string appears untranslated (`Send email to %1`); action verb accuracy matters for protocol intent.
- **Study notes:** `%1` placeholders represent heterogeneous targets; translation must stay neutral and format-safe.

## `sources/desktop/plasma-workspace/po/wa/plasma_runner_placesrunner.po`
- **Purpose:** Walloon localization for KRunner “Places” runner.
- **Important symbols/config:** Keyword `places`; list/search descriptions for file manager locations.
- **Dependencies:** `placesrunner.cpp`.
- **Integration role:** Quick access to bookmarked/special file locations.
- **Risks:** Low; compact file with stable semantics.
- **Study notes:** Maintain consistency with Dolphin/Places terminology used elsewhere.

## `sources/desktop/plasma-workspace/po/wa/plasma_runner_recentdocuments.po`
- **Purpose:** Walloon strings for recent-documents runner.
- **Important symbols/config:** Action `Open Containing Folder`; query description for recent docs.
- **Dependencies:** `recentdocuments.cpp`.
- **Integration role:** KRunner retrieval of recently used files.
- **Risks:** One untranslated active action; minor but visible in context menus/results.
- **Study notes:** Distinguish “recent” semantics from “active/open” to avoid user confusion.

## `sources/desktop/plasma-workspace/po/wa/plasma_runner_services.po`
- **Purpose:** Walloon localization for application/service search runner.
- **Important symbols/config:** Jump-list formatted result `%1 - %2`; app name/description query match text.
- **Dependencies:** `servicerunner.cpp`.
- **Integration role:** Main KRunner app launcher/search path, including app actions.
- **Risks:** New jump-list format string untranslated; formatting mistakes can break readability.
- **Study notes:** Preserve separator pattern and placeholder order for action/application pairing.

## `sources/desktop/plasma-workspace/po/wa/plasma_runner_sessions.po`
- **Purpose:** Walloon strings for session-control KRunner runner.
- **Important symbols/config:** Keyword sets (semicolon-delimited, no spaces around separators), commands and descriptions for logout/shutdown/restart/lock/save/switch user.
- **Dependencies:** `sessionrunner.cpp`.
- **Integration role:** Text-command interface to session and power management.
- **Risks:** Keyword localization can impact discoverability/trigger behavior; several fuzzy and empty modern labels.
- **Study notes:** Validate whether keywords are intended localized input tokens; if so, ensure they remain natural and non-conflicting.

## `sources/desktop/plasma-workspace/po/wa/plasma_runner_shell.po`
- **Purpose:** Walloon localization for shell command runner.
- **Important symbols/config:** `Run in Terminal Window`, generic shell syntax description, `Run %1`.
- **Dependencies:** `shellrunner.cpp`.
- **Integration role:** Executes typed shell commands from KRunner.
- **Risks:** Fuzzy translation on terminal-run action may reduce clarity for execution mode.
- **Study notes:** Keep imperative wording clear because this runner launches commands directly.

## `sources/desktop/plasma-workspace/po/wa/plasma_runner_webshortcuts.po`
- **Purpose:** Walloon translations for web-shortcut runner (search providers/bangs/private/incognito actions).
- **Important symbols/config:** Result pattern `Search %1 for %2`, DuckDuckGo bang support text, private/incognito variants.
- **Dependencies:** `webshortcutrunner.cpp`.
- **Integration role:** Web query dispatch from KRunner to browsers/providers.
- **Risks:** Several modern strings untranslated; browser privacy-mode distinctions may be unclear if left in English.
- **Study notes:** Ensure consistency between “private” and “incognito” wording while respecting different browser terminology.

## `sources/desktop/plasma-workspace/po/wa/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Walloon localization for image wallpaper plugin, slideshow UI, and wallpaper-apply CLI/file-action integration.
- **Important symbols/config:** Rich QML config surface (positioning, dynamic wallpaper switching, blur/background, slideshow ordering/timing/folders), CLI messages in `plasma-apply-wallpaperimage.cpp`, file-item action targets (Desktop/Lockscreen/Both).
- **Dependencies:** QML UI packages, plugin backend, CLI helper, file manager action plugin, DBus/config I/O paths.
- **Integration role:** End-to-end wallpaper management (interactive config + command-line + context-menu set-as-wallpaper).
- **Risks:** Many untranslated/fuzzy strings across critical setup/error paths; quoted-filename and fill-mode validation messages are technical and should be precise.
- **Study notes:** High-priority file for modernization because feature scope expanded significantly since 2011.

## `sources/desktop/plasma-workspace/po/wa/soliduiserver.po`
- **Purpose:** Walloon localization for Solid UI server prompts (device access/password).
- **Important symbols/config:** Password-required prompt with `%1` device placeholder.
- **Dependencies:** `soliduiserver.cpp` device interaction dialogs.
- **Integration role:** User prompt layer for storage/device authentication workflows.
- **Risks:** Small file, low churn; however prompt wording must remain clear for secure credential entry.
- **Study notes:** Legacy obsolete block suggests removed auto-action dialog paths; active surface now appears narrow and focused.

