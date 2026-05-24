# Research: sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-013032-69ea2e8db76e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Swedish localization for the Lock/Logout Plasma applet (lock, switch user, shutdown, restart, logout, sleep, hibernate).
- **Important symbols/config:** Header metadata (`POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms`), context-sensitive entries (`@info:tooltip`, `Suspend to RAM`), and many obsolete (`#~`) legacy strings.
- **Dependencies/integration role:** Binds translated UI text to `config.qml`, `ConfigGeneral.qml`, and `data.js` in the lock/logout applet.
- **Risks/study notes:** Contains fuzzy/obsolete history; verify current strings like action labels/tooltips stay aligned with code paths and ellipsis style.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Swedish strings for virtual keyboard/input-method tray applet actions and states.
- **Important symbols/config:** Newer source templates vs old translation revision; includes fuzzy entries for new state strings (“Show on non-mouse input”, “Show with all input devices”).
- **Dependencies/integration role:** Used by `qml/main.qml` for status and actions, including opening keyboard settings.
- **Risks/study notes:** Translation drift is likely (2022 revision vs 2026 POT); review fuzzy strings and correctness (“virtuella skrivbord” appears suspicious for “virtual keyboards”).

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media controller widget (playback controls, rate, shuffle/repeat, tooltips).
- **Important symbols/config:** Context-heavy labels for playback actions, dynamic placeholders (`%1`), and tooltip multiline strings.
- **Dependencies/integration role:** Tied to QML views (`AlbumArtStackView.qml`, `ExpandedRepresentation.qml`, `main.qml`).
- **Risks/study notes:** Ensure context-dependent verbs (“Play/Pause/Open”) remain semantically right; old removed entries indicate evolving UX/state model.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Large Swedish localization for notifications/jobs applet (DND, history, transfer jobs, reply UI, shortcuts).
- **Important symbols/config:** Extensive plural forms and contexts (`@action`, OSD-short labels, job progress `%3 of %2`), some fuzzy updated counters/labels.
- **Dependencies/integration role:** Spans QML components and C++ helpers (`fileinfo.cpp`, `filemenu.cpp`, `globalshortcuts.cpp`).
- **Risks/study notes:** High regression surface from placeholder changes (`%2`→`%3` patterns); prioritize placeholder-order validation and fuzzy cleanup.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Localization for System Monitor applet title/config and open action.
- **Important symbols/config:** Minimal set: appearance/config page names and sensor format string `%1: %2`.
- **Dependencies/integration role:** Referenced from applet config and main QML.
- **Risks/study notes:** Small file, low risk; verify `%1 Details` phrasing still matches UI object naming.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Swedish translation of System Tray UI/configuration and behavior warnings.
- **Important symbols/config:** Many option labels for visibility, icon scaling/spacing/direction; multiple untranslated/fuzzy newer entries.
- **Dependencies/integration role:** Connected to tray QML (`ConfigGeneral.qml`, `ExpandedRepresentation.qml`, hidden-items grid, expander arrow).
- **Risks/study notes:** Active untranslated strings (`msgstr ""`) and fuzzy changes can produce mixed-language UI; verify risky-warning texts and new layout controls.

## `sources/desktop/plasma-workspace/po/sv/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin that opens app launcher.
- **Important symbols/config:** Single config checkbox text and plugin configuration title.
- **Dependencies/integration role:** Maps to `config.ui` and `launch.cpp` of containment action plugin.
- **Risks/study notes:** Very small/low risk; only confirm naming consistency (“plugin” vs “insticksprogram”) with neighboring plugins.

## `sources/desktop/plasma-workspace/po/sv/plasma_containmentactions_contextmenu.po`
- **Purpose:** Swedish strings for desktop context-menu containment actions (KRunner, terminal, lock/logout, display config).
- **Important symbols/config:** Action labels and configurable menu placeholders (`[Other Actions]`, `[Separator]`).
- **Dependencies/integration role:** Used by `menu.cpp` in context menu plugin.
- **Risks/study notes:** Ensure action naming matches current KDE terminology (e.g., KRunner/Run Command evolution in obsolete entries).

## `sources/desktop/plasma-workspace/po/sv/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for window-switch containment action configuration and menu grouping.
- **Important symbols/config:** Three config display modes (all windows, submenu by desktop, current desktop only).
- **Dependencies/integration role:** Consumed by `config.ui` and `switch.cpp`.
- **Risks/study notes:** Very old translation revision (2014) vs newer POT; check terminology drift for “desktop” and session concepts.

## `sources/desktop/plasma-workspace/po/sv/plasma_interactiveconsole.po`
- **Purpose:** Swedish UI text for Plasma interactive scripting console.
- **Important symbols/config:** Toolbar mode toggles (`Plasma`, `KWin`), script load/save/execute, runtime output.
- **Dependencies/integration role:** Bound to `interactiveconsole.cpp` editor and execution flow.
- **Risks/study notes:** Low functional risk but developer-facing wording should stay precise for scripting/debug flows.

## `sources/desktop/plasma-workspace/po/sv/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel package screens (logout/restart/shutdown/splash).
- **Important symbols/config:** Rich pluralized countdown strings, update-install action variants, firmware/boot-loader reboot messaging.
- **Dependencies/integration role:** Primarily `contents/logout/Logout.qml` and splash branding text.
- **Risks/study notes:** Confirm safety-critical wording clarity (firmware/UEFI/boot menu); fuzzy UEFI string should be reviewed.

## `sources/desktop/plasma-workspace/po/sv/plasma_runner_appstream.po`
- **Purpose:** Swedish strings for KRunner AppStream search (non-installed software discovery).
- **Important symbols/config:** Runner description and action string `Get %1…`.
- **Dependencies/integration role:** Used by `appstreamrunner.cpp`.
- **Risks/study notes:** Old translation revision; verify wording remains aligned with current software-center integration.

## `sources/desktop/plasma-workspace/po/sv/plasma_runner_baloosearch.po`
- **Purpose:** Localization for file/content search runner categories and actions.
- **Important symbols/config:** Category labels (Audio, Images, Videos, Documents, etc.) and “Open Containing Folder.”
- **Dependencies/integration role:** Connected to `baloosearchrunner.cpp` and Baloo-backed KRunner results.
- **Risks/study notes:** Category vocabulary impacts discoverability; ensure plural nouns/context notes stay respected.

## `sources/desktop/plasma-workspace/po/sv/plasma_runner_bookmarksrunner.po`
- **Purpose:** Swedish text for bookmarks runner query/help/listing.
- **Important symbols/config:** Trigger keyword `bookmarks`, list-all command text, query matching description.
- **Dependencies/integration role:** Used in `bookmarksrunner.cpp` with browser bookmark providers.
- **Risks/study notes:** Very old translation; verify modern browser-neutral phrasing and command discoverability.

## `sources/desktop/plasma-workspace/po/sv/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner actions/help.
- **Important symbols/config:** “Copy to Clipboard,” expression syntax guidance, “Approximation” qualifier.
- **Dependencies/integration role:** Used by `calculatorrunner.cpp`.
- **Risks/study notes:** Math-symbol explanation should remain clear; low integration risk.

## `sources/desktop/plasma-workspace/po/sv/plasma_runner_kill.po`
- **Purpose:** Swedish strings for process-termination runner and its settings.
- **Important symbols/config:** Actions for `SIGTERM`/`SIGKILL`, trigger word config, sorting modes.
- **Dependencies/integration role:** Split across runner logic (`killrunner.cpp`) and config UI (`killrunner_config.*`).
- **Risks/study notes:** High UX risk if wording is ambiguous for destructive actions; ensure explicit severity distinctions remain.

## `sources/desktop/plasma-workspace/po/sv/plasma_runner_locations.po`
- **Purpose:** Localization for location/path runner (files, network, URLs, mailto).
- **Important symbols/config:** Action verbs `Open`, `Launch with`, `Go to`, `Send email to`.
- **Dependencies/integration role:** Consumed by `locationrunner.cpp`.
- **Risks/study notes:** Very old revision; verify URI/mail actions map to current app-launch behavior terminology.

## `sources/desktop/plasma-workspace/po/sv/plasma_runner_placesrunner.po`
- **Purpose:** Swedish strings for “places” runner in file manager locations.
- **Important symbols/config:** Trigger keyword `places` and list/find descriptions.
- **Dependencies/integration role:** Used by `placesrunner.cpp`, likely via KDE places model.
- **Risks/study notes:** Minimal scope; check if “platser” still matches UI naming in Dolphin/Plasma.

## `sources/desktop/plasma-workspace/po/sv/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents runner.
- **Important symbols/config:** Query description and “Open Containing Folder” action.
- **Dependencies/integration role:** Used by `recentdocuments.cpp`.
- **Risks/study notes:** Old revision may lag modern privacy/history wording.

## `sources/desktop/plasma-workspace/po/sv/plasma_runner_services.po`
- **Purpose:** Swedish localization for application/service runner results.
- **Important symbols/config:** Jump-list composite format `%1 - %2` and search description.
- **Dependencies/integration role:** Used in `servicerunner.cpp` for app discovery and actions.
- **Risks/study notes:** Old translation; check consistency with current launcher/store naming conventions.

## `sources/desktop/plasma-workspace/po/sv/plasma_runner_sessions.po`
- **Purpose:** Localization for session-management runner commands (logout/shutdown/restart/lock/save/switch user).
- **Important symbols/config:** Semicolon-delimited keyword triggers, command labels, descriptive help texts.
- **Dependencies/integration role:** Mapped in `sessionrunner.cpp` for KRunner command matching.
- **Risks/study notes:** Trigger keywords are behavior-critical; localized trigger coverage should be tested for discoverability and non-collision.

## `sources/desktop/plasma-workspace/po/sv/plasma_runner_shell.po`
- **Purpose:** Swedish strings for shell-command runner.
- **Important symbols/config:** “Run in Terminal Window,” query syntax description, dynamic run action.
- **Dependencies/integration role:** Used by `shellrunner.cpp`.
- **Risks/study notes:** Old translation includes many removed privilege/scheduling strings; current scope is lean but verify security-sensitive phrasing.

## `sources/desktop/plasma-workspace/po/sv/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web-shortcut search runner (including DuckDuckGo bang syntax).
- **Important symbols/config:** Core action `Search %1 for %2`, private/incognito search variants.
- **Dependencies/integration role:** Used by `webshortcutrunner.cpp` with provider shortcut resolution.
- **Risks/study notes:** Browser terminology (private vs incognito) can vary by backend; translation should stay neutral and accurate.

## `sources/desktop/plasma-workspace/po/sv/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Swedish strings for solid-color wallpaper config.
- **Important symbols/config:** Minimal labels (“Color:”, “Select Background Color”).
- **Dependencies/integration role:** Used by color wallpaper `contents/ui/config.qml`.
- **Risks/study notes:** Low risk, but very old revision merits quick sanity pass.

## `sources/desktop/plasma-workspace/po/sv/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization for image/slideshow wallpaper plugin and CLI tool.
- **Important symbols/config:** Fill modes, dynamic wallpaper switching policy, slideshow ordering/intervals, file actions, CLI diagnostics (`plasma-apply-wallpaperimage.cpp`).
- **Dependencies/integration role:** Integrates QML config UI, backend plugin (`imagebackend.cpp`), file item action plugin, and command-line setter.
- **Risks/study notes:** Many placeholders and user-facing error paths; validate grammar for technical errors and consistency across desktop/lockscreen/both actions.

## `sources/desktop/plasma-workspace/po/sv/plasmashell.po`
- **Purpose:** Core Swedish localization for Plasma shell runtime, OSD messages, panel/desktop management, startup errors, shortcuts.
- **Important symbols/config:** Version-banner strings, OSD status labels, command-line options, panel warnings, edit mode actions.
- **Dependencies/integration role:** Spans many C++ modules (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `shellcorona.cpp`, etc.) and QML OSD formatting.
- **Risks/study notes:** High-impact file; ensure technical/system warnings remain precise, and confirm old hardcoded version strings are intentionally source-managed.

## `sources/desktop/plasma-workspace/po/sv/plasmashellprivateplugin.po`
- **Purpose:** Localization for internal shell plugin components (calendar, widget explorer, timezone selector, session internals, battery naming).
- **Important symbols/config:** Category taxonomies, widget compatibility warnings, timezone selector labels, session-lock settings text.
- **Dependencies/integration role:** Feeds multiple private plugin modules in C++/QML (`widgetexplorer.cpp`, `TimezoneSelector.qml`, etc.).
- **Risks/study notes:** Broad scope means cross-feature consistency risk; fuzzy compatibility warnings should be checked for exact version-direction meaning.

## `sources/desktop/plasma-workspace/po/sv/plasmawindowed.po`
- **Purpose:** Swedish localization for `plasmawindowed` app (run plasmoids in a window).
- **Important symbols/config:** App description, debugger option, keep-alive-in-tray option, applet argument help.
- **Dependencies/integration role:** Used by `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Risks/study notes:** Small but command-line/help text should remain exact for scripting/automation usage.

## `sources/desktop/plasma-workspace/po/sv/session-shortcuts-kded.po`
- **Purpose:** Localization for session-management global shortcut service.
- **Important symbols/config:** Shortcut action names with and without confirmation for logout/shutdown/reboot.
- **Dependencies/integration role:** Bound to `main.cpp` of kded session-shortcuts module.
- **Risks/study notes:** High user-impact actions; wording must clearly differentiate confirmed vs immediate variants.

## `sources/desktop/plasma-workspace/po/sv/soliduiserver.po`
- **Purpose:** Swedish string for Solid UI password prompt when accessing protected device/resource.
- **Important symbols/config:** Single interpolated prompt with `%1`.
- **Dependencies/integration role:** Used by `soliduiserver.cpp` in device access flow.
- **Risks/study notes:** Very small file; confirm tone/clarity since it appears in security-sensitive authentication prompts.

