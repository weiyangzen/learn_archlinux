# Research: sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012811-8dcce8833c79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ga/libkicker.po`
- **Purpose:** Irish localization for Kicker/App Launcher models and actions (apps, recent usage, system/session actions).
- **Important symbols/config:** `actionlist.cpp`, `appsmodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`; many `msgctxt` usages and plural-sensitive labels.
- **Dependencies/integration role:** Feeds translated UI strings into launcher, favorites, recent files/places, and power/session menus.
- **Risks/study notes:** High number of empty/fuzzy entries and very old `PO-Revision-Date` vs new POT date; likely mixed-quality coverage and outdated terminology.

### `sources/desktop/plasma-workspace/po/ga/libkmpris.po`
- **Purpose:** Localization for MPRIS KDED global media shortcut names.
- **Important symbols/config:** `kded/mprisservice.cpp` shortcut titles (play/pause, next/previous, seek ±5s/±30s, volume).
- **Dependencies/integration role:** Strings appear in global shortcut settings/category (“Media Controller”).
- **Risks/study notes:** Template-like header and all empty translations indicate untranslated module.

### `sources/desktop/plasma-workspace/po/ga/libkworkspace.po`
- **Purpose:** Localization for display/session description strings from display manager code.
- **Important symbols/config:** `kdisplaymanager.cpp` session labels (`TTY login`, `Unused`, `X login on %1`, `%1 (%2)`).
- **Dependencies/integration role:** Used by session/login management UI where session endpoints are listed.
- **Risks/study notes:** Small, mostly complete subset; verify consistency of capitalization/style in session terms.

### `sources/desktop/plasma-workspace/po/ga/libnotificationmanager.po`
- **Purpose:** Core notification-manager/localized job progress and unread notification text.
- **Important symbols/config:** `job_p.cpp` plural-heavy copy/file/item progress forms; `notifications.cpp` unread-summary strings; `jobsmodel_p.cpp` crash text.
- **Dependencies/integration role:** Shared by notification applet/job tracking backend.
- **Risks/study notes:** Irish plural forms are populated for many entries, but some unread-notification body strings are blank (`msgstr[0]/[1]`), causing fallback English.

### `sources/desktop/plasma-workspace/po/ga/oom_notifier.po`
- **Purpose:** Localization for out-of-memory termination notifications and recovery action.
- **Important symbols/config:** `module.cpp` title, two explanatory KUIT messages, “Restart Application”.
- **Dependencies/integration role:** Used by OOM notifier module when kernel kills processes.
- **Risks/study notes:** Critical explanatory strings are untranslated; user-facing incident messaging may be partially English.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Activity Bar applet UI localization.
- **Important symbols/config:** `qml/main.qml` activity switching action and configuration menu actions.
- **Dependencies/integration role:** Integrates with Plasma Activities and Activity Manager entry points.
- **Risks/study notes:** Entire file appears untranslated/template state.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock applet localization (appearance/options/tooltip).
- **Important symbols/config:** `configGeneral.qml` options for seconds hand/time zone; tooltip with current time/date.
- **Dependencies/integration role:** Clock applet config and hover tooltip text.
- **Risks/study notes:** Only legacy “Appearance” translated; functional options remain untranslated.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** AppMenu applet localization for search and menu-display behavior.
- **Important symbols/config:** `appmenumodel.cpp` search labels; `configGeneral.qml` single button/full menu/multi-screen options.
- **Dependencies/integration role:** Global menu applet in panel and its settings UI.
- **Risks/study notes:** Untranslated across all shown entries.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Calendar icon/applet configuration localization.
- **Important symbols/config:** `configGeneral.qml` week numbers, compact icon content mode, calendar version.
- **Dependencies/integration role:** Calendar applet settings panel.
- **Risks/study notes:** Appears fully untranslated.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Camera usage indicator applet localization.
- **Important symbols/config:** `FullRepresentation.qml` camera states (`Active`, `Idle`, `Error`, etc.); tooltip plural about number of cameras in use.
- **Dependencies/integration role:** Privacy/status signaling in system tray/popup.
- **Risks/study notes:** Untranslated including plural tooltips; privacy-critical status may display in English.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Clipboard applet basic UI localization.
- **Important symbols/config:** `main.qml` empty-state, clear history, open clipboard settings action.
- **Dependencies/integration role:** System tray/standalone clipboard widget.
- **Risks/study notes:** Minimal strings but all untranslated.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Device notifier applet localization for mount/eject/repair workflows and errors.
- **Important symbols/config:** `actions/*`, `messageinfo.cpp`, `qml/DeviceItem.qml`, `qml/FullRepresentation.qml`; many status/error/recovery strings.
- **Dependencies/integration role:** Integrates with Solid/UDisks actions, file-manager opening, removable-device UX.
- **Risks/study notes:** Mixed old translations plus many fuzzy/new untranslated strings; high risk of inconsistent wording in critical error/safety prompts.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Digital clock/calendar/time-zone applet localization across rich QML config and runtime UI.
- **Important symbols/config:** `configAppearance.qml`, `configCalendar.qml`, `configTimeZones.qml`, `main.qml`, `Tooltip.qml`, plugin C++ helpers.
- **Dependencies/integration role:** Central time/date widget with calendar add-ons, timezone switching, clipboard conversion.
- **Risks/study notes:** Large untranslated surface area including warnings and time-offset plurals; likely incomplete UX in Irish.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Icon widget localization (file-backed launcher/icon properties flow).
- **Important symbols/config:** `iconapplet.cpp` failure diagnostics for widget file/folder creation and copy; properties/open-folder actions.
- **Dependencies/integration role:** Desktop/panel icon applet management and context actions.
- **Risks/study notes:** Error-path strings untranslated, reducing diagnosability for localized users.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Lock/Logout applet localization for session/power actions.
- **Important symbols/config:** `data.js` action names/descriptions (`Lock`, `Switch user`, `Shut down`, `Sleep`, etc.), `ConfigGeneral.qml`.
- **Dependencies/integration role:** Quick session control widget.
- **Risks/study notes:** Older core strings translated, but several modern labels untranslated; mixed-language menus possible.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Virtual keyboard/input-method applet localization.
- **Important symbols/config:** `qml/main.qml` states (`unavailable`, `disabled`, `visible`) and behavior modes.
- **Dependencies/integration role:** Ties to virtual keyboard subsystem and settings KCM launch.
- **Risks/study notes:** Entire snippet untranslated.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller applet localization (transport controls, tooltips, playback rate/repeat/shuffle).
- **Important symbols/config:** `ExpandedRepresentation.qml`, `main.qml`, contextual tooltip variants for playing/paused.
- **Dependencies/integration role:** Front-end for MPRIS players in panel.
- **Risks/study notes:** All shown entries untranslated; control labels/tooltips likely English fallback.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Main notifications plasmoid localization, including actions, job progress, Do Not Disturb, summaries.
- **Important symbols/config:** `components/*.qml`, `filemenu.cpp`, `globalshortcuts.cpp`, `main.qml`, `FullRepresentation.qml`.
- **Dependencies/integration role:** UI layer over libnotificationmanager/jobs and notification service state.
- **Risks/study notes:** Broad coverage with many translated entries, but some fuzzy/new strings and possible formatting issue in `%1 running job (%2%)` translation (`%2/s` appears suspicious).

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** System monitor applet localization.
- **Important symbols/config:** config pages (`Appearance`, `%1 Details`, `Sensors Details`) and action to open full System Monitor.
- **Dependencies/integration role:** Lightweight panel widget linked to full monitor app.
- **Risks/study notes:** Untranslated template state.

### `sources/desktop/plasma-workspace/po/ga/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** System tray applet localization for entry visibility policies, layout options, warnings.
- **Important symbols/config:** `ConfigGeneral.qml` visibility modes, icon sizing/spacing/direction, risk disclaimers for disabling components.
- **Dependencies/integration role:** Governs tray behavior and category-based entry management.
- **Risks/study notes:** Mix of translated and untranslated text; long advisory KUIT strings mostly untranslated and high-impact for user safety decisions.

### `sources/desktop/plasma-workspace/po/ga/plasma_containmentactions_applauncher.po`
- **Purpose:** Containment mouse-action plugin localization for launching app menus.
- **Important symbols/config:** `config.ui` option “Show applications by name”; plugin config title in `launch.cpp`.
- **Dependencies/integration role:** Desktop/panel containment action mapping.
- **Risks/study notes:** Untranslated.

### `sources/desktop/plasma-workspace/po/ga/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for contextual menu containment action plugin.
- **Important symbols/config:** `menu.cpp` actions (`Show KRunner`, `Open Terminal`, `Lock Screen`, `Display Configuration`, separators/categories).
- **Dependencies/integration role:** Right-click desktop/panel action menu composition.
- **Risks/study notes:** Mostly translated; a few newer entries remain untranslated.

### `sources/desktop/plasma-workspace/po/ga/plasma_containmentactions_switchwindow.po`
- **Purpose:** Window-switch containment action localization and configuration modes.
- **Important symbols/config:** `config.ui` display modes (single list/per-desktop/current desktop only), `switch.cpp` labels.
- **Dependencies/integration role:** Desktop context action for window lists.
- **Risks/study notes:** Appears well translated in shown subset.

### `sources/desktop/plasma-workspace/po/ga/plasma_interactiveconsole.po`
- **Purpose:** Plasma interactive scripting console localization.
- **Important symbols/config:** `interactiveconsole.cpp` mode tabs (`Plasma`, `KWin`), editor/output/load/save/execute/runtime.
- **Dependencies/integration role:** Developer tool for shell/KWin scripting/debugging.
- **Risks/study notes:** Mixed coverage; key operational strings (`Execute`, `Output`, error messages) untranslated.

### `sources/desktop/plasma-workspace/po/ga/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Look-and-feel package localization for logout/splash UI flows.
- **Important symbols/config:** `contents/logout/Logout.qml` countdowns, update+restart/shutdown variants, multi-user warnings, firmware/bootloader notices, action buttons; splash slogan.
- **Dependencies/integration role:** Session-end screen and startup splash text.
- **Risks/study notes:** Untranslated across critical shutdown/restart safety prompts.

### `sources/desktop/plasma-workspace/po/ga/plasma_runner_appstream.po`
- **Purpose:** KRunner appstream runner localization for suggesting non-installed software.
- **Important symbols/config:** `appstreamrunner.cpp` query description and “Get %1…” action.
- **Dependencies/integration role:** Search integration with software-center/appstream metadata.
- **Risks/study notes:** Partially translated; capability description untranslated.

### `sources/desktop/plasma-workspace/po/ga/plasma_runner_baloosearch.po`
- **Purpose:** KRunner file search runner localization by media/document categories.
- **Important symbols/config:** `baloosearchrunner.cpp` categories (`Audio`, `Images`, `Documents`, etc.) and open-containing-folder action.
- **Dependencies/integration role:** Depends on Baloo indexing and KRunner result actions.
- **Risks/study notes:** Template placeholders (`Your names/emails`) and untranslated categories imply low localization completeness.

### `sources/desktop/plasma-workspace/po/ga/plasma_runner_bookmarksrunner.po`
- **Purpose:** KRunner bookmarks runner localization.
- **Important symbols/config:** query description, keyword `bookmarks`, list-all instruction.
- **Dependencies/integration role:** Browser/KDE bookmark sources exposed in runner results.
- **Risks/study notes:** Legacy but mostly translated and concise.

### `sources/desktop/plasma-workspace/po/ga/plasma_runner_calculatorrunner.po`
- **Purpose:** KRunner calculator runner localization.
- **Important symbols/config:** expression capability description, “Copy to Clipboard”, “Approximation”, prompt for common math functions.
- **Dependencies/integration role:** Runner math parser/evaluator output actions.
- **Risks/study notes:** Core description translated; newer UI labels partly untranslated.

### `sources/desktop/plasma-workspace/po/ga/plasma_runner_kill.po`
- **Purpose:** KRunner process termination runner localization and config UI.
- **Important symbols/config:** `killrunner.cpp` SIGTERM/SIGKILL actions, trigger word config, sorting criteria (`CPU usage`, inverted, none).
- **Dependencies/integration role:** Process list integration and runner command execution.
- **Risks/study notes:** Good coverage; review awkward/uncertain tooltip translation (“It is not sure…”) for clarity.

### `sources/desktop/plasma-workspace/po/ga/plasma_runner_locations.po`
- **Purpose:** KRunner location/path/email target runner localization.
- **Important symbols/config:** action labels (`Open %1`, `Go to %1`, `Send email to %1`, `Launch with %1`) and query matcher description.
- **Dependencies/integration role:** Combines local FS, network locations, URL/email handlers.
- **Risks/study notes:** Largely translated; check wording consistency (“conairí comhoiriúnach”).

### `sources/desktop/plasma-workspace/po/ga/plasma_runner_placesrunner.po`
- **Purpose:** KRunner Places runner localization.
- **Important symbols/config:** keyword `places`, list-all and match-by-query descriptions.
- **Dependencies/integration role:** Hooks into file manager “Places” model.
- **Risks/study notes:** Small legacy file, apparently complete in shown lines.

### `sources/desktop/plasma-workspace/po/ga/plasma_runner_recentdocuments.po`
- **Purpose:** KRunner recent-documents runner localization.
- **Important symbols/config:** search description and “Open Containing Folder”.
- **Dependencies/integration role:** Uses recent-documents source/history.
- **Risks/study notes:** Mostly translated and up-to-date revision metadata.

### `sources/desktop/plasma-workspace/po/ga/plasma_runner_services.po`
- **Purpose:** KRunner service/application runner localization.
- **Important symbols/config:** app match description and jump-list formatted result `%1 - %2`.
- **Dependencies/integration role:** App/service discovery through desktop entries and jump actions.
- **Risks/study notes:** Minimal file with good core coverage.

### `sources/desktop/plasma-workspace/po/ga/plasma_runner_sessions.po`
- **Purpose:** KRunner session-control runner localization (logout/shutdown/restart/lock/save/switch user).
- **Important symbols/config:** keyword trigger sets via semicolon-separated terms; command result labels.
- **Dependencies/integration role:** Session manager command bridge from KRunner.
- **Risks/study notes:** Good translation coverage; verify keyword adequacy for Irish user discoverability.

### `sources/desktop/plasma-workspace/po/ga/plasma_runner_shell.po`
- **Purpose:** KRunner shell-command runner localization.
- **Important symbols/config:** “Run in Terminal Window”, matcher description, “Run %1”.
- **Dependencies/integration role:** Executes shell-like command matches via runner.
- **Risks/study notes:** Concise and mostly translated.

### `sources/desktop/plasma-workspace/po/ga/plasma_runner_webshortcuts.po`
- **Purpose:** KRunner web-shortcuts runner localization including DuckDuckGo bang syntax and private/incognito search.
- **Important symbols/config:** `Search %1 for %2`, opener description, privacy-mode search labels.
- **Dependencies/integration role:** Delegates queries to configured web shortcuts/browser.
- **Risks/study notes:** Core legacy lines translated; newer privacy/bang strings untranslated.

### `sources/desktop/plasma-workspace/po/ga/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Solid-color wallpaper plugin localization.
- **Important symbols/config:** color picker label and dialog title.
- **Dependencies/integration role:** Wallpaper config UI when color plugin is selected.
- **Risks/study notes:** Very small and translated.

### `sources/desktop/plasma-workspace/po/ga/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization surface for image/slideshow wallpaper plugin and `plasma-apply-wallpaperimage` CLI/tooling.
- **Important symbols/config:** QML config for positioning, dynamic variants, slideshow order/interval/folders; C++ error/success messages for apply tool and file-item action plugin.
- **Dependencies/integration role:** Desktop/lockscreen wallpaper workflows, KPackage wallpapers, file manager “Set as Wallpaper”.
- **Risks/study notes:** Mixed old translations with many fuzzy/new untranslated strings; critical command-line error messages untranslated reduce supportability.

### `sources/desktop/plasma-workspace/po/ga/plasmashell.po`
- **Purpose:** Core Plasma Shell localization (startup/version banners, edit mode, OSD messages, panel/shell actions, CLI options).
- **Important symbols/config:** `desktopview.cpp`, `main.cpp`, `osd.cpp`, `shellcorona.cpp`, `panelview.cpp`; many global actions and status OSD texts.
- **Dependencies/integration role:** Primary shell UX text across desktop, panel, and runtime diagnostics.
- **Risks/study notes:** Broad coverage but includes fuzzy entries and possible grammar issues in some OSD labels; high-impact strings should be QA-prioritized.

### `sources/desktop/plasma-workspace/po/ga/plasmashellprivateplugin.po`
- **Purpose:** Localization for internal shell private plugin components (calendar helpers, widget explorer, timezone selector, session model/settings).
- **Important symbols/config:** applet category taxonomy, widget compatibility warnings, timezone selector labels, session lock settings labels.
- **Dependencies/integration role:** Supports widget explorer/filtering, calendar popup internals, and private shell utilities.
- **Risks/study notes:** Mixed translation completeness; compatibility warnings and many category labels are untranslated/fuzzy in places.

### `sources/desktop/plasma-workspace/po/ga/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` utility that runs plasmoids in standalone windows.
- **Important symbols/config:** CLI/help texts (debugger, shell plugin, keep-alive in tray, applet args), window close text.
- **Dependencies/integration role:** Developer/power-user tooling for running widgets outside panel/desktop.
- **Risks/study notes:** Several key option descriptions untranslated.

### `sources/desktop/plasma-workspace/po/ga/session-shortcuts-kded.po`
- **Purpose:** KDED session-management shortcut labels/actions localization.
- **Important symbols/config:** actions for logout/shutdown/reboot with and without confirmation.
- **Dependencies/integration role:** Global shortcuts category “Session Management”.
- **Risks/study notes:** Appears well translated and coherent.

### `sources/desktop/plasma-workspace/po/ga/soliduiserver.po`
- **Purpose:** Localization for Solid UI password prompt when accessing protected devices/resources.
- **Important symbols/config:** single prompt string with `%1` placeholder.
- **Dependencies/integration role:** Shared device-access authentication prompt path.
- **Risks/study notes:** Small but critical message is translated; low immediate risk.

