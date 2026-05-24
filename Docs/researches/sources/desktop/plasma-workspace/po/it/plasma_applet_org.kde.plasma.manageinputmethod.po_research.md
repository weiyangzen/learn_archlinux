# Research: sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012857-34ad9118af6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Italian localization for Digital Clock applet UI across calendar, time zones, formatting, tooltip text, and clipboard formats.
- **Important symbols/config:** Rich `msgctxt` usage (`@action:button`, `@label:listbox`, plural entries in `main.qml` hour offsets); `Plural-Forms: nplurals=2`.
- **Dependencies/integration:** Tied to QML/C++ sources (`CalendarView.qml`, `config*.qml`, `Tooltip.qml`, `plugin/*.cpp`) in plasma-workspace.
- **Risks:** Very large obsolete (`#~`) legacy block suggests churn; translation drift risk on UX wording consistency (e.g., ellipsis style, time-zone terms).
- **Study notes:** Good reference for current Digital Clock feature surface (time zone switching, regional settings, event/calendar hooks, missing-timezone warnings).

## `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Italian strings for the Icon applet (file/folder actions and error reporting).
- **Important symbols/config:** Error paths around icon widget folder creation/copy; action labels like “Open Containing Folder”, “Properties”.
- **Dependencies/integration:** Maps to `iconapplet.cpp` and `qml/main.qml`.
- **Risks:** PO revision is old (2017) vs modern POT date; likely untranslated/new-fuzzy gaps elsewhere.
- **Study notes:** Useful for tracing file-operation failure UX in icon applet lifecycle.

## `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout plasmoid actions (lock, switch user, shutdown/restart/logout/sleep/hibernate).
- **Important symbols/config:** Action descriptors in `data.js`; “Unavailable” state in config UI.
- **Dependencies/integration:** Connects applet menu/actions to session/power backends.
- **Risks:** Contains fuzzy obsolete section; historical renames/capitalization may cause inconsistent terminology.
- **Study notes:** Good map of user-facing action taxonomy for session and power operations.

## `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Italian strings for virtual keyboard/input method status and controls.
- **Important symbols/config:** States: unavailable/disabled/visible/mode by input device; config launcher action.
- **Dependencies/integration:** QML-only surface (`qml/main.qml`) likely bound to input method daemon state.
- **Risks:** Rapidly changing feature area; state labels must stay synchronized with backend behavior.
- **Study notes:** Concise, modern file; helpful for auditing virtual-keyboard UX wording.

## `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media controller applet (transport controls, shuffle/repeat, playback rate, tooltips).
- **Important symbols/config:** Context-sensitive play/pause/open/quit labels; playback rate formatting (`%1x`, “Normal”).
- **Dependencies/integration:** Bound to MPRIS/player integration via `main.qml` and `ExpandedRepresentation.qml`.
- **Risks:** PO revision predates POT; newer media features may be missing localized updates.
- **Study notes:** Captures panel tooltip gestures (middle-click, scroll volume) and expanded control semantics.

## `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Italian localization for notifications/jobs applet, including DND modes, job progress, reply actions.
- **Important symbols/config:** Strong plural coverage (mins/hours/jobs/items), short OSD-style strings, context-rich action labels.
- **Dependencies/integration:** QML components + C++ helpers (`filemenu.cpp`, `fileinfo.cpp`, `globalshortcuts.cpp`).
- **Risks:** High-string-volume module; small inconsistencies (ellipsis punctuation variants) can accumulate.
- **Study notes:** Central source for notification UX states (service unavailable, grouping, DND scheduling, history clearing).

## `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Localization for System Monitor applet shell/config labels.
- **Important symbols/config:** “Appearance”, `%1 Details`, sensor detail labels, launcher action.
- **Dependencies/integration:** QML package config and panel popup.
- **Risks:** Old PO revision (2023) vs newer POT indicates potential stale coverage.
- **Study notes:** Minimal file; useful pointer to applet entry points, not deep metric vocabulary.

## `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Italian strings for System Tray behavior, configuration, visibility policies, sizing/spacing/direction.
- **Important symbols/config:** Visibility enum set (relevant/always/popup/never), risk warnings for disabling tray-dependent widgets.
- **Dependencies/integration:** QML config + expanded representation + hidden-items view.
- **Risks:** Behavior warnings are safety-critical; translation clarity directly affects user breakage risk.
- **Study notes:** Key file for understanding tray governance and user-facing tradeoffs in Plasma 6 era.

## `sources/desktop/plasma-workspace/po/it/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin that triggers app launcher behavior.
- **Important symbols/config:** Checkbox “Show applications by name”; plugin config title.
- **Dependencies/integration:** `config.ui` + `launch.cpp` plugin action path.
- **Risks:** Sparse file, older PO; likely stable but may miss newer options.
- **Study notes:** Good baseline for containment action plugin naming conventions.

## `sources/desktop/plasma-workspace/po/it/plasma_containmentactions_contextmenu.po`
- **Purpose:** Strings for desktop/context-menu containment actions (KRunner, terminal, lock/logout, display config).
- **Important symbols/config:** Menu tokens like `[Separator]`, `[Other Actions]`, wallpaper action section.
- **Dependencies/integration:** `menu.cpp` action construction for containment context menu.
- **Risks:** Old + obsolete entries show action evolution; command naming can diverge from current UX standards.
- **Study notes:** Useful for mapping default desktop right-click action set.

## `sources/desktop/plasma-workspace/po/it/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for containment action plugin that lists/switches windows.
- **Important symbols/config:** Display mode radio options (flat list/submenu by desktop/current desktop only).
- **Dependencies/integration:** `config.ui` + `switch.cpp` menu-building for window lists.
- **Risks:** Very old PO (2014) vs modern POT (2026); likely stale/unreviewed.
- **Study notes:** Core semantics still clear: per-desktop scoping and “All Desktops” grouping.

## `sources/desktop/plasma-workspace/po/it/plasma_interactiveconsole.po`
- **Purpose:** Italian localization for Plasma interactive scripting console (Plasma/KWin modes).
- **Important symbols/config:** Execute/load/save/output/runtime strings; mode switch toolbar labels.
- **Dependencies/integration:** `interactiveconsole.cpp` UX around script file IO and execution.
- **Risks:** Developer-facing tool; unclear translation can hinder debugging workflows.
- **Study notes:** Good source for script-console user flow and error messaging surface.

## `sources/desktop/plasma-workspace/po/it/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Strings for logout/splash look-and-feel package (countdowns, restart/shutdown/update actions, warnings).
- **Important symbols/config:** Pluralized countdowns and multi-user data-loss warning; firmware/boot-loader intent messages.
- **Dependencies/integration:** `contents/logout/Logout.qml`, `contents/splash/Splash.qml`.
- **Risks:** Critical session-ending actions require precise wording; mistranslation can cause destructive user choices.
- **Study notes:** Strong reference for session-action UX and update-aware reboot/shutdown variants.

## `sources/desktop/plasma-workspace/po/it/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream plugin (discover non-installed software).
- **Important symbols/config:** Query description and “Get %1…” action.
- **Dependencies/integration:** `appstreamrunner.cpp` runner metadata and match action text.
- **Risks:** Old PO revision can miss newer runner hints.
- **Study notes:** Minimal but important for software discovery search intent.

## `sources/desktop/plasma-workspace/po/it/plasma_runner_baloosearch.po`
- **Purpose:** Italian strings for Baloo-backed file search runner.
- **Important symbols/config:** Category labels (Audio, Images, Documents, etc.), “Open Containing Folder”.
- **Dependencies/integration:** `baloosearchrunner.cpp` and Baloo index search pipeline.
- **Risks:** Category nouns need stable plural behavior; small wording shifts affect search result clarity.
- **Study notes:** Good taxonomy reference for file-type grouping in KRunner results.

## `sources/desktop/plasma-workspace/po/it/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for web-browser bookmarks runner.
- **Important symbols/config:** Trigger keyword `bookmarks`; list-all and query-match descriptions.
- **Dependencies/integration:** `bookmarksrunner.cpp`, likely KIO/bookmark providers.
- **Risks:** Very old PO can lag behind modern browser integration nuances.
- **Study notes:** Useful for runner command discoverability strings.

## `sources/desktop/plasma-workspace/po/it/plasma_runner_calculatorrunner.po`
- **Purpose:** Strings for calculator runner (expression evaluation and clipboard copy).
- **Important symbols/config:** Supported symbol hint (`+ - / * ! ^`), approximation marker.
- **Dependencies/integration:** `calculatorrunner.cpp` parser/evaluator output actions.
- **Risks:** Mathematical terminology precision is important; tiny punctuation/spacing issues can confuse.
- **Study notes:** Captures runner educational hinting (“Enter a common math function”).

## `sources/desktop/plasma-workspace/po/it/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination runner and its config module.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word, sorting criteria.
- **Dependencies/integration:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Risks:** Safety-sensitive action labels; mistranslation can lead to unintended process kills.
- **Study notes:** Good for studying how dangerous runner actions are exposed with explicit signal choice.

## `sources/desktop/plasma-workspace/po/it/plasma_runner_locations.po`
- **Purpose:** Strings for location runner (local paths, network locations, URLs, mailto).
- **Important symbols/config:** Actions: Open, Launch with, Go to, Send email.
- **Dependencies/integration:** `locationrunner.cpp`, likely KIO URL handling.
- **Risks:** Old localization may not reflect modern URI handling edge cases.
- **Study notes:** Shows broad resolver intent from a single query token type.

## `sources/desktop/plasma-workspace/po/it/plasma_runner_placesrunner.po`
- **Purpose:** Localization for “places” runner (file manager locations).
- **Important symbols/config:** Trigger keyword `places`; list-all vs query match descriptions.
- **Dependencies/integration:** `placesrunner.cpp`, integration with file manager places model.
- **Risks:** Legacy wording (“risorse”) may not match current Dolphin/Plasma terminology.
- **Study notes:** Very concise file, useful for trigger discoverability checks.

## `sources/desktop/plasma-workspace/po/it/plasma_runner_recentdocuments.po`
- **Purpose:** Strings for recent-documents runner.
- **Important symbols/config:** Query description and “Open Containing Folder” action.
- **Dependencies/integration:** `recentdocuments.cpp`, recent-doc history provider.
- **Risks:** Old PO; could miss privacy/history-control wording introduced later.
- **Study notes:** Small module; useful for consistency with other “Open containing folder” translations.

## `sources/desktop/plasma-workspace/po/it/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner search and jump-list display.
- **Important symbols/config:** Composite match format `%1 - %2`; app search description.
- **Dependencies/integration:** `servicerunner.cpp` app metadata and action surfacing.
- **Risks:** Outdated PO revision may miss newer service categories/actions.
- **Study notes:** Core to launcher-like search result phrasing in KRunner.

## `sources/desktop/plasma-workspace/po/it/plasma_runner_sessions.po`
- **Purpose:** Session-management runner strings (logout, shutdown, reboot, lock, save session, switch user).
- **Important symbols/config:** Keyword sets split by semicolons; command labels and help text.
- **Dependencies/integration:** `sessionrunner.cpp` hooks to session/power management.
- **Risks:** Keyword translation quality directly impacts command discoverability in Italian.
- **Study notes:** Strong example of localized trigger vocabulary design.

## `sources/desktop/plasma-workspace/po/it/plasma_runner_shell.po`
- **Purpose:** Localization for shell-command runner execution and terminal mode action.
- **Important symbols/config:** “Run in Terminal Window”, query-matching shell syntax hint.
- **Dependencies/integration:** `shellrunner.cpp`, command execution subsystem.
- **Risks:** Security-sensitive UX; unclear wording may encourage unsafe command execution.
- **Study notes:** Legacy obsolete block reveals previously richer “run as user/priority” UI history.

## `sources/desktop/plasma-workspace/po/it/plasma_runner_webshortcuts.po`
- **Purpose:** Strings for web shortcuts runner (search providers, bangs, private/incognito mode).
- **Important symbols/config:** “Search %1 for %2”, DuckDuckGo bang syntax hint, private/incognito variants.
- **Dependencies/integration:** `webshortcutrunner.cpp`, web shortcut providers and browser launch.
- **Risks:** Old PO vs newer POT can leave provider-specific UX partially untranslated.
- **Study notes:** Useful for comparing query-template localization patterns across runners.

## `sources/desktop/plasma-workspace/po/it/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Color chooser label/title.
- **Dependencies/integration:** `contents/ui/config.qml` in color wallpaper package.
- **Risks:** Very old PO; low functional risk due to tiny string set.
- **Study notes:** Minimal reference for wallpaper config UI conventions.

## `sources/desktop/plasma-workspace/po/it/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization set for image/slideshow wallpaper plugin and CLI/helper tools.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching policy, slideshow ordering/timing, folder/image management, CLI error messages.
- **Dependencies/integration:** QML UI, `plasma-apply-wallpaperimage.cpp`, backend/plugin code, file item action plugin.
- **Risks:** High complexity; mixed ellipsis styles and many obsolete strings increase maintenance burden.
- **Study notes:** Primary source for wallpaper UX/features, including lockscreen/desktop dual-target actions and dynamic light/dark/day-night logic.

## `sources/desktop/plasma-workspace/po/it/plasmashell.po`
- **Purpose:** Core Plasma Shell localization: startup/errors, desktop/panel controls, OSD messages, activity/task actions.
- **Important symbols/config:** Version banner variants (Dev/Beta/RC), panel config toggles, OSD status strings (audio, touchpad, wifi, bluetooth, power profile), CLI options.
- **Dependencies/integration:** Multiple C++ units (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `shellcorona.cpp`, etc.).
- **Risks:** Central UX file; stale/inconsistent terms can impact shell-wide discoverability and diagnostics.
- **Study notes:** Excellent map of shell responsibilities and user-visible control surfaces in Plasma 6.

## `sources/desktop/plasma-workspace/po/it/plasmashellprivateplugin.po`
- **Purpose:** Localization for internal shell plugin components (calendar, widget explorer, session model, timezone selector, compatibility warnings).
- **Important symbols/config:** Widget category taxonomy, compatibility error templates, timezone selector labels, screen lock setting descriptions.
- **Dependencies/integration:** Private plugin C++/QML modules (`shellprivate/*`, calendar QML, session settings KCFG).
- **Risks:** Broad scope; category/compatibility wording must remain accurate to avoid user confusion.
- **Study notes:** Key file for internal framework-level UX rather than single applet behavior.

## `sources/desktop/plasma-workspace/po/it/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` app (running plasmoids in standalone windows).
- **Important symbols/config:** CLI/help options, “stay alive in notification area”, applet argument passing.
- **Dependencies/integration:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Risks:** Old PO revision; command-line help text may lag option changes.
- **Study notes:** Good for understanding windowed plasmoid runtime semantics.

## `sources/desktop/plasma-workspace/po/it/session-shortcuts-kded.po`
- **Purpose:** Strings for KDED session-management global shortcuts.
- **Important symbols/config:** Actions with/without confirmation for logout/shutdown/reboot.
- **Dependencies/integration:** `main.cpp` in session-shortcuts daemon module.
- **Risks:** Critical action naming consistency with other session modules is important.
- **Study notes:** Compact shortcut action registry for session control.

## `sources/desktop/plasma-workspace/po/it/soliduiserver.po`
- **Purpose:** Localization for Solid UI server device/password prompt.
- **Important symbols/config:** Password-required access message with device placeholder `%1`.
- **Dependencies/integration:** `soliduiserver.cpp` device interaction prompts.
- **Risks:** Very old PO; security prompt wording may not match modern UX tone.
- **Study notes:** Minimal but security-relevant message path for removable/storage device access.

