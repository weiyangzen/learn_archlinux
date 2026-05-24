# Research: sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012801-fdf796aa9880`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Finnish localization for the Digital Clock applet (clock, calendar popup, time zones, tooltip, clipboard time formats).
- **Important symbols/config:** Strings tied to `CalendarView.qml`, `configAppearance.qml`, `configCalendar.qml`, `configTimeZones.qml`, `main.qml`, and plugin C++ files (`clipboardmenu.cpp`, `timezonemodel.cpp`); plural handling for hour offsets; heavy use of `msgctxt` for UI semantics.
- **Dependencies:** Plasma applet QML UI, time zone model, calendar/event integration, Qt date/time format docs link.
- **Integration role:** Supplies runtime UI text across applet view, settings pages, tooltips, and context actions.
- **Risks:** Several untranslated current entries (`msgstr ""` in time-offset and middle-click tooltip strings); very large obsolete block (`#~`) can hide drift/noise during review.
- **Study notes:** Prioritize untranslated active entries and verify plural/offset grammar in Finnish for `%1/%2` formatted times.

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Finnish strings for icon applet actions and file-operation errors.
- **Important symbols/config:** `iconapplet.cpp` errors and actions (`Open Containing Folder`, `Properties`), `qml/main.qml`.
- **Dependencies:** File-system operations (create/copy desktop file), icon widget lifecycle.
- **Integration role:** User-facing diagnostics when icon-widget setup fails.
- **Risks:** PO revision is old (2017) vs recent POT date, so untranslated new strings are likely elsewhere.
- **Study notes:** Check consistency of “Open Containing Folder” wording vs other modules.

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout applet actions (lock, switch user, shutdown, reboot, sleep, hibernate).
- **Important symbols/config:** `data.js` action labels/tooltips, `ConfigGeneral.qml` availability state.
- **Dependencies:** Session/power management backends and capability detection.
- **Integration role:** Text for quick session/power controls in panel/widget.
- **Risks:** Contains fuzzy obsolete entries; terminology choice “Show logout screen” translated as shutdown options may diverge from upstream intent.
- **Study notes:** Validate action semantics against actual UI flow (logout dialog vs power menu).

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Strings for virtual keyboard management applet.
- **Important symbols/config:** `qml/main.qml` states: unavailable/disabled/visible/show rules; settings launcher.
- **Dependencies:** Virtual keyboard subsystem state exposure.
- **Integration role:** Status indicator + quick toggles for on-screen keyboard behavior.
- **Risks:** Fuzzy new strings for “show on non-mouse input” and “show with all input devices”; PO revision (2022) is behind POT (2026).
- **Study notes:** Confirm final Finnish distinctions for policy states (conditional vs always-on visibility).

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media controller applet (playback controls, speed, tooltips).
- **Important symbols/config:** `ExpandedRepresentation.qml`, `main.qml`; actions (shuffle, repeat, previous/play/pause/next, open/stop/quit).
- **Dependencies:** MPRIS/media player integration and playback metadata.
- **Integration role:** User-visible control surface and tray/panel tooltip text.
- **Risks:** Minor string consistency issues possible in paused/play tooltip variants; old obsolete strings may confuse diff review.
- **Study notes:** Verify punctuation/wording symmetry across playing vs paused tooltips.

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Large localization surface for notifications/jobs UI, DND, history, actions, file menu integration.
- **Important symbols/config:** Components across QML (`HeadingButtons`, `JobDetails`, `FullRepresentation`, etc.), C++ (`filemenu.cpp`, `globalshortcuts.cpp`).
- **Dependencies:** Notification service backend, file transfer jobs, global shortcuts/OSD.
- **Integration role:** Core UX text for notification center behavior and job progress.
- **Risks:** Multiple fuzzy active entries (`%3 of %2 file/folder/item`, shortcut labels) indicate placeholder changes not fully validated; nuanced DND strings rely on context.
- **Study notes:** Re-check all format placeholders and plural forms after upstream variable-count changes.

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Minimal strings for System Monitor applet config and launcher action.
- **Important symbols/config:** `config.qml`, `main.qml` labels and “Open System Monitor…”.
- **Dependencies:** System monitor app integration and sensor display.
- **Integration role:** Naming and navigation text for compact monitor widget.
- **Risks:** PO revision (2023) is older than POT; likely low coverage risk due small surface.
- **Study notes:** Confirm `%1 Details` formatting reads naturally in Finnish across sensor names.

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for system tray configuration UI and expanded tray interactions.
- **Important symbols/config:** `ConfigGeneral.qml` options for visibility, icon size/spacing/direction, warnings about disabling tray items; expander/hidden-items strings.
- **Dependencies:** Tray item categorization and panel geometry/touch mode logic.
- **Integration role:** Governs user comprehension of tray behavior and risk warnings.
- **Risks:** Several untranslated/fuzzy active strings (e.g., `Quit %1`, spacing label, direction labels); high UX impact.
- **Study notes:** Prioritize completion of new layout-control labels; ensure warning tone remains precise and non-ambiguous.

## `sources/desktop/plasma-workspace/po/fi/plasma_containmentactions_applauncher.po`
- **Purpose:** Strings for containment action plugin that opens app launcher.
- **Important symbols/config:** `config.ui` checkbox (“show apps by name”), `launch.cpp` plugin config title.
- **Dependencies:** Containment action framework.
- **Integration role:** Desktop/panel mouse-action plugin configuration text.
- **Risks:** Old PO revision (2021) may lag minor wording updates.
- **Study notes:** Low complexity; mostly stable terminology.

## `sources/desktop/plasma-workspace/po/fi/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop context-menu containment actions.
- **Important symbols/config:** Actions in `menu.cpp` (KRunner, Terminal, Lock, Logout screen, Display config, separators, wallpaper actions).
- **Dependencies:** Session controls, terminal launcher, display settings modules.
- **Integration role:** Maps right-click desktop actions to Finnish labels.
- **Risks:** Ambiguity around “Show Logout Screen” translation persists across modules.
- **Study notes:** Keep wording aligned with `session-shortcuts-kded` and lock/logout applet.

## `sources/desktop/plasma-workspace/po/fi/plasma_containmentactions_switchwindow.po`
- **Purpose:** Strings for switch-window containment action plugin.
- **Important symbols/config:** `config.ui` modes (all windows/submenu per desktop/current desktop), `switch.cpp` labels.
- **Dependencies:** Virtual desktop/window enumeration.
- **Integration role:** Controls how window list is presented from containment action.
- **Risks:** Very old PO revision (2014); likely stale style/terminology.
- **Study notes:** Good candidate for modernization pass (consistency with current desktop vocabulary).

## `sources/desktop/plasma-workspace/po/fi/plasma_interactiveconsole.po`
- **Purpose:** Localization for Plasma interactive scripting console.
- **Important symbols/config:** `interactiveconsole.cpp` toolbar actions, editor/output panes, open/save/load/execute/runtime/error strings.
- **Dependencies:** Plasma/KWin scripting runtime and file dialogs.
- **Integration role:** Developer tooling UI text.
- **Risks:** Moderate due technical phrasing; otherwise compact.
- **Study notes:** Ensure “Execute/Use/Load” distinctions remain clear for script vs template actions.

## `sources/desktop/plasma-workspace/po/fi/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Strings for logout/reboot/shutdown screens and splash messaging.
- **Important symbols/config:** `Logout.qml` countdown/status/actions, firmware/UEFI/boot-loader notices, update-install actions; `Splash.qml` branding line.
- **Dependencies:** Session manager, update system integration, firmware boot options.
- **Integration role:** High-visibility system session UI text.
- **Risks:** Fuzzy active entries for newer firmware and boot-entry phrasing; countdown messages must preserve `%1` plural correctness.
- **Study notes:** Validate short-button constraints and imperative action tone.

## `sources/desktop/plasma-workspace/po/fi/plasma_runner_appstream.po`
- **Purpose:** Runner strings for finding/installing non-installed AppStream components.
- **Important symbols/config:** Query description with `:q:`, action “Get %1…”.
- **Dependencies:** KRunner + AppStream metadata/provider.
- **Integration role:** Enables software discovery directly from runner.
- **Risks:** Very small surface, but PO is old (2021).
- **Study notes:** Verify “components” translation matches current AppStream terminology in Finnish.

## `sources/desktop/plasma-workspace/po/fi/plasma_runner_baloosearch.po`
- **Purpose:** File-search runner localization (Baloo-backed).
- **Important symbols/config:** `baloosearchrunner.cpp` category labels (Audio/Images/Videos/etc.), action “Open Containing Folder”.
- **Dependencies:** Baloo indexer and KRunner runner API.
- **Integration role:** Search result labeling/filter semantics.
- **Risks:** One active untranslated string (`File Search`).
- **Study notes:** Confirm category nouns are pluralized consistently as result groups.

## `sources/desktop/plasma-workspace/po/fi/plasma_runner_bookmarksrunner.po`
- **Purpose:** Runner strings for browser bookmark lookup/listing.
- **Important symbols/config:** Query help text, trigger keyword `bookmarks`.
- **Dependencies:** Browser bookmark sources + KRunner.
- **Integration role:** Quick navigation to bookmarked URLs.
- **Risks:** Minimal; old translator metadata mix.
- **Study notes:** Ensure trigger word localization strategy is intentional (Finnish users may still type English keyword).

## `sources/desktop/plasma-workspace/po/fi/plasma_runner_calculatorrunner.po`
- **Purpose:** Calculator runner localization.
- **Important symbols/config:** Clipboard action, parser capability description (`+, -, /, *, !, ^`), approximation marker.
- **Dependencies:** KRunner expression parser/calculation engine.
- **Integration role:** In-runner math evaluation UX.
- **Risks:** Description mentions symbols; drift if parser supports additional syntax.
- **Study notes:** Check that Finnish explanatory string still matches actual accepted operators/functions.

## `sources/desktop/plasma-workspace/po/fi/plasma_runner_kill.po`
- **Purpose:** Runner for terminating processes.
- **Important symbols/config:** Actions `SIGTERM`/`SIGKILL`, trigger word `kill`, config UI sorting and trigger-word options.
- **Dependencies:** Process listing/signaling and KRunner config module.
- **Integration role:** Admin-style quick process termination interface.
- **Risks:** Translation of technical terms (PID, CPU sorting) must remain exact; tooltip already signals uncertainty (“not sure this will take effect”).
- **Study notes:** Validate whether localized trigger word should stay `kill` for discoverability.

## `sources/desktop/plasma-workspace/po/fi/plasma_runner_locations.po`
- **Purpose:** Runner for local/network/internet location matching.
- **Important symbols/config:** Open/Launch-with/Go-to/Send-email actions.
- **Dependencies:** URL detection, file opener, mailto handling.
- **Integration role:** General path/URI resolver in KRunner.
- **Risks:** Very old PO (2013) may not reflect current runner behavior nuances.
- **Study notes:** Revisit infinitive/imperative consistency across open/go/launch verbs.

## `sources/desktop/plasma-workspace/po/fi/plasma_runner_placesrunner.po`
- **Purpose:** Runner for file manager “Places”.
- **Important symbols/config:** Trigger `places`, list/find descriptions.
- **Dependencies:** KFile places model and KRunner.
- **Integration role:** Fast access to bookmarked/storage locations.
- **Risks:** Trigger keyword left in English (`places`) by design; possible localization/discoverability tradeoff.
- **Study notes:** Confirm if alias keywords in Finnish are supported elsewhere.

## `sources/desktop/plasma-workspace/po/fi/plasma_runner_recentdocuments.po`
- **Purpose:** Runner for recently used documents.
- **Important symbols/config:** Query description and “Open Containing Folder” action.
- **Dependencies:** Recent-documents data source and launcher integration.
- **Integration role:** Recall/reopen workflow from KRunner.
- **Risks:** Old PO (2016); wording still generic and likely stable.
- **Study notes:** Keep “documents” vs “files” distinction aligned with KDE-wide terminology.

## `sources/desktop/plasma-workspace/po/fi/plasma_runner_services.po`
- **Purpose:** Application/service launcher runner strings.
- **Important symbols/config:** Jump-list formatting `%1 - %2`, app search description.
- **Dependencies:** Service metadata (desktop files) and jump-list actions.
- **Integration role:** Core app discovery in KRunner.
- **Risks:** Small set, but old PO revision may miss newer capabilities.
- **Study notes:** Confirm en dash/hyphen formatting stays consistent with locale style.

## `sources/desktop/plasma-workspace/po/fi/plasma_runner_sessions.po`
- **Purpose:** Session-control runner (logout/shutdown/restart/lock/save session/switch user).
- **Important symbols/config:** Localized keyword triggers (semicolon-separated), command labels, capability descriptions.
- **Dependencies:** Session manager and KRunner command runner.
- **Integration role:** Natural-language power/session commands from launcher.
- **Risks:** Trigger localization quality directly affects discoverability; some English legacy forms remain only in obsolete section.
- **Study notes:** Validate that Finnish triggers match common user phrasing and do not conflict with other runners.

## `sources/desktop/plasma-workspace/po/fi/plasma_runner_shell.po`
- **Purpose:** Shell-command runner localization.
- **Important symbols/config:** “Run in Terminal Window”, syntax description, “Run %1”.
- **Dependencies:** Shell command resolver and terminal execution hook.
- **Integration role:** Direct command execution path in KRunner.
- **Risks:** Very old PO (2016) but tiny surface.
- **Study notes:** Confirm “common shell syntax” description still accurate for current parser behavior.

## `sources/desktop/plasma-workspace/po/fi/plasma_runner_webshortcuts.po`
- **Purpose:** Runner for web shortcut engines and DuckDuckGo bang syntax.
- **Important symbols/config:** `Search %1 for %2`, shortcut description, private/incognito action variants.
- **Dependencies:** KDE web shortcuts provider and browser invocation.
- **Integration role:** Fast web search dispatch from KRunner.
- **Risks:** Complex localization pattern (`|/|` grammar transforms) increases maintenance complexity.
- **Study notes:** Re-check grammar rule expansions for engine names in Finnish cases.

## `sources/desktop/plasma-workspace/po/fi/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Strings for solid-color wallpaper plugin config.
- **Important symbols/config:** `Color:` and color picker title.
- **Dependencies:** Wallpaper config UI only.
- **Integration role:** Minimal plugin settings text.
- **Risks:** Old PO (2015), but very stable.
- **Study notes:** No major risk beyond consistency with image wallpaper color-picker wording.

## `sources/desktop/plasma-workspace/po/fi/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Extensive localization for image/slideshow wallpaper plugin and CLI helper.
- **Important symbols/config:** QML config (positioning, dynamic variants, slideshow ordering/timing/folders), context actions, `plasma-apply-wallpaperimage.cpp` CLI diagnostics, DBus error handling.
- **Dependencies:** Wallpaper backend plugin, file dialogs, KPackage wallpaper packages, lockscreen integration.
- **Integration role:** Primary desktop wallpaper configuration and automation text surface.
- **Risks:** Large scope with many placeholders and user-facing error strings; correctness critical for CLI diagnostics and destructive actions (remove wallpaper/folder).
- **Study notes:** Verify translation of fill-mode technical names and dynamic wallpaper switching modes against actual option semantics.

## `sources/desktop/plasma-workspace/po/fi/plasmashell.po`
- **Purpose:** Core Plasma Shell localization (startup, banners, OSD, panel/desktop actions, errors, CLI options).
- **Important symbols/config:** `desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.; includes preview-banner hide flow and OpenGL failure messaging.
- **Dependencies:** Shell runtime, panel system, global actions, OSD subsystem, bug-report links.
- **Integration role:** Central shell UX and diagnostics text; high-impact.
- **Risks:** Some strings are version-specific (“KDE Plasma 6.0 …”) and can age; OSD short-text constraints increase translation risk.
- **Study notes:** Ensure concise OSD labels remain readable; review preview-banner hide warning for exact config-key instructions.

## `sources/desktop/plasma-workspace/po/fi/plasmashellprivateplugin.po`
- **Purpose:** Internal/private plugin localization covering calendar helpers, widget explorer, timezone selector, session settings.
- **Important symbols/config:** Calendar day/month navigation, widget compatibility warnings, applet categories, widget install/download flows, timezone selector labels, kcfg entries for screen lock.
- **Dependencies:** Private shell components (calendar, widget explorer, timezone UI, session settings).
- **Integration role:** Shared internal strings used by multiple shell subsystems.
- **Risks:** Several fuzzy active compatibility-warning strings; nuanced compatibility messaging can mislead users if placeholders or “older/newer” direction is wrong.
- **Study notes:** Prioritize validation of compatibility warnings (`Plasma %1/%2`) and timezone selector accessibility labels.

## `sources/desktop/plasma-workspace/po/fi/plasmawindowed.po`
- **Purpose:** Localization for Plasma Windowed host app (running plasmoids in standalone windows).
- **Important symbols/config:** CLI options in `main.cpp`, keep-alive-in-notification-area behavior, open applet/arguments, window close action.
- **Dependencies:** Plasma windowed corona/view runtime.
- **Integration role:** Developer/user utility for standalone plasmoid execution.
- **Risks:** Small scope; wording bug visible (“The applet to open.” translated as already-open state).
- **Study notes:** Re-check imperative/help-text style for CLI option descriptions.

## `sources/desktop/plasma-workspace/po/fi/session-shortcuts-kded.po`
- **Purpose:** Global session-management shortcut action names.
- **Important symbols/config:** Actions for logout/shutdown/reboot with and without confirmation.
- **Dependencies:** KDED session shortcuts service.
- **Integration role:** Names shown in shortcut settings and action dispatch.
- **Risks:** “Show Logout Screen” terminology consistency issue appears here too.
- **Study notes:** Align phrasing with lock/logout applet and context-menu plugin to avoid cognitive mismatch.

## `sources/desktop/plasma-workspace/po/fi/soliduiserver.po`
- **Purpose:** UI server prompt text for device password requirements.
- **Important symbols/config:** Single active string in `soliduiserver.cpp` requesting password for `%1`.
- **Dependencies:** Solid device access/auth flow.
- **Integration role:** Runtime prompt when protected devices/media are accessed.
- **Risks:** Very old PO (2013), but active surface is tiny.
- **Study notes:** Ensure `%1` quoting style and tone remain consistent with modern KDE auth prompts.

