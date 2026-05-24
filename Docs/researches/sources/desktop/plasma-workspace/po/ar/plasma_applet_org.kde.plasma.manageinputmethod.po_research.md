# Research: sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012704-368721817192`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Arabic localization for the Digital Clock applet UI, config panes, timezone switching, tooltip text, and related plugin strings.
- **Important symbols/config:** Dense coverage of `CalendarView.qml`, `configAppearance.qml`, `configCalendar.qml`, `configTimeZones.qml`, `Tooltip.qml`, plus C++ plugin strings (`clipboardmenu.cpp`, `timezonemodel.cpp`); Arabic `Plural-Forms` with 6 forms.
- **Dependencies/integration role:** Bound to Plasma clock QML/C++ message IDs and KDE i18n context tags (`msgctxt`); drives visible labels for calendar/events/timezone UX.
- **Risks:** Very large historical commented-out block indicates frequent churn; potential grammatical/style inconsistencies across old/new entries; offset phrasing and punctuation can drift from runtime behavior.
- **Study notes:** Prioritize pluralized time-offset entries and timezone warnings; compare active vs removed strings to spot upstream UI changes.

## `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Arabic strings for Icon applet operations (errors, properties, open containing folder).
- **Important symbols/config:** Core entries from `iconapplet.cpp` and `qml/main.qml`; old `PO-Revision-Date` (2017) vs recent `POT` suggests lag.
- **Dependencies/integration role:** Used by icon widget file-management interactions and error reporting.
- **Risks:** Translation staleness likely for newer/changed source strings; terminology may not match newer Plasma style.
- **Study notes:** Check for untranslated/fuzzy entries in latest POT sync and verify error-message clarity.

## `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Arabic localization for lock/logout applet actions and descriptions.
- **Important symbols/config:** `data.js` action catalog (`Lock`, `Switch user`, `Shut down`, `Restart`, `Sleep`, `Hibernate`) and `ConfigGeneral.qml`.
- **Dependencies/integration role:** Supplies labels/tooltips for session/power actions exposed in applet UI.
- **Risks:** Action verbs are safety-critical; small wording ambiguity can confuse destructive actions.
- **Study notes:** Validate consistency against session runner and logout-screen terminology.

## `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Arabic text for virtual keyboard/input-method status applet.
- **Important symbols/config:** `qml/main.qml` states (`unavailable`, `disabled`, `visible`, show policies), settings entry.
- **Dependencies/integration role:** Front-end strings for input method manager and system settings module launch.
- **Risks:** State labels are similar; mistranslation can hide current mode meaning.
- **Study notes:** Verify consistency of “virtual keyboard” terminology with lockscreen/login locales.

## `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Arabic localization for media controller applet compact/expanded UI.
- **Important symbols/config:** Playback actions (`Play/Pause/Next/Previous/Stop/Quit`), shuffle/repeat, playback rate text, tooltip templates.
- **Dependencies/integration role:** Coupled with MPRIS-like player control QML (`ExpandedRepresentation.qml`, `main.qml`).
- **Risks:** Tooltip/action wording accuracy affects user control confidence; mixed legacy terms may cause inconsistency.
- **Study notes:** Recheck imperative verbs and paused/playing tooltip variants for grammatical coherence.

## `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Arabic localization for notifications applet, job progress UI, DND controls, and shortcuts.
- **Important symbols/config:** Large set across `components/*.qml`, `fileinfo.cpp`, `filemenu.cpp`, `globalshortcuts.cpp`, `main.qml`; heavy plural usage for counts/time remaining.
- **Dependencies/integration role:** Critical UX layer for notifications, file transfers, and history management.
- **Risks:** Plural forms and numeric placeholders (`%1/%2/%3`) are error-prone; mismatch can invert progress semantics.
- **Study notes:** Audit pluralized job strings first (`of` structures), then DND duration labels and OSD text consistency.

## `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Arabic localization for System Monitor applet labels and open action.
- **Important symbols/config:** Minimal entries in `package/contents/config/*.qml` and `ui/main.qml`.
- **Dependencies/integration role:** Used in widget title and quick action to launch full monitor.
- **Risks:** Older PO revision (2024) versus newer POT may miss recent strings.
- **Study notes:** Low complexity; mainly sync completeness check.

## `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Arabic localization for system tray config and expanded popup UI.
- **Important symbols/config:** `ConfigGeneral.qml` includes visibility modes, categories, icon sizing/spacing/direction, warnings about disabling tray items.
- **Dependencies/integration role:** Governs user-facing tray customization and safety messaging.
- **Risks:** Warning texts are long and nuanced; mistranslation can cause unsupported configurations and misfiled bugs.
- **Study notes:** Review cautionary `kde-kuit-format` messages and accessibility strings (`HiddenItemsView` grid description).

## `sources/desktop/plasma-workspace/po/ar/plasma_containmentactions_applauncher.po`
- **Purpose:** Arabic strings for containment action plugin that triggers app launcher behavior.
- **Important symbols/config:** `config.ui` option “Show applications by name”; plugin configuration title in `launch.cpp`.
- **Dependencies/integration role:** Desktop/panel mouse action plugin configuration UI.
- **Risks:** Sparse file with old revision; likely incomplete with newer plugin options.
- **Study notes:** Compare with latest plugin UI forms for missing entries.

## `sources/desktop/plasma-workspace/po/ar/plasma_containmentactions_contextmenu.po`
- **Purpose:** Arabic localization for containment context-menu actions.
- **Important symbols/config:** `menu.cpp` actions (`Show KRunner`, `Open Terminal`, `Lock Screen`, `Show Logout Screen`, display config, separators).
- **Dependencies/integration role:** Right-click desktop/panel contextual menu text.
- **Risks:** Action naming overlap with other components can cause inconsistency.
- **Study notes:** Align “Run command/KRunner” terminology across shell and menus.

## `sources/desktop/plasma-workspace/po/ar/plasma_containmentactions_switchwindow.po`
- **Purpose:** Arabic strings for window-switch containment action plugin.
- **Important symbols/config:** `config.ui` display-scope modes; `switch.cpp` menu title “Windows”, “All Desktops”.
- **Dependencies/integration role:** Mouse/containment action that lists windows by desktop scope.
- **Risks:** Very old translation date (2014) vs 2026 POT suggests update debt.
- **Study notes:** Verify modern desktop terminology and capitalization consistency.

## `sources/desktop/plasma-workspace/po/ar/plasma_interactiveconsole.po`
- **Purpose:** Arabic localization for Plasma interactive scripting console.
- **Important symbols/config:** `interactiveconsole.cpp` toolbar actions (`Execute`, mode switch, templates, load/save, output, runtime).
- **Dependencies/integration role:** Developer tooling for Plasma/KWin scripting.
- **Risks:** Technical terms (`runtime`, scripting modes) may be inconsistent with newer dev tools.
- **Study notes:** Validate command-style verbs and file-dialog labels for developer clarity.

## `sources/desktop/plasma-workspace/po/ar/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Arabic strings for logout/shutdown/restart screens and splash branding.
- **Important symbols/config:** Countdown plural messages, update-and-restart/shutdown actions, multi-user warning text, firmware/bootloader notices.
- **Dependencies/integration role:** Core session termination UX and splash text in look-and-feel package.
- **Risks:** High-impact action labels and countdown grammar; wrong plural/verb can mislead during power operations.
- **Study notes:** Cross-check session action wording with `session-shortcuts-kded` and lock/logout applet.

## `sources/desktop/plasma-workspace/po/ar/plasma_runner_appstream.po`
- **Purpose:** Arabic localization for KRunner AppStream runner (discover non-installed components).
- **Important symbols/config:** Runner description and action `Get %1…`.
- **Dependencies/integration role:** Integrates package discovery suggestions into KRunner.
- **Risks:** Older PO revision (2021) may miss expanded runner text.
- **Study notes:** Confirm whether trigger/help strings changed upstream.

## `sources/desktop/plasma-workspace/po/ar/plasma_runner_baloosearch.po`
- **Purpose:** Arabic strings for Baloo-backed file/content search runner.
- **Important symbols/config:** Category labels (`Audio`, `Images`, `Videos`, `Documents`, etc.), action `Open Containing Folder`.
- **Dependencies/integration role:** KRunner file search classification and action menu text.
- **Risks:** Category nouns must match Baloo result grouping; mistranslation hurts scanability.
- **Study notes:** Check plural/noun naturalness in quick-result lists.

## `sources/desktop/plasma-workspace/po/ar/plasma_runner_bookmarksrunner.po`
- **Purpose:** Arabic localization for bookmark search/list runner.
- **Important symbols/config:** Query description, keyword `bookmarks`, list command description.
- **Dependencies/integration role:** KRunner integration with browser/Konqueror bookmarks.
- **Risks:** Legacy wording and old revision likely out of sync with modern browser scope.
- **Study notes:** Verify keyword discoverability in Arabic and transliteration choices.

## `sources/desktop/plasma-workspace/po/ar/plasma_runner_calculatorrunner.po`
- **Purpose:** Arabic localization for calculator runner help/result labels.
- **Important symbols/config:** Expression help text, `Copy to Clipboard`, `Approximation`, common function prompt.
- **Dependencies/integration role:** KRunner math evaluation UX.
- **Risks:** Help text omits/changes operators if not kept current.
- **Study notes:** Ensure operator examples mirror actual parser capabilities.

## `sources/desktop/plasma-workspace/po/ar/plasma_runner_kill.po`
- **Purpose:** Arabic strings for process-termination runner and its config UI.
- **Important symbols/config:** Actions `Send SIGTERM`, `Send SIGKILL`, trigger word `kill`, sorting options, config labels.
- **Dependencies/integration role:** KRunner administrative action plugin; supports process lookup/termination.
- **Risks:** Destructive action wording must be explicit; mistranslation can cause accidental kills.
- **Study notes:** Review imperative forms and signal naming consistency.

## `sources/desktop/plasma-workspace/po/ar/plasma_runner_locations.po`
- **Purpose:** Arabic localization for location/path runner (files, URLs, mail targets).
- **Important symbols/config:** Actions `Open`, `Launch with`, `Go to`, `Send email to`.
- **Dependencies/integration role:** KRunner path/URI resolution and action dispatch.
- **Risks:** Ambiguity between open/launch/go-to can confuse selected action.
- **Study notes:** Check consistency with Dolphin/KIO terminology.

## `sources/desktop/plasma-workspace/po/ar/plasma_runner_placesrunner.po`
- **Purpose:** Arabic strings for Places runner listing file-manager locations.
- **Important symbols/config:** keyword `places`; list/find descriptions.
- **Dependencies/integration role:** KRunner access to bookmarked places.
- **Risks:** Old translation may not include newer place semantics.
- **Study notes:** Validate keyword effectiveness in Arabic query habits.

## `sources/desktop/plasma-workspace/po/ar/plasma_runner_recentdocuments.po`
- **Purpose:** Arabic localization for recent documents runner.
- **Important symbols/config:** description text and `Open Containing Folder` action.
- **Dependencies/integration role:** KRunner history-based document retrieval.
- **Risks:** Very old PO revision; likely outdated style.
- **Study notes:** Low volume; mostly sync/update quality pass.

## `sources/desktop/plasma-workspace/po/ar/plasma_runner_services.po`
- **Purpose:** Arabic strings for application/service discovery runner.
- **Important symbols/config:** Jump-list result format `%1 - %2`; query description.
- **Dependencies/integration role:** KRunner app launcher and action search.
- **Risks:** Formatter punctuation/spaces can affect readability of compound results.
- **Study notes:** Verify hyphen formatting in RTL contexts.

## `sources/desktop/plasma-workspace/po/ar/plasma_runner_sessions.po`
- **Purpose:** Arabic localization for session-management runner commands.
- **Important symbols/config:** Keyword lists for logout/shutdown/restart/lock/save/switch user; command labels.
- **Dependencies/integration role:** KRunner command interface to session actions.
- **Risks:** Keyword parsing depends on semicolon-separated forms; incorrect synonyms reduce discoverability.
- **Study notes:** Confirm Arabic trigger terms align with current KRunner matching behavior.

## `sources/desktop/plasma-workspace/po/ar/plasma_runner_shell.po`
- **Purpose:** Arabic strings for shell-command runner.
- **Important symbols/config:** `Run in Terminal Window`, matching syntax help, `Run %1`.
- **Dependencies/integration role:** Executes command-line queries from KRunner.
- **Risks:** Command execution UX is safety-sensitive; labels should clearly indicate terminal execution.
- **Study notes:** Recheck older config/help text for removed features.

## `sources/desktop/plasma-workspace/po/ar/plasma_runner_webshortcuts.po`
- **Purpose:** Arabic localization for web-shortcut runner and DuckDuckGo bangs.
- **Important symbols/config:** `Search %1 for %2`, browser query description, private/incognito window actions.
- **Dependencies/integration role:** Integrates KDE web shortcuts provider into KRunner.
- **Risks:** Privacy-mode wording must distinguish private vs incognito clearly.
- **Study notes:** Validate consistency with browser-facing Arabic terms used elsewhere in KDE.

## `sources/desktop/plasma-workspace/po/ar/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Arabic localization for solid-color wallpaper plugin config.
- **Important symbols/config:** `Color:` and `Select Background Color`.
- **Dependencies/integration role:** Minimal wallpaper configuration UI.
- **Risks:** Very old PO; low risk but possible style mismatch.
- **Study notes:** Straightforward sync candidate.

## `sources/desktop/plasma-workspace/po/ar/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Arabic localization for image/slideshow wallpaper plugin, CLI helper, and file-item action plugin.
- **Important symbols/config:** Extensive QML config (`Positioning`, dynamic wallpapers switching logic, slideshow order/timer/folders), CLI messages in `plasma-apply-wallpaperimage.cpp`, context menu “Set as Wallpaper” targets.
- **Dependencies/integration role:** Desktop and lockscreen wallpaper workflows, including command-line and file-manager integration.
- **Risks:** Placeholder-heavy errors (`%1`) and mode names (fill/scale) can desync from code behavior; mixed legacy removed strings indicate ongoing feature churn.
- **Study notes:** Focus validation on dynamic wallpaper mode labels and CLI error clarity.

## `sources/desktop/plasma-workspace/po/ar/plasmashell.po`
- **Purpose:** Arabic localization for core Plasma Shell runtime, OSD messages, desktop/panel actions, startup errors, and shell CLI options.
- **Important symbols/config:** Major coverage in `desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`; includes preview-banner controls and power/profile OSD strings.
- **Dependencies/integration role:** Central shell UX text across desktop interaction, panel management, and system feedback.
- **Risks:** Some strings appear version-hardcoded (`KDE Plasma 6.0 ...`) and may age quickly; OSD short labels must stay concise and unambiguous.
- **Study notes:** Audit volatile version-label strings and safety-critical startup/error messaging.

## `sources/desktop/plasma-workspace/po/ar/plasmashellprivateplugin.po`
- **Purpose:** Arabic localization for internal shell private plugin components (calendar, widget explorer, session/private settings, timezone selector).
- **Important symbols/config:** Wide spread across calendar QML, `widgetexplorer.cpp` categories/filters/install actions, compatibility warnings in `plasmaappletitemmodel.cpp`, `kscreenlockersettings.kcfg` labels.
- **Dependencies/integration role:** Shared infrastructure strings used by many shell subfeatures (widget browser, timezone UI, session internals).
- **Risks:** Category taxonomy and compatibility warnings are user-decision-critical; mistranslations may mislead install/update choices.
- **Study notes:** Check consistency of widget terminology (“widget/plasmoid”) and KConfig descriptions.

## `sources/desktop/plasma-workspace/po/ar/plasmawindowed.po`
- **Purpose:** Arabic strings for `plasmawindowed` executable and runtime options.
- **Important symbols/config:** CLI/help text in `main.cpp`, applet lifecycle option (keep alive in notification area), close action.
- **Dependencies/integration role:** Runs a plasmoid in a standalone window.
- **Risks:** Option descriptions should be precise; unclear wording affects daemon-like behavior expectations.
- **Study notes:** Verify consistency with standard Plasma CLI wording.

## `sources/desktop/plasma-workspace/po/ar/session-shortcuts-kded.po`
- **Purpose:** Arabic localization for session-management global shortcut actions.
- **Important symbols/config:** Action names for logout/shutdown/reboot with and without confirmation.
- **Dependencies/integration role:** KDED module exposing session shortcuts and action labels.
- **Risks:** High-impact actions; must clearly differentiate confirmed vs no-confirm variants.
- **Study notes:** Cross-check with look-and-feel/logout applet terminology for exact matching.

## `sources/desktop/plasma-workspace/po/ar/soliduiserver.po`
- **Purpose:** Arabic localization for Solid UI server password prompt on protected devices.
- **Important symbols/config:** Single active prompt string with `%1` device placeholder.
- **Dependencies/integration role:** Hardware/device access authentication messaging.
- **Risks:** Extremely old translation revision (2008) and mixed gender phrasing (“إليه/إليها”) may feel dated/inconsistent.
- **Study notes:** Candidate for modernization and style alignment with current KDE Arabic guidelines.

