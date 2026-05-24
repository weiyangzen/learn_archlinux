# Research: sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012772-ba2006b66e3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.digitalclock.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.digitalclock.po)
- **Purpose:** British English catalog for Digital Clock applet UI, config pages, tooltip text, calendar/events, and timezone workflows.
- **Important symbols/config:** Dense coverage of `CalendarView.qml`, `configAppearance.qml`, `configCalendar.qml`, `configTimeZones.qml`, `main.qml`, plugin C++ strings (`clipboardmenu.cpp`, `timezonemodel.cpp`), plus many historical obsolete (`#~`) timezone/country strings.
- **Dependencies/integration:** Tied to Qt/KDE i18n (`kde-format`, `msgctxt`), QML UI labels/tooltips, and backend models for timezone/calendar integrations.
- **Risks:** Multiple `#, fuzzy` and empty `msgstr` entries (new strings not finalized); very large obsolete block can hide active regressions; wording drift across “time zone” UX variants.
- **Study notes:** Prioritize unresolved active entries (`main.qml` offsets, timezone chooser actions, new tips) and verify context-sensitive strings with placeholders/plurals.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.icon.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.icon.po)
- **Purpose:** Translation for Icon applet file operations and properties dialogs.
- **Important symbols/config:** Error paths for folder creation/copy, context action “Open Containing Folder”, “Properties”.
- **Dependencies/integration:** Integrates with `iconapplet.cpp` and QML action surfaces.
- **Risks:** PO is very old (`PO-Revision-Date: 2017`) vs recent POT date, so coverage may lag newer source changes.
- **Study notes:** Check if any current POT entries are missing in this locale due to stale maintenance.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.lock_logout.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.lock_logout.po)
- **Purpose:** Strings for lock/logout applet actions and descriptions.
- **Important symbols/config:** Action definitions in `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate), config “General”, availability marker.
- **Dependencies/integration:** Feeds action menu text shown by session/power management integration.
- **Risks:** Several fuzzy entries and at least one empty translation (“Unavailable”); capitalization consistency changed (“Shut down” vs “Shut Down”).
- **Study notes:** Validate that action labels align with broader session terminology used in `plasmashell` and `session-shortcuts-kded`.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.manageinputmethod.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.manageinputmethod.po)
- **Purpose:** Virtual keyboard status/action strings.
- **Important symbols/config:** States: unavailable/disabled/visible/show modes; settings entry “Configure Virtual Keyboards...”.
- **Dependencies/integration:** Used by QML control applet for input method toggling.
- **Risks:** PO revision (2022) lags POT (2026); fuzzy new mode strings may ship inconsistent wording.
- **Study notes:** Confirm ellipsis style (`...` vs `…`) policy consistency across workspace.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.mediacontroller.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.mediacontroller.po)
- **Purpose:** Media controller applet labels/tooltips for playback controls and status.
- **Important symbols/config:** `ExpandedRepresentation.qml` controls (shuffle/repeat/prev/play/pause/next), playback-rate strings, auto-player selection.
- **Dependencies/integration:** Hooks into MPRIS/player backends; tooltip templates combine artist/app state.
- **Risks:** New playback-rate strings are untranslated/empty; fuzzy “Choose player automatically”.
- **Study notes:** Recheck plural/format behavior for `%1`/`%1x` in localized numeric contexts.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.notifications.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.notifications.po)
- **Purpose:** Core notification center and job-progress localization.
- **Important symbols/config:** Rich component coverage (`JobDetails`, `SpeedChart`, `FullRepresentation`, shortcuts, file menus), DND durations, job/file counts, OSD labels.
- **Dependencies/integration:** Cross-cuts notifications daemon, file operation jobs, global shortcuts, and QML notification UI.
- **Risks:** Several fuzzy entries around new count formats (`%3 of %2 ...`), “active notifications”, and history-cleared OSD; potential placeholder-order mistakes.
- **Study notes:** High-impact file for runtime string quality; run placeholder audit for all pluralized progress lines.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.systemmonitor.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.systemmonitor.po)
- **Purpose:** Minimal strings for System Monitor plasmoid title, details pages, and action.
- **Important symbols/config:** “Appearance”, “%1 Details”, “Sensors Details”, “Open System Monitor…”.
- **Dependencies/integration:** Used in applet config and launcher action into full system monitor app.
- **Risks:** Low string volume; risk is mostly terminology drift with upstream System Monitor app.
- **Study notes:** Keep `%1: %2` sensor formatting aligned with units/locale conventions.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.systemtray.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.systemtray.po)
- **Purpose:** System tray behavior, visibility policy, sizing/spacing, direction, warnings.
- **Important symbols/config:** Entry visibility modes, risk disclaimers for disabling critical items, icon size/spacing enums, expanded popup labels.
- **Dependencies/integration:** Drives tray config UI and accessibility strings in QML.
- **Risks:** Many new strings are empty/fuzzy (notably warnings, selectors, directional labels), so user-facing config quality is at risk.
- **Study notes:** Prioritize completion of safety-warning texts; these are long, policy-sensitive strings.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_containmentactions_applauncher.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_containmentactions_applauncher.po)
- **Purpose:** Desktop/panel containment action plugin for app launcher behavior.
- **Important symbols/config:** “Show applications by name”, plugin config title.
- **Dependencies/integration:** Qt Designer UI (`config.ui`) + C++ plugin action registration.
- **Risks:** Old PO revision; possible missing newer options.
- **Study notes:** Small footprint; verify plugin config still matches current launcher feature set.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_containmentactions_contextmenu.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_containmentactions_contextmenu.po)
- **Purpose:** Context menu containment actions (KRunner, terminal, lock/logout, display config).
- **Important symbols/config:** Menu placeholders (`[Other Actions]`, `[Separator]`), plugin config label.
- **Dependencies/integration:** Bound to desktop right-click menu assembly.
- **Risks:** Semantic correctness of bracketed pseudo-items is important for config UX.
- **Study notes:** Compare old obsolete “Run Command...” phrasing with current “Show KRunner” behavior.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_containmentactions_switchwindow.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_containmentactions_switchwindow.po)
- **Purpose:** Window-switch containment action display modes.
- **Important symbols/config:** Config radio options: all windows, submenu per desktop, current desktop only; labels “Windows”, “All Desktops”.
- **Dependencies/integration:** `config.ui` + `switch.cpp` action menu generation.
- **Risks:** Very old translation revision; mode labels may not match current virtual desktop terminology.
- **Study notes:** Validate wording against modern “desktop/activity” distinctions.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_interactiveconsole.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_interactiveconsole.po)
- **Purpose:** Interactive scripting console UI (Plasma/KWin scripting).
- **Important symbols/config:** Toolbar actions, editor/output panes, load/save script dialogs, runtime display.
- **Dependencies/integration:** C++ UI for script execution/testing in desktop shell environment.
- **Risks:** Minimal; mostly stable developer-facing strings.
- **Study notes:** Ensure markup-bearing error text (`<b>%1</b>`) remains safe and consistent.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_lookandfeel_org.kde.lookandfeel.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_lookandfeel_org.kde.lookandfeel.po)
- **Purpose:** Look-and-feel package strings for logout/restart/shutdown dialogs and splash text.
- **Important symbols/config:** Countdown/plural messages, firmware/UEFI notices, update-and-reboot/shutdown actions, ampersand accelerators.
- **Dependencies/integration:** QML logout flow, session/power backend states, lock/login UX.
- **Risks:** Multiple fuzzy entries around firmware and button labels; accelerator collisions possible after translation changes.
- **Study notes:** Check consistency with lock/logout applet and session runner verbs.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_runner_appstream.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_runner_appstream.po)
- **Purpose:** KRunner plugin for discovering non-installed software components.
- **Important symbols/config:** Query description and “Get %1…” action.
- **Dependencies/integration:** AppStream metadata + KRunner result actions.
- **Risks:** Old PO revision; may miss newer explanatory text.
- **Study notes:** Verify colon-query placeholder (`:q:`) conventions across runners.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_runner_baloosearch.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_runner_baloosearch.po)
- **Purpose:** File-search runner categories and actions.
- **Important symbols/config:** Category labels (Audio, Images, Videos, etc.), “Open Containing Folder”, runner name “File Search”.
- **Dependencies/integration:** Baloo indexer + KRunner result grouping.
- **Risks:** “File Search” currently empty; visible naming gap for runner list.
- **Study notes:** Confirm category nouns align with Baloo MIME grouping logic.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_runner_bookmarksrunner.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_runner_bookmarksrunner.po)
- **Purpose:** KRunner web bookmarks lookup/listing.
- **Important symbols/config:** Trigger “bookmarks”, list-all description, query matching description.
- **Dependencies/integration:** Browser/KBookmark sources consumed by runner.
- **Risks:** Very old translation snapshot.
- **Study notes:** Ensure duplicate trigger definition (`bookmarks`) remains intentional.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_runner_calculatorrunner.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_runner_calculatorrunner.po)
- **Purpose:** Calculator runner help and actions.
- **Important symbols/config:** Clipboard action, math-expression description, approximation label.
- **Dependencies/integration:** KRunner math parser/evaluator.
- **Risks:** Low; mostly stable core strings.
- **Study notes:** Check locale style choice “maths” (en_GB) is deliberate and consistent.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_runner_kill.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_runner_kill.po)
- **Purpose:** Process termination runner and config UI.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word (`kill`), sorting criteria, config labels.
- **Dependencies/integration:** KRunner + process listing/termination backend.
- **Risks:** Tooltip grammar is awkward (“It is not sure...”); can reduce UX clarity.
- **Study notes:** Review security-sensitive phrasing so users understand destructive action scope.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_runner_locations.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_runner_locations.po)
- **Purpose:** Runner for files/URLs/emails/location-style queries.
- **Important symbols/config:** Actions “Open/Launch with/Go to/Send email to”.
- **Dependencies/integration:** KIO/location parsing and app launching.
- **Risks:** Very old revision; possibly outdated verb choices.
- **Study notes:** Confirm distinction between “Open %1” and “Go to %1” maps to actual URI types.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_runner_placesrunner.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_runner_placesrunner.po)
- **Purpose:** Runner for file-manager “Places”.
- **Important symbols/config:** Keyword `places`, list-all vs query-match descriptions.
- **Dependencies/integration:** Places model from file manager integration.
- **Risks:** Minimal; tiny and old catalog.
- **Study notes:** Confirm “places” keyword remains localized intentionally as English literal.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_runner_recentdocuments.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_runner_recentdocuments.po)
- **Purpose:** Recent documents runner strings.
- **Important symbols/config:** Query description and “Open Containing Folder”.
- **Dependencies/integration:** Recent documents store + KRunner.
- **Risks:** Old revision; potential missing newer features.
- **Study notes:** Cross-check consistency with file actions in notifications and icon applet.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_runner_services.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_runner_services.po)
- **Purpose:** Application/service discovery runner.
- **Important symbols/config:** Search description and jump-list formatting `%1 - %2`.
- **Dependencies/integration:** KService metadata and jump-list actions.
- **Risks:** Old PO; separator formatting may be locale-sensitive but fixed as ASCII hyphen.
- **Study notes:** Validate ambiguity when action/application names themselves contain hyphens.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_runner_sessions.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_runner_sessions.po)
- **Purpose:** Session-control runner (logout/shutdown/restart/lock/save/switch user).
- **Important symbols/config:** Semicolon-separated keyword triggers, action labels/descriptions.
- **Dependencies/integration:** Session manager and lock/logout backend actions.
- **Risks:** Some fuzzy updates (poweroff keyword expansion, switch-user description) may affect discoverability.
- **Study notes:** High value to test trigger matching exactly because whitespace/semicolon format is strict.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_runner_shell.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_runner_shell.po)
- **Purpose:** Shell command runner strings.
- **Important symbols/config:** “Run in Terminal Window”, query description, result action “Run %1”.
- **Dependencies/integration:** KRunner command execution path and terminal invocation.
- **Risks:** Older translation baseline; mostly stable.
- **Study notes:** Ensure “Terminal Window” phrasing matches current app naming in Plasma.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_runner_webshortcuts.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_runner_webshortcuts.po)
- **Purpose:** Web-shortcut and DuckDuckGo bang syntax runner.
- **Important symbols/config:** “Search %1 for %2”, provider description, private/incognito window actions.
- **Dependencies/integration:** Web shortcut providers, browser invocation mode support.
- **Risks:** Potential duplicate wording for private/incognito depending on browser backend.
- **Study notes:** Confirm both private/incognito variants are conditionally selected, not duplicated in one UI.

### [sources/desktop/plasma-workspace/po/en_GB/plasma_wallpaper_org.kde.color.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_wallpaper_org.kde.color.po)
- **Purpose:** Solid-color wallpaper plugin config labels.
- **Important symbols/config:** “Colour” and color-picker title.
- **Dependencies/integration:** Wallpaper config QML.
- **Risks:** Tiny file, old revision; low operational risk.
- **Study notes:** Good reference for en_GB spelling policy (“Colour”).

### [sources/desktop/plasma-workspace/po/en_GB/plasma_wallpaper_org.kde.image.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasma_wallpaper_org.kde.image.po)
- **Purpose:** Main image/slideshow wallpaper plugin and CLI helper localization.
- **Important symbols/config:** Positioning/fill modes, dynamic wallpaper switching options, slideshow ordering/intervals, file/folder actions, CLI diagnostics in `plasma-apply-wallpaperimage.cpp`.
- **Dependencies/integration:** QML config UI, backend image provider, file-item action plugin, DBus/config updates for desktop/lockscreen.
- **Risks:** Several newly introduced strings are empty/fuzzy (dynamic wallpaper controls, select/unselect actions, configure button); command-line error paths are user-critical.
- **Study notes:** Validate placeholder safety in CLI errors and ensure all variant-switching options are fully translated before release.

### [sources/desktop/plasma-workspace/po/en_GB/plasmashell.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasmashell.po)
- **Purpose:** Core Plasma Shell strings for startup, OSD, panel/desktop management, crash/errors, shortcuts.
- **Important symbols/config:** Version banner variants, edit mode actions, OSD states (audio/network/touchpad/power profile), panel configuration, startup failure diagnostics.
- **Dependencies/integration:** Central shell C++ and QML across desktop/panel/corona.
- **Risks:** Mixed fuzzy/new entries (e.g., “Exit Edit Mode”, new OSD percentage string); some static 6.0 labels coexist with generic `%1` forms and may need cleanup.
- **Study notes:** High-impact file; test accelerator labels and short OSD texts for truncation.

### [sources/desktop/plasma-workspace/po/en_GB/plasmashellprivateplugin.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasmashellprivateplugin.po)
- **Purpose:** Private plugin strings for shared shell internals (calendar, widget explorer, sessions, timezone selector).
- **Important symbols/config:** Widget compatibility warnings, category taxonomy, widget install/download flow, timezone selector labels/tooltips, session lock settings descriptions.
- **Dependencies/integration:** Internal shell models/QML components consumed by multiple applets/views.
- **Risks:** Many new untranslated/fuzzy entries (timezone selector, zoom controls, “User-installed”, revised compatibility messages); this can degrade discoverability/accessibility.
- **Study notes:** Treat as cross-module glue file; prioritize strings that surface in widget explorer and timezone selection.

### [sources/desktop/plasma-workspace/po/en_GB/plasmawindowed.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/plasmawindowed.po)
- **Purpose:** Plasma Windowed host app CLI/help and window action strings.
- **Important symbols/config:** Debugger flag, keep-alive in notification area, applet argument descriptions, close action.
- **Dependencies/integration:** Windowed plasmoid runtime wrapper.
- **Risks:** Low; concise and recently revised.
- **Study notes:** Ensure “Notification Area” term stays consistent with “System Tray” wording elsewhere.

### [sources/desktop/plasma-workspace/po/en_GB/session-shortcuts-kded.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/session-shortcuts-kded.po)
- **Purpose:** KDED session-management shortcut action names.
- **Important symbols/config:** Logout/shutdown/reboot with and without confirmation; “Show Logout Screen”.
- **Dependencies/integration:** Global shortcut registration for session actions.
- **Risks:** Terminology drift risk versus session runner and lock/logout applet labels.
- **Study notes:** Keep verb capitalization/wording aligned across all session-control components.

### [sources/desktop/plasma-workspace/po/en_GB/soliduiserver.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/en_GB/soliduiserver.po)
- **Purpose:** Device access/password prompt from Solid UI server.
- **Important symbols/config:** Single active prompt string with `%1` device placeholder.
- **Dependencies/integration:** Hardware/device handling stack prompting auth.
- **Risks:** Very old PO; minimal active text but high user-impact when shown.
- **Study notes:** Verify punctuation/escaping around quoted `%1` is preserved in runtime dialogs.

