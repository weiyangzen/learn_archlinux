# Research: sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012769-4ac393ce4a14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Greek localization for Device Notifier applet UI and storage actions.
- **Important symbols/config:** Strings tied to `actions/*`, `messageinfo.cpp`, and QML (`DeviceItem.qml`, `FullRepresentation.qml`, `main.qml`), including new fs-check/repair workflow (`Check for Errors`, `Repairing…`, auth and failure messages).
- **Dependencies:** Solid device stack, mount/eject/remove actions, QML status rendering, KDE i18n plural/context handling.
- **Integration role:** User-facing text for device lifecycle: mount/open/eject/remove/check/repair plus policy errors and busy-state diagnostics.
- **Risks:** Multiple `fuzzy`/empty translations on newly added repair/check strings can degrade UX consistency in Greek and hide nuanced states.

### `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Greek translations for Digital Clock applet, calendar popup, timezone management, and appearance settings.
- **Important symbols/config:** `configAppearance.qml`, `configCalendar.qml`, `configTimeZones.qml`, `Tooltip.qml`, `plugin/*`; covers time format, regional settings, timezone switching, add-ons, missing-timezone warnings.
- **Dependencies:** Plasma clock QML, calendar/event providers, timezone model, clipboard menu plugin.
- **Integration role:** Drives readability and correctness of high-frequency time/date interactions and settings discoverability.
- **Risks:** Several `fuzzy` and empty strings (offset labels, warnings, action labels) can produce partial English UI or unclear behavior in critical time settings.

### `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for Icon applet file/folder actions and errors.
- **Important symbols/config:** `iconapplet.cpp` error paths (folder creation/copy failures), properties/open-folder actions; `qml/main.qml` property entry.
- **Dependencies:** File operations and desktop-file handling for icon widget instances.
- **Integration role:** Small but important shell feedback around icon widget setup and context actions.
- **Risks:** Very old PO revision (2017) versus newer POT implies likely missing newer strings and potential untranslated additions.

### `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Translations for lock/logout applet actions and configuration labels.
- **Important symbols/config:** `data.js` action catalog (lock, switch user, shutdown, restart, logout, sleep, hibernate), `ConfigGeneral.qml`.
- **Dependencies:** Session/power management actions exposed in panel widget.
- **Integration role:** Provides concise action labels/tooltips for session transition controls.
- **Risks:** Some `fuzzy` entries and empty “Unavailable” can cause mixed-language action list or ambiguous disabled state.

### `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Greek text for virtual keyboard/input-method management applet.
- **Important symbols/config:** `qml/main.qml` statuses (`unavailable`, `disabled`, `visible`) and behavior modes (“show on non-mouse input”, “all input devices”).
- **Dependencies:** Virtual keyboard subsystem and System Settings KCM launcher.
- **Integration role:** Bridges quick toggles and deeper configuration for touch/IME workflows.
- **Risks:** `fuzzy` on newer mode strings may miscommunicate input-trigger semantics.

### `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization of media controller applet and expanded player controls.
- **Important symbols/config:** `ExpandedRepresentation.qml` playback rate/shuffle/repeat/transport actions, `main.qml` tooltip interaction hints.
- **Dependencies:** MPRIS player metadata/control surfaces.
- **Integration role:** High-visibility media UX in panel and popup, including multi-player selection.
- **Risks:** New playback-rate strings partly empty/fuzzy; may leave key speed-control UI untranslated.

### `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Greek localization for Notifications applet, job progress UI, DND controls, and related shortcuts.
- **Important symbols/config:** `components/*` (actions, job details, speed chart, reply field), `FullRepresentation.qml`, `main.qml`, `globalshortcuts.cpp`, `filemenu.cpp`.
- **Dependencies:** Notification daemon/service, file/job reporting, global shortcuts, QML model grouping.
- **Integration role:** Core notification center language layer for alerts, transfers, and suppression modes.
- **Risks:** Multiple fuzzy/empty newer strings (active notifications, history clear, speed labels, fullscreen reason, “View”) can reduce clarity in operational states.

### `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Localization for System Monitor applet shell UI and config tabs.
- **Important symbols/config:** `package/contents/config/config.qml`, `package/contents/ui/main.qml`; includes details page labels and “Open System Monitor…”.
- **Dependencies:** Sensor value formatting and System Monitor app linkage.
- **Integration role:** Lightweight entry point from panel widget to full monitoring app.
- **Risks:** Minimal scope; low risk aside from drift if upstream adds new sensor/detail terms.

### `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Greek strings for system tray applet behavior, visibility policies, layout, and warnings.
- **Important symbols/config:** `ConfigGeneral.qml` per-entry visibility modes, icon size/spacing/direction, risk acknowledgments for disabling tray items, `ExpandedRepresentation.qml`.
- **Dependencies:** StatusNotifier items, internal tray widgets (clipboard/notifications), panel geometry/orientation logic.
- **Integration role:** Governs discoverability and safety messaging for tray customization.
- **Risks:** Many new advisory and mode strings are empty/fuzzy; this can hide important warnings about disabling critical tray components.

### `sources/desktop/plasma-workspace/po/el/plasma_containmentactions_applauncher.po`
- **Purpose:** Translations for containment action plugin that triggers application launcher.
- **Important symbols/config:** `config.ui` option “Show applications by name”; plugin configure label in `launch.cpp`.
- **Dependencies:** Plasma containment actions framework.
- **Integration role:** Adds right-click/gesture action route into app launcher behavior.
- **Risks:** Small footprint; low functional risk.

### `sources/desktop/plasma-workspace/po/el/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop context-menu containment action plugin.
- **Important symbols/config:** `menu.cpp` entries for KRunner, terminal, lock/logout, display config, separators and wallpaper actions.
- **Dependencies:** Desktop shell actions and context-menu composition.
- **Integration role:** Text layer for primary desktop right-click workflow.
- **Risks:** Minor translation typo risk (`['Άλλες ενέργειες]`) and fuzzy legacy entries.

### `sources/desktop/plasma-workspace/po/el/plasma_containmentactions_switchwindow.po`
- **Purpose:** Strings for window-switch containment action plugin.
- **Important symbols/config:** `config.ui` modes (all windows, per desktop submenu, current desktop only), `switch.cpp` menu titles.
- **Dependencies:** Virtual desktop/window listing backends.
- **Integration role:** Provides alternate window switching action from containment interactions.
- **Risks:** Low; config choices are straightforward.

### `sources/desktop/plasma-workspace/po/el/plasma_interactiveconsole.po`
- **Purpose:** Localization for Plasma/KWin scripting interactive console.
- **Important symbols/config:** `interactiveconsole.cpp` editor/output panes, load/save/open, execute/runtime, mode toggles.
- **Dependencies:** Script execution environment for Plasma shell and KWin.
- **Integration role:** Developer tooling surface inside workspace ecosystem.
- **Risks:** Mostly stable; one grammatical issue in failure string (“φόρτωσης”) may affect polish only.

### `sources/desktop/plasma-workspace/po/el/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Greek text for look-and-feel shell components (logout/restart/shutdown dialogs, splash).
- **Important symbols/config:** `contents/logout/Logout.qml` countdown/plural paths, update-aware actions, UEFI/boot-loader hints; `contents/splash/Splash.qml`.
- **Dependencies:** Session manager, package updates, firmware reboot options.
- **Integration role:** Critical confirmation and countdown wording during power/session transitions.
- **Risks:** Some fuzzy firmware/boot texts; accuracy matters because these are high-stakes actions.

### `sources/desktop/plasma-workspace/po/el/plasma_runner_appstream.po`
- **Purpose:** Localization for AppStream KRunner plugin (discover non-installed components).
- **Important symbols/config:** `appstreamrunner.cpp` query description and install action (`Get %1…`).
- **Dependencies:** AppStream metadata and software center integration.
- **Integration role:** Extends search to discover/installable software.
- **Risks:** Limited scope; low.

### `sources/desktop/plasma-workspace/po/el/plasma_runner_baloosearch.po`
- **Purpose:** Greek strings for Baloo file search runner categories and actions.
- **Important symbols/config:** `baloosearchrunner.cpp` category labels (Audio/Images/Videos/etc.), containing-folder action.
- **Dependencies:** Baloo indexer and KRunner result presentation.
- **Integration role:** Primary local content search categorization.
- **Risks:** Placeholder translator fields (`Your names/emails`) and empty “File Search” indicate incomplete localization metadata/content.

### `sources/desktop/plasma-workspace/po/el/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for browser bookmarks KRunner plugin.
- **Important symbols/config:** `bookmarksrunner.cpp` list/search commands and descriptions.
- **Dependencies:** Browser bookmark providers (incl. Konqueror path).
- **Integration role:** Enables quick bookmark recall from runner.
- **Risks:** Very old revision (2010) suggests drift risk with newer query/help strings.

### `sources/desktop/plasma-workspace/po/el/plasma_runner_calculatorrunner.po`
- **Purpose:** Greek text for calculator runner prompt/actions.
- **Important symbols/config:** `calculatorrunner.cpp` copy action, expression capability description, approximation marker.
- **Dependencies:** Math parser/evaluator in KRunner.
- **Integration role:** Everyday inline calculations in launcher/search.
- **Risks:** Low; appears mostly updated.

### `sources/desktop/plasma-workspace/po/el/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination runner and its config UI.
- **Important symbols/config:** `killrunner.cpp` SIGTERM/SIGKILL actions and process metadata; `killrunner_config.*` trigger word/sorting options.
- **Dependencies:** Process listing/signaling and KRunner trigger handling.
- **Integration role:** Administrative quick-kill workflow from runner.
- **Risks:** Tooltips/phrasing include awkward Greek; clarity matters for destructive actions.

### `sources/desktop/plasma-workspace/po/el/plasma_runner_locations.po`
- **Purpose:** Strings for generic location/path runner.
- **Important symbols/config:** `locationrunner.cpp` open/launch/go/email actions and search description for local/network/web paths.
- **Dependencies:** URL parsing, file manager, protocol handlers, mailto handling.
- **Integration role:** Broad path/location resolution from KRunner.
- **Risks:** Old revision (2013) may miss modern behavior descriptors.

### `sources/desktop/plasma-workspace/po/el/plasma_runner_placesrunner.po`
- **Purpose:** Localization for Places runner (file manager bookmarked locations).
- **Important symbols/config:** `placesrunner.cpp` trigger keyword and list/search descriptions.
- **Dependencies:** Places model from file manager stack.
- **Integration role:** Fast access to common locations via runner.
- **Risks:** Old 2010 PO revision; likely terminology drift.

### `sources/desktop/plasma-workspace/po/el/plasma_runner_recentdocuments.po`
- **Purpose:** Greek strings for recent documents runner.
- **Important symbols/config:** `recentdocuments.cpp` search description and “Open Containing Folder” action.
- **Dependencies:** Recent-documents store and file actions.
- **Integration role:** Recency-based retrieval in KRunner.
- **Risks:** Low, mostly maintained.

### `sources/desktop/plasma-workspace/po/el/plasma_runner_services.po`
- **Purpose:** Localization for application/service search runner.
- **Important symbols/config:** `servicerunner.cpp` app match description and jump-list formatting `%1 - %2`.
- **Dependencies:** Application metadata (desktop files), jump list actions.
- **Integration role:** Main app-launch discovery route in runner.
- **Risks:** Old revision (2016) and fuzzy legacy terms could leave newer strings untranslated.

### `sources/desktop/plasma-workspace/po/el/plasma_runner_sessions.po`
- **Purpose:** Session-management runner localization (logout/shutdown/restart/lock/save/switch user).
- **Important symbols/config:** `sessionrunner.cpp` keyword triggers and command labels.
- **Dependencies:** Session/power control backends and KRunner keyword matching.
- **Integration role:** Natural-language system control from runner.
- **Risks:** Contains fuzzy string updates (poweroff keyword, switch-user wording); inaccurate keywords reduce discoverability.

### `sources/desktop/plasma-workspace/po/el/plasma_runner_shell.po`
- **Purpose:** Greek strings for shell command runner.
- **Important symbols/config:** `shellrunner.cpp` command match description, run action, “Run in Terminal Window”.
- **Dependencies:** Shell command resolution and terminal launcher.
- **Integration role:** Command execution fallback/advanced route in KRunner.
- **Risks:** Old PO (2016) may not track newer help text.

### `sources/desktop/plasma-workspace/po/el/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web-shortcuts runner (including DuckDuckGo bang syntax/private search).
- **Important symbols/config:** `webshortcutrunner.cpp` search action templating and provider-specific phrasing.
- **Dependencies:** Web shortcut provider registry and browser launch modes.
- **Integration role:** Query redirection to search engines/sites from runner.
- **Risks:** Moderate if shortcut docs change; currently mostly updated.

### `sources/desktop/plasma-workspace/po/el/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Minimal localization for solid-color wallpaper config.
- **Important symbols/config:** `contents/ui/config.qml` color selector label/dialog text.
- **Dependencies:** Wallpaper plugin config UI.
- **Integration role:** Basic wallpaper mode configuration.
- **Risks:** Very low.

### `sources/desktop/plasma-workspace/po/el/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Extensive localization for image/slideshow wallpaper plugin and CLI helper.
- **Important symbols/config:** QML config for positioning/dynamic variants/day-night switching/background blur; slideshow controls; file-item actions; `plasma-apply-wallpaperimage.cpp` CLI/error paths.
- **Dependencies:** Wallpaper backend, KPackage wallpapers, file dialogs, DBus/setter tooling, slideshow folder scanning.
- **Integration role:** Central desktop wallpaper UX (single image, dynamic, slideshow, context-menu set-as-wallpaper).
- **Risks:** Many newer strings empty/fuzzy (dynamic switching/select all/configure) can leave mixed-language advanced features.

### `sources/desktop/plasma-workspace/po/el/plasmashell.po`
- **Purpose:** Core Plasma shell localization (startup banners, edit mode, OSD, panel/desktop management, errors).
- **Important symbols/config:** `desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`; includes preview-banner controls, GL failure messaging, global actions.
- **Dependencies:** Entire shell runtime, graphics stack checks, OSD emitters, activity/panel management.
- **Integration role:** High-impact top-level shell messaging and action labels across session.
- **Risks:** Some fuzzy/empty entries (e.g., Exit Edit Mode, OSD `%1%`, Manage Desktops and Panels) and version-labeled strings may age quickly.

### `sources/desktop/plasma-workspace/po/el/plasmashellprivateplugin.po`
- **Purpose:** Localization for private shell plugin components (calendar widgets, widget explorer, session settings, timezone selector).
- **Important symbols/config:** `calendar/*`, `shellprivate/widgetexplorer.cpp`, compatibility warnings in `plasmaappletitemmodel.cpp`, timezone selector QML labels.
- **Dependencies:** Widget metadata, calendar models, session lock settings, timezone UI component.
- **Integration role:** Supplies reusable strings across internal shell modules and widget discovery/install flows.
- **Risks:** Several fuzzy/empty new strings (timezone selector, keep-open tooltip, user-installed label) can impact accessibility and onboarding clarity.

### `sources/desktop/plasma-workspace/po/el/plasmawindowed.po`
- **Purpose:** Greek strings for `plasmawindowed` executable and options.
- **Important symbols/config:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`; keep-alive-in-tray mode, shell plugin forcing, applet arguments.
- **Dependencies:** Windowed plasmoid host runtime.
- **Integration role:** Developer/power-user utility to run plasmoids standalone.
- **Risks:** Low; concise surface.

### `sources/desktop/plasma-workspace/po/el/session-shortcuts-kded.po`
- **Purpose:** Localization for session-management global shortcut daemon actions.
- **Important symbols/config:** `main.cpp` actions: show logout screen, logout/shutdown/reboot with and without confirmation.
- **Dependencies:** KDED shortcut registration and session control backend.
- **Integration role:** Maps keyboard shortcuts to canonical power/session actions.
- **Risks:** Low functional risk; wording precision still important for destructive no-confirmation actions.

### `sources/desktop/plasma-workspace/po/el/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt for device access.
- **Important symbols/config:** `soliduiserver.cpp` auth prompt message.
- **Dependencies:** Solid hardware/storage access and auth flow.
- **Integration role:** Security-sensitive prompt during device mount/access.
- **Risks:** Very old PO revision (2008) suggests outdated coverage; new device-flow strings may be missing outside this single prompt.

**Cross-file study notes**
- Many files have **POT dates in 2025–2026 but PO revisions in 2024 or earlier**, indicating likely untranslated deltas.
- Repeated risk pattern: `#, fuzzy` and empty `msgstr` on newly introduced UX/security/power-management strings.
- Highest-priority audit targets for localization completeness: **notifications, systemtray, devicenotifier, digitalclock, wallpaper image, plasmashell, plasmashellprivateplugin**.

