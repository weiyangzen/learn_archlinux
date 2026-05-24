# Research: sources/desktop/plasma-workspace/po/uk/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-013077-fe1dd9c11761`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/uk/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Ukrainian localization for Digital Clock plasmoid UI (clock face, tooltip, calendar popup, time zones, config pages, clipboard date formats).
- **Important symbols/config:** `CalendarView.qml`, `configAppearance.qml`, `configCalendar.qml`, `configTimeZones.qml`, `main.qml`, `Tooltip.qml`, `NoTimezoneWarning.qml`, plus C++ plugin strings (`clipboardmenu.cpp`, `timezonemodel.cpp`); rich use of `msgctxt` for disambiguation and plural forms.
- **Dependencies:** Plasma applet QML + internal plugins; Qt date/time formatting docs link indicates runtime formatting tokens are user-facing.
- **Integration role:** Supplies all end-user text for time/date, multi-timezone behavior, event view, and timezone switching flows.
- **Risks:** Very large legacy commented block (`#~`) implies frequent upstream string churn; high risk of stale/obsolete translations despite current `PO-Revision-Date` (2026-04-14).
- **Study notes:** Good reference for how KDE localizes complex timezone/calendar UX and contextual strings for identical English labels.

### `sources/desktop/plasma-workspace/po/uk/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Ukrainian strings for Icon applet (desktop icon widget actions/errors).
- **Important symbols/config:** `iconapplet.cpp` error paths (“failed to create/copy”), action labels (“Open Containing Folder”, “Properties”); `qml/main.qml`.
- **Dependencies:** Icon applet backend filesystem operations + QML menu.
- **Integration role:** User-visible diagnostics and context menu text for icon widget lifecycle.
- **Risks:** `PO-Revision-Date` is 2017 while POT is 2025-12; likely untranslated new strings outside this excerpt.
- **Study notes:** Small file; useful to track error-message localization style for filesystem failures.

### `sources/desktop/plasma-workspace/po/uk/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for Lock/Logout applet actions and descriptions.
- **Important symbols/config:** `data.js` defines action model (`Lock`, `Switch user`, `Shut down`, `Restart`, `Log out`, `Sleep`, `Hibernate`) with tooltips; `ConfigGeneral.qml`.
- **Dependencies:** Session/power management services exposed through Plasma applet JS/QML.
- **Integration role:** Feeds launcher/menu labels used to trigger system session/power actions.
- **Risks:** Some historical actions moved to obsolete entries; ensure runtime action list matches current backend capabilities.
- **Study notes:** Clean mapping between action key and descriptive helper text.

### `sources/desktop/plasma-workspace/po/uk/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Strings for virtual keyboard/input method tray applet.
- **Important symbols/config:** `qml/main.qml` states (`unavailable`, `disabled`, `visible`, show policies) and settings entry (“Configure Virtual Keyboards...”).
- **Dependencies:** Plasma virtual keyboard subsystem and settings module.
- **Integration role:** Status/control surface for on-screen keyboard behavior.
- **Risks:** Policy wording is subtle; mistranslation can change user expectation for auto-show behavior.
- **Study notes:** Short modern file (`PO-Revision-Date` 2026-05-14), good snapshot of current UX wording.

### `sources/desktop/plasma-workspace/po/uk/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller applet localization (compact + expanded controls).
- **Important symbols/config:** `ExpandedRepresentation.qml`, `main.qml`; playback controls, shuffle/repeat, playback rate formatting, tooltip interaction hints (middle-click, scroll volume).
- **Dependencies:** MPRIS-compatible player integration and applet QML.
- **Integration role:** Provides actionable transport/control labels and status text in panel/popup.
- **Risks:** Context-sensitive strings (`Play`/`Pause`, by artist/app) must stay synchronized with runtime state logic.
- **Study notes:** Useful for studying plural/context handling in media UX and compact tooltip instruction design.

### `sources/desktop/plasma-workspace/po/uk/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Full localization for notifications applet, including job progress UI and Do Not Disturb.
- **Important symbols/config:** Components for actions/context menus/progress (`ActionContainer.qml`, `JobDetails.qml`, `SpeedChart.qml`, `FullRepresentation.qml`), C++ helpers (`fileinfo.cpp`, `filemenu.cpp`, `globalshortcuts.cpp`).
- **Dependencies:** Notification daemon/service, file-job reporting, global shortcuts, QML UI stack.
- **Integration role:** Core textual layer for notification center, history, inline replies, transfer jobs, and DND scheduling.
- **Risks:** Dense pluralized progress strings and short OSD/relative-time labels are error-prone; formatting mistakes can break readability.
- **Study notes:** One of the richest PO files for mixed QML+C++ notifications domain modeling.

### `sources/desktop/plasma-workspace/po/uk/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Localization for System Monitor applet shell/config entry points.
- **Important symbols/config:** `config.qml` sections (`Appearance`, `%1 Details`, `Sensors Details`), `main.qml` labels and action to open full System Monitor.
- **Dependencies:** System monitor applet package and sensor backend naming.
- **Integration role:** Minimal UI labels linking panel widget to full monitoring app.
- **Risks:** `PO-Revision-Date` 2023 vs POT 2025 suggests potential missing newer strings.
- **Study notes:** Small but shows pattern of templated titles (`%1 Details`).

### `sources/desktop/plasma-workspace/po/uk/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for System Tray runtime + configuration UX.
- **Important symbols/config:** `ConfigGeneral.qml` visibility policies, category headings, warnings for disabling tray/clipboard/notifications, icon size/spacing/direction options; expanded view controls.
- **Dependencies:** System tray host, per-item status notifier integrations, touch mode behavior.
- **Integration role:** Governs how tray entries are categorized, shown, and safety-gated in settings.
- **Risks:** Warning texts carry behavioral caveats; incorrect translation can induce destructive user configs.
- **Study notes:** Good source for risk-communication tone in UI copy.

### `sources/desktop/plasma-workspace/po/uk/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin that launches applications.
- **Important symbols/config:** `config.ui` option “Show applications by name”; `launch.cpp` plugin configuration title.
- **Dependencies:** Plasma containment actions plugin framework + UI form.
- **Integration role:** Desktop/panel mouse-action plugin text only.
- **Risks:** Old revision (2021) vs new POT may hide unseen updates.
- **Study notes:** Minimal plugin PO; useful for identifying containment-action plugin naming conventions.

### `sources/desktop/plasma-workspace/po/uk/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop/context menu containment actions.
- **Important symbols/config:** `menu.cpp` actions (`Show KRunner`, `Open Terminal`, `Lock Screen`, `Show Logout Screen`, display config), plugin configuration labels, separators/group placeholders.
- **Dependencies:** Plasma containment context menu action infrastructure and system actions.
- **Integration role:** User-facing text for right-click desktop action menu composition.
- **Risks:** Placeholder tokens like `[Separator]`, `[Other Actions]` must remain semantically clear for config UIs.
- **Study notes:** Demonstrates hybrid of real actions + structural pseudo-items.

### `sources/desktop/plasma-workspace/po/uk/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for window-switch containment action plugin.
- **Important symbols/config:** `config.ui` modes (flat list, submenu per desktop, current desktop only); `switch.cpp` labels (`Windows`, `All Desktops`).
- **Dependencies:** Window/task model and virtual desktop info.
- **Integration role:** Text for plugin configuration and generated switch menu.
- **Risks:** Very old translation revision (2014); likely partial coverage for modern string changes.
- **Study notes:** Good for historical virtual-desktop terminology.

### `sources/desktop/plasma-workspace/po/uk/plasma_interactiveconsole.po`
- **Purpose:** Localization for Plasma/KWin scripting interactive console.
- **Important symbols/config:** `interactiveconsole.cpp` toolbar/actions (`Execute`, `Plasma`, `KWin`, template load/use, output), file open/save, runtime reporting.
- **Dependencies:** Plasma scripting engine, KWin scripting mode, editor/output panes.
- **Integration role:** Developer tooling text for script iteration in desktop shell context.
- **Risks:** Error message clarity is important for script debugging workflows.
- **Study notes:** Useful to map UI flow from script load → execute → runtime/output.

### `sources/desktop/plasma-workspace/po/uk/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for Look-and-Feel package screens (logout/restart/shutdown/splash).
- **Important symbols/config:** `contents/logout/Logout.qml` countdowns, update-and-restart/shutdown variants, firmware/boot-menu notices, session conflict warning; `contents/splash/Splash.qml`.
- **Dependencies:** Session manager, updater integration, boot control options, LNF QML.
- **Integration role:** Critical confirmation/transition text during logout/power workflows.
- **Risks:** Pluralized countdown and safety warnings must be exact; mistranslation can mislead about destructive actions.
- **Study notes:** Strong example of safety-critical UX strings in localization.

### `sources/desktop/plasma-workspace/po/uk/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream runner (discover non-installed apps/components).
- **Important symbols/config:** `appstreamrunner.cpp` query description and action `Get %1…`.
- **Dependencies:** AppStream metadata + KRunner framework.
- **Integration role:** Extends runner results with installable components.
- **Risks:** Old translation date (2021) may miss newer AppStream wording.
- **Study notes:** Small but clarifies runner intent language (“non-installed components”).

### `sources/desktop/plasma-workspace/po/uk/plasma_runner_baloosearch.po`
- **Purpose:** Localization for Baloo-backed file search runner.
- **Important symbols/config:** `baloosearchrunner.cpp` category labels (`Audio`, `Images`, `Videos`, etc.), action `Open Containing Folder`.
- **Dependencies:** Baloo indexer + KRunner matching/actions.
- **Integration role:** Human-readable categories for indexed search results.
- **Risks:** Category names influence discoverability; inconsistent plural nouns can degrade UX.
- **Study notes:** Includes translator metadata placeholders properly filled.

### `sources/desktop/plasma-workspace/po/uk/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for browser bookmarks runner.
- **Important symbols/config:** query help text, keyword `bookmarks`, action to list all bookmarks.
- **Dependencies:** Browser bookmark providers and KRunner plugin API.
- **Integration role:** Enables bookmark retrieval through launcher query.
- **Risks:** Very old revision (2009); modern browser/source changes may outpace translations.
- **Study notes:** Shows dual use of keyword both as trigger and list command.

### `sources/desktop/plasma-workspace/po/uk/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner.
- **Important symbols/config:** Query grammar description (operators/functions), `Copy to Clipboard`, `Approximation` result qualifier.
- **Dependencies:** Runner math parser/evaluator.
- **Integration role:** Inline computation in KRunner with copy action.
- **Risks:** Operator explanation text should stay aligned with actual parser capabilities.
- **Study notes:** Concise example of capability-driven help copy.

### `sources/desktop/plasma-workspace/po/uk/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination runner + config.
- **Important symbols/config:** Actions `Send SIGTERM`/`SIGKILL`, trigger word `kill`, sorting options in `killrunner_config.*`, process detail labels.
- **Dependencies:** Process model, signal sending permissions, KRunner trigger handling.
- **Integration role:** Administrative quick-action runner for terminating apps.
- **Risks:** Safety-sensitive semantics (terminate vs kill) and config tooltip already warns uncertain effect.
- **Study notes:** Good file for security/safety wording in command-like UI.

### `sources/desktop/plasma-workspace/po/uk/plasma_runner_locations.po`
- **Purpose:** Localization for generic location/path runner.
- **Important symbols/config:** Query description covers local files, network locations, internet paths; actions `Open`, `Launch with`, `Go to`, `Send email`.
- **Dependencies:** URL handling, file manager/launcher integration, mailto handling.
- **Integration role:** Broad URI/path resolver in KRunner.
- **Risks:** Ambiguous action mapping if scheme detection differs from translated expectations.
- **Study notes:** Illustrates multi-scheme result actions in a single runner.

### `sources/desktop/plasma-workspace/po/uk/plasma_runner_placesrunner.po`
- **Purpose:** Localization for Places runner (file manager “places” entries).
- **Important symbols/config:** trigger `places`, list-all description, match-by-query description.
- **Dependencies:** File manager places/bookmarks model.
- **Integration role:** Fast access to common filesystem locations.
- **Risks:** Very old translation may not cover evolved places terminology.
- **Study notes:** Minimal lexical runner focused on a single keyword ecosystem.

### `sources/desktop/plasma-workspace/po/uk/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent documents runner.
- **Important symbols/config:** `Open Containing Folder`, query description for recent docs by name.
- **Dependencies:** Recent-documents store and KRunner.
- **Integration role:** Surfacing recently used files from launcher.
- **Risks:** Old revision date likely; potential mismatch with current recency providers.
- **Study notes:** Tiny but common action pattern mirrors other file-related runners.

### `sources/desktop/plasma-workspace/po/uk/plasma_runner_services.po`
- **Purpose:** Localization for applications/services runner.
- **Important symbols/config:** Jump-list formatted result `%1 - %2`; query description for app name/description matching.
- **Dependencies:** Service metadata (desktop files), jump list actions, KRunner.
- **Integration role:** Primary app discovery/launch text layer.
- **Risks:** Old translation date can miss modern app-catalog terms.
- **Study notes:** `%1 - %2` composition is key for action disambiguation.

### `sources/desktop/plasma-workspace/po/uk/plasma_runner_sessions.po`
- **Purpose:** Localization for session/power KRunner commands.
- **Important symbols/config:** Keyword lists in `msgctxt` (including Ukrainian aliases), command labels (`Log Out`, `Shut Down`, `Restart`, `Lock`, `Save Session`, `Switch User`).
- **Dependencies:** Session manager + power manager actions exposed to KRunner.
- **Integration role:** Natural-language command surface for system session controls.
- **Risks:** Keyword translation directly affects command discoverability; must match user habits.
- **Study notes:** Strong example of localized trigger vocabulary beyond plain UI labels.

### `sources/desktop/plasma-workspace/po/uk/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** `Run in Terminal Window`, generic query description using shell syntax, action `Run %1`.
- **Dependencies:** Command resolution/execution backend and terminal launcher.
- **Integration role:** Command-line bridge inside KRunner.
- **Risks:** Safety expectations around direct command execution; translation should remain explicit.
- **Study notes:** Core runner with minimal but high-impact strings.

### `sources/desktop/plasma-workspace/po/uk/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcut/bang search runner.
- **Important symbols/config:** `Search %1 for %2`, query description, DuckDuckGo bang syntax, private/incognito window actions.
- **Dependencies:** KDE web shortcuts providers + browser private-mode capabilities.
- **Integration role:** Delegates launcher queries to web engines/services.
- **Risks:** Privacy-mode wording differs by browser (“private” vs “incognito”); translation clarity matters.
- **Study notes:** Useful for multi-provider search phrasing patterns.

### `sources/desktop/plasma-workspace/po/uk/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** `contents/ui/config.qml` labels (`Color:`, `Select Background Color`).
- **Dependencies:** Wallpaper plugin config UI only.
- **Integration role:** Minimal configuration text for color background mode.
- **Risks:** Very old revision; likely stable but may miss new options if plugin expanded.
- **Study notes:** Baseline wallpaper config terminology.

### `sources/desktop/plasma-workspace/po/uk/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Extensive localization for image/slideshow wallpaper plugin and CLI helper.
- **Important symbols/config:** QML config (`Positioning`, dynamic wallpaper switching modes, blur/solid fill, add/get/select slides), slideshow ordering/timing/folders; CLI tool `plasma-apply-wallpaperimage.cpp` messages and validation; file action plugin (`Set as Wallpaper` Desktop/Lockscreen/Both).
- **Dependencies:** Plasma wallpaper engine, KPackage, filesystem dialogs, DBus/apply helper, lockscreen config.
- **Integration role:** Main user-facing text for wallpaper selection, slideshow behavior, and external “set wallpaper” workflows.
- **Risks:** Many mode labels and warnings (invalid fill mode, filename quote issue) must stay technically precise.
- **Study notes:** Rich cross-layer PO (QML + C++ utility + file manager action plugin), high value for integration study.

### `sources/desktop/plasma-workspace/po/uk/plasmashell.po`
- **Purpose:** Core Plasma Shell localization (startup, desktop/panel actions, OSD, errors, command-line options).
- **Important symbols/config:** `desktopview.cpp` preview banner and version labels; `main.cpp` startup options/failure messages; `osd.cpp` state OSDs (audio, mic, touchpad, wifi, bluetooth, power profile); `shellcorona.cpp` global actions/shortcuts; `panelview.cpp` performance warning.
- **Dependencies:** Shell core, compositor/display stack, hardware state providers, panel/containment management.
- **Integration role:** Central user-facing text for shell-level behavior and diagnostics.
- **Risks:** Contains hardcoded version-era labels (e.g., Plasma 6.0 dev/alpha/beta strings) and technical warnings; translation drift can confuse support/debug flows.
- **Study notes:** High-priority PO for overall Plasma UX coherence.

### `sources/desktop/plasma-workspace/po/uk/plasmashellprivateplugin.po`
- **Purpose:** Localization for internal shell private plugin modules (calendar helpers, widget explorer, timezone selector, session settings).
- **Important symbols/config:** Battery naming, calendar section headers, month navigation labels, `kscreenlockersettings.kcfg` entries, widget compatibility warnings, widget category taxonomy, “Get New Widgets”, timezone selector controls.
- **Dependencies:** Multiple internal components: calendar QML, widget explorer/install flow, KConfig kcfg schemas, session models.
- **Integration role:** Shared internal UI vocabulary used across shell configuration/explorer subsystems.
- **Risks:** Broad scope increases chance of partial mismatch; compatibility warning strings must remain accurate to version logic.
- **Study notes:** Acts like a cross-cutting localization hub for shell-private reusable components.

### `sources/desktop/plasma-workspace/po/uk/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` host app (running plasmoids in standalone windows).
- **Important symbols/config:** `main.cpp` CLI options (debugger, shell plugin, applet args, keep-alive in notification area), window action `Close %1`.
- **Dependencies:** Plasma windowed corona/view infrastructure.
- **Integration role:** Developer/user utility for testing or using plasmoids outside standard panel/desktop containment.
- **Risks:** Old translation revision (2023) vs newer POT could miss newly added option strings.
- **Study notes:** Useful when tracing plasmoid execution modes (embedded vs windowed).

