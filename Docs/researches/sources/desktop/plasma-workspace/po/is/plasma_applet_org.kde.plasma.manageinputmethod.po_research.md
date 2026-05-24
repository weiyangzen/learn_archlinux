# Research: sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012853-99b0a7eb57f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/is/kfontinst.po`
- **Purpose:** Icelandic localization for KDE font-management stack (`kfontinst`): installer, printer, viewer, KCM, KIO backend, and font preview components.
- **Important symbols/config:** Heavy use of `%1/%2`, HTML (`<p>`, `<i>`, `<b>`), plural forms, and context labels (`msgctxt`) across `apps/*`, `kcmfontinst/*`, `kio/*`, `lib/*`, `viewpart/*`.
- **Dependencies/integration:** Tied to Qt/KDE i18n runtime; integrates UI/action text across font workflows (install/move/delete/enable/disable/scan duplicates/print/view).
- **Risks:** Very large surface area; placeholder/HTML mistakes can break runtime strings. Mixed old obsolete strings indicate long evolution and possible terminology drift.
- **Study notes:** This file is the primary glossary for Plasma font UX in Icelandic, including Unicode block/script names and error mapping coverage.

### `sources/desktop/plasma-workspace/po/is/kio_applications.po`
- **Purpose:** Localization for `kio_applications` virtual “Applications/Programs” browsing backend.
- **Important symbols/config:** Only a few core labels (`Applications`, `Programs`, unknown folder error).
- **Dependencies/integration:** Used by KIO navigation and any UI exposing `applications:/`.
- **Risks:** `PO-Revision-Date` is very old (2008) vs newer POT date; likely stale language quality/terminology.
- **Study notes:** Small but high-visibility labels in launcher/file-navigation contexts.

### `sources/desktop/plasma-workspace/po/is/kio_desktop.po`
- **Purpose:** Localization for `kio_desktop` desktop-folder naming.
- **Important symbols/config:** Single key string: “Desktop Folder”.
- **Dependencies/integration:** Used where `desktop:/` is surfaced.
- **Risks:** Minimal technical risk due to tiny scope.
- **Study notes:** Good candidate for consistency checks with other “Desktop” terms.

### `sources/desktop/plasma-workspace/po/is/klipper.po`
- **Purpose:** Major localization for Klipper (clipboard manager), including settings dialogs, action engine, and QML applet UI.
- **Important symbols/config:** Rich `kcfg` option labels/tooltips, regex/action-command docs, placeholders (`%1`, `%v`, `%s`, `%0..%9`), and many contextual strings.
- **Dependencies/integration:** Connects C++ backend (`configdialog`, action editor, history model) and declarative QML menu/editor/QR pages.
- **Risks:** Text explains execution of user commands from clipboard matches; mistranslation can cause unsafe user behavior. Placeholder fidelity is critical.
- **Study notes:** Includes both current and many obsolete messages, useful for tracking UX/feature migration (e.g., barcode variants, excluded windows help).

### `sources/desktop/plasma-workspace/po/is/krdb.po`
- **Purpose:** Localization for `krdb` generated header comments for theme/color export.
- **Important symbols/config:** Multi-line comment template with `%1`.
- **Dependencies/integration:** Used when Plasma writes config affecting non-Qt/GTK color behavior.
- **Risks:** Tiny active scope; obsolete fuzzy block suggests historical option wording changed.
- **Study notes:** Mostly metadata-like output, not interactive UI.

### `sources/desktop/plasma-workspace/po/is/krunner.po`
- **Purpose:** Localization for KRunner executable and QML interface.
- **Important symbols/config:** CLI option descriptions (`-c`, plugin filters/listing), search placeholders, configure/pin actions.
- **Dependencies/integration:** Bridges command-line invocation (`main.cpp`) and runtime QML shell (`RunCommand.qml`).
- **Risks:** Some semantics may drift (e.g., “Pin” translated toward “PIN number” meaning).
- **Study notes:** Useful for validating CLI help + UI wording consistency.

### `sources/desktop/plasma-workspace/po/is/ksecretprompter.po`
- **Purpose:** Localization for wallet unlock/create password prompts service.
- **Important symbols/config:** Authentication labels with `<resource>%1</resource>`, app metadata, replace-existing-instance flag.
- **Dependencies/integration:** Integrates with secret/wallet subsystem prompt flows.
- **Risks:** Security-sensitive phrasing; mistranslation can confuse auth intent.
- **Study notes:** Newer file (2026), compact and focused.

### `sources/desktop/plasma-workspace/po/is/ksmserver.po`
- **Purpose:** Localization for Plasma session manager (`ksmserver`) startup/logout/session-resource notices.
- **Important symbols/config:** Access errors, startup diagnostics, command-line description/options, resource exhaustion notifications.
- **Dependencies/integration:** Used by session lifecycle management and notification paths in `logout.cpp`, `main.cpp`, `server.cpp`.
- **Risks:** Error text clarity is operationally important during session failures.
- **Study notes:** Includes modern resource-exhaustion messaging plus many legacy obsolete strings.

### `sources/desktop/plasma-workspace/po/is/libkicker.po`
- **Purpose:** Localization for app launcher/menu backend models (`libkicker`).
- **Important symbols/config:** Action lists (pin/add/edit/uninstall), categories (favorites/recent/system), system actions (lock/log out/suspend/shutdown).
- **Dependencies/integration:** Feeds kickoff/application menu UIs and contextual action menus.
- **Risks:** High UX impact; inconsistent wording propagates broadly across launcher surfaces.
- **Study notes:** Good map of launcher model taxonomy (`appsmodel`, `recentusagemodel`, `rootmodel`, `systementry`).

### `sources/desktop/plasma-workspace/po/is/libkmpris.po`
- **Purpose:** Localization for global media control service and shortcuts.
- **Important symbols/config:** Shortcut titles for play/pause/seek/volume and category label.
- **Dependencies/integration:** Used by MPRIS KDED service global shortcut registration.
- **Risks:** Short action labels must stay unambiguous.
- **Study notes:** Narrow but system-wide visible via shortcut settings.

### `sources/desktop/plasma-workspace/po/is/libkworkspace.po`
- **Purpose:** Localization for display manager/session listing labels.
- **Important symbols/config:** Session/TTY/X-login formatting and composed strings (`%1 (%2)`).
- **Dependencies/integration:** Consumed by session switching/display-manager related UI.
- **Risks:** Placeholder ordering matters for user/session identification clarity.
- **Study notes:** Mostly formatting-oriented translations.

### `sources/desktop/plasma-workspace/po/is/libnotificationmanager.po`
- **Purpose:** Localization for notification/job backend strings (not the applet UI layer).
- **Important symbols/config:** Job progress pluralization variants for files/items/locations and unread-notification summaries.
- **Dependencies/integration:** Shared model layer used by notifications consumers.
- **Risks:** Plural/placeholder complexity is high; one singular translation appears suspicious (`"&Skrá"`), worth QA.
- **Study notes:** Key file for consistent progress grammar across copy/move jobs.

### `sources/desktop/plasma-workspace/po/is/oom_notifier.po`
- **Purpose:** Localization for out-of-memory termination notifier.
- **Important symbols/config:** Title, process-terminated explanations, restart action.
- **Dependencies/integration:** Triggered by OOM module when kernel kills app/service.
- **Risks:** Must clearly distinguish foreground app vs background service termination.
- **Study notes:** Small, safety-critical messaging.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Localization for Activity Bar applet.
- **Important symbols/config:** Switch activity action, show manager, configure activities.
- **Dependencies/integration:** QML applet menu and action labels.
- **Risks:** Low complexity; shortcut/action phrasing consistency matters.
- **Study notes:** Tiny action-focused file.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for analog clock applet and config.
- **Important symbols/config:** Appearance/general toggles (seconds hand, time zone), tooltip with current time/date.
- **Dependencies/integration:** QML config and main display tooltip.
- **Risks:** Minimal; ensure time/date placeholders remain intact.
- **Study notes:** Contains obsolete historical wording for legacy settings.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for global application menu applet.
- **Important symbols/config:** Search labels, single-button/full-menu/screen-scoped menu options, usage tip.
- **Dependencies/integration:** AppMenu model + QML config/delegate.
- **Risks:** UX behavior options need precise wording to avoid user confusion.
- **Study notes:** Modern and concise file.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for calendar applet configuration.
- **Important symbols/config:** Week numbers, compact icon display mode, calendar version label.
- **Dependencies/integration:** QML config for calendar plasmoid behavior.
- **Risks:** Low; mostly option labels.
- **Study notes:** Limited scope, complements digital clock calendar settings.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Localization for camera usage indicator applet.
- **Important symbols/config:** In-use status with plural support, device state labels (Active/Idle/Error/etc.), unavailable tooltip.
- **Dependencies/integration:** QML indicator and full representation.
- **Risks:** Privacy signaling must be clear and immediate.
- **Study notes:** Short but privacy-sensitive wording.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Localization for clipboard applet shell labels.
- **Important symbols/config:** Empty-state text, clear history, configure action.
- **Dependencies/integration:** Thin applet wrapper around Klipper functionality.
- **Risks:** Many advanced strings moved to `klipper.po`; this file alone is partial.
- **Study notes:** Useful for top-level tray widget wording consistency.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable-device notifier and actions.
- **Important symbols/config:** Mount/eject/safe remove/check/repair actions, detailed authorization and busy/open-file error paths, device state texts.
- **Dependencies/integration:** C++ action/message layers + QML device list/status UI.
- **Risks:** Operational clarity is critical to avoid data loss (“don’t unplug yet”, unmount errors).
- **Study notes:** One of the richer hardware UX translation surfaces.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Comprehensive localization for digital clock/calendar/time-zone applet.
- **Important symbols/config:** Extensive configuration labels (date/time formats, time zone behavior, typography modes), tooltip and offset messaging, calendar/event UI, plugin menu labels.
- **Dependencies/integration:** Multiple QML config pages + C++ plugin helpers (`clipboardmenu`, `timezonemodel`).
- **Risks:** Many placeholders and conditional phrasing; high chance of inconsistency if not reviewed holistically.
- **Study notes:** Primary reference for Plasma time/date localization conventions.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for icon widget/applet file handling and properties.
- **Important symbols/config:** Errors creating/copying icon widget desktop files, open containing folder, properties dialogs.
- **Dependencies/integration:** Icon applet backend and QML action menu.
- **Risks:** Error strings should remain precise for filesystem troubleshooting.
- **Study notes:** Narrow scope with file-operation failure paths.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout action applet.
- **Important symbols/config:** Action catalog in `data.js` (lock/switch user/shutdown/restart/logout/sleep/hibernate) plus config shell.
- **Dependencies/integration:** Applet action presentation and power/session controls.
- **Risks:** Multiple similar power actions need clear differentiation.
- **Study notes:** Includes many obsolete legacy labels; active set is concise.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Localization for virtual keyboard/input-method tray applet.
- **Important symbols/config:** Availability/disabled/visible modes and toggles; config entry to open system settings.
- **Dependencies/integration:** QML status actions for input method subsystem.
- **Risks:** Contains `fuzzy` entries; quality review needed before relying on those strings.
- **Study notes:** Useful for touch/on-screen keyboard UX terminology.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media controller applet (track controls, playback rate, shuffle/repeat, player selection).
- **Important symbols/config:** Tooltip templates with artist/app, expanded controls, context-aware play/pause labels.
- **Dependencies/integration:** QML main/expanded representations driven by MPRIS data.
- **Risks:** Fast-changing playback state text can expose awkward grammar if inconsistent.
- **Study notes:** Complements `libkmpris.po` shortcut-level translations.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for notifications applet UI (history, DND, job cards, actions, context menus).
- **Important symbols/config:** Rich time-relative strings, job detail counters/speeds, DND presets, shortcut-triggered OSD labels.
- **Dependencies/integration:** QML components + helper C++ (`fileinfo`, `filemenu`, `globalshortcuts`) over notification backend models.
- **Risks:** Very high plural/placeholder density; small mistakes degrade core system UX.
- **Study notes:** Central UX layer paired with `libnotificationmanager.po` backend strings.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Localization for system monitor plasmoid shell/config labels.
- **Important symbols/config:** Appearance/details tabs, sensor detail labels, open System Monitor action.
- **Dependencies/integration:** QML package config + widget entry text.
- **Risks:** Low.
- **Study notes:** Minimal but visible in panel tooltip/launch action.

### `sources/desktop/plasma-workspace/po/is/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for system tray container and configuration UX.
- **Important symbols/config:** Entry visibility policies, category names, icon size/spacing/direction, risk warnings for disabling tray components, hidden-items popup controls.
- **Dependencies/integration:** QML config and expanded representation of tray host.
- **Risks:** Warnings are policy-critical; mistranslation can lead to unsupported app states.
- **Study notes:** Strong source for tray behavior semantics and user-education text.

### `sources/desktop/plasma-workspace/po/is/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin that opens application launcher.
- **Important symbols/config:** Config option “show applications by name”, plugin configuration title.
- **Dependencies/integration:** Desktop/panel containment right-click action plugin.
- **Risks:** Low.
- **Study notes:** Very small plugin-scoped vocabulary.

### `sources/desktop/plasma-workspace/po/is/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for containment context-menu actions.
- **Important symbols/config:** Actions like KRunner, terminal, lock screen, logout screen, display config; placeholders `[Other Actions]`, `[Separator]`.
- **Dependencies/integration:** Desktop/panel context menu composition.
- **Risks:** Action labeling affects discoverability of key desktop controls.
- **Study notes:** Includes some obsolete wording for renamed actions.

### `sources/desktop/plasma-workspace/po/is/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for switch-window containment action plugin.
- **Important symbols/config:** Config radio options for window listing scope/grouping; plugin title and submenu labels.
- **Dependencies/integration:** Integrates with desktop window-switch context action.
- **Risks:** Low; mainly option clarity.
- **Study notes:** Useful for window-list behavior explanation strings.

### `sources/desktop/plasma-workspace/po/is/plasma_interactiveconsole.po`
- **Purpose:** Localization for Plasma/KWin scripting interactive console.
- **Important symbols/config:** Execute/load/use/save/open script actions, editor/output panes, runtime reporting.
- **Dependencies/integration:** Developer tooling UI inside Plasma workspace.
- **Risks:** Script-file error messages should preserve technical specificity.
- **Study notes:** Compact but developer-facing terminology set.

### `sources/desktop/plasma-workspace/po/is/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel package texts, mainly logout/restart/shutdown flow and splash tagline.
- **Important symbols/config:** Countdown plurals, firmware/boot-loader notices, update-aware restart/shutdown actions, power buttons.
- **Dependencies/integration:** QML screens for logout/greeter/splash.
- **Risks:** Critical system-action wording; mistranslation could cause wrong user choice.
- **Study notes:** Includes substantial obsolete lock/login-era strings documenting historical UI scope.

### `sources/desktop/plasma-workspace/po/is/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream runner (discover non-installed software).
- **Important symbols/config:** Query help string and “Get %1…” action label.
- **Dependencies/integration:** KRunner plugin surfaced in global search.
- **Risks:** Low; short informational scope.
- **Study notes:** Terminology should align with software center wording.

### `sources/desktop/plasma-workspace/po/is/plasma_runner_baloosearch.po`
- **Purpose:** Localization for file-search runner backed by Baloo.
- **Important symbols/config:** Category names (Audio/Images/Videos/etc.), containing-folder action, runner title.
- **Dependencies/integration:** KRunner + Baloo index results filtering.
- **Risks:** Category noun plurality must remain natural and consistent.
- **Study notes:** Small but heavily used in desktop search.

### `sources/desktop/plasma-workspace/po/is/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for web-browser bookmarks KRunner plugin.
- **Important symbols/config:** Query-description/help keywords and list-all behavior.
- **Dependencies/integration:** Integrates with browser bookmark sources.
- **Risks:** Low; legacy duplicate “bookmarks” keyword entries should remain coherent.
- **Study notes:** Tiny plugin lexicon.

### `sources/desktop/plasma-workspace/po/is/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator KRunner plugin.
- **Important symbols/config:** Query help describing operators/functions, copy-result action, approximation marker.
- **Dependencies/integration:** Global search math evaluation flow.
- **Risks:** Mathematical wording precision matters for user trust.
- **Study notes:** Concise file with high-frequency strings.

### `sources/desktop/plasma-workspace/po/is/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination KRunner plugin and its config UI.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger-word config, sorting choices.
- **Dependencies/integration:** KRunner process listing and kill actions.
- **Risks:** Safety-sensitive; action verbs must clearly indicate termination severity.
- **Study notes:** Includes both runtime and config-module terminology.

### `sources/desktop/plasma-workspace/po/is/plasma_runner_locations.po`
- **Purpose:** Localization for location runner (files, paths, URLs, email targets).
- **Important symbols/config:** “Open/Go to/Launch with/Send email” result actions.
- **Dependencies/integration:** KRunner mixed local/network path resolution.
- **Risks:** Ambiguous verbs could mislead result intent.
- **Study notes:** Good reference for path vs URL action phrasing.

### `sources/desktop/plasma-workspace/po/is/plasma_runner_placesrunner.po`
- **Purpose:** Localization for places runner (file manager locations).
- **Important symbols/config:** Keyword `places`, list-all and match-description strings.
- **Dependencies/integration:** KRunner + file manager places model.
- **Risks:** Low.
- **Study notes:** Minimal and straightforward.

### `sources/desktop/plasma-workspace/po/is/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents runner.
- **Important symbols/config:** Query description and “Open Containing Folder” action.
- **Dependencies/integration:** KRunner recent-document data source.
- **Risks:** Low.
- **Study notes:** One obsolete label indicates minor naming cleanup over time.

### `sources/desktop/plasma-workspace/po/is/plasma_runner_services.po`
- **Purpose:** Localization for service/application runner.
- **Important symbols/config:** Search-description text and jump-list format `%1 - %2`.
- **Dependencies/integration:** KRunner app/service discovery and action results.
- **Risks:** Placeholder ordering in combined action/app labels must remain intact.
- **Study notes:** Small but central to app-launch search UX.

### `sources/desktop/plasma-workspace/po/is/plasma_runner_sessions.po`
- **Purpose:** Localization for session-control runner commands.
- **Important symbols/config:** Trigger keywords for logout/shutdown/restart/lock/save/switch user and corresponding action labels.
- **Dependencies/integration:** KRunner integration with session/power management APIs.
- **Risks:** Command keyword accuracy directly affects discoverability and accidental triggering.
- **Study notes:** Contains old alternate session-listing behavior in obsolete block.

### `sources/desktop/plasma-workspace/po/is/plasma_runner_shell.po`
- **Purpose:** Localization for shell-command runner.
- **Important symbols/config:** “Run %1”, “Run in Terminal Window”, and query-description syntax note.
- **Dependencies/integration:** KRunner command execution pipeline.
- **Risks:** Security/expectation risk if wording implies different execution context.
- **Study notes:** Legacy obsolete strings show removed “run as different user” UI.

### `sources/desktop/plasma-workspace/po/is/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web-shortcut runner (including DuckDuckGo bang syntax).
- **Important symbols/config:** “Search %1 for %2” templates, query help, private/incognito actions.
- **Dependencies/integration:** KRunner web search provider shortcuts.
- **Risks:** Must preserve `%1/%2` order for provider/query correctness.
- **Study notes:** Compact but heavily template-driven.

### `sources/desktop/plasma-workspace/po/is/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Color picker label and dialog title.
- **Dependencies/integration:** Wallpaper config QML.
- **Risks:** Very low.
- **Study notes:** Tiny supporting file.

### `sources/desktop/plasma-workspace/po/is/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization for image/slideshow wallpaper plugin, CLI helper, and file-item action plugin.
- **Important symbols/config:** Fill modes, dynamic wallpaper switching modes, slideshow order/timing/folders, add/get/select actions, CLI error/success messages, “Set as Wallpaper” menu variants.
- **Dependencies/integration:** QML config/main/delegates + C++ backend (`plasma-apply-wallpaperimage`, `imagebackend`, file-item action plugin).
- **Risks:** High placeholder and mode-name density; mistranslating technical options (fill mode, variants, CLI errors) can break user understanding.
- **Study notes:** Includes both desktop and lockscreen wallpaper action paths, making it a key file for wallpaper UX and automation tooling.

