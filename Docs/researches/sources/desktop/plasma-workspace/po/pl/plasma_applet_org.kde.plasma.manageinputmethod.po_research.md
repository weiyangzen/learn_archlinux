# Research: sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012939-00800e4c52df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Polish localization for the Digital Clock plasmoid (clock, calendar, time zones, tooltip, clipboard formats, warning states).
- **Important symbols/config:** Rich `msgctxt` usage for UI semantics (`@action:button`, `@info:tooltip`, listbox options), pluralized hour-offset strings in `main.qml`, Polish `Plural-Forms` (3 forms), metadata points to recent POT/PO sync (2026).
- **Dependencies/integration role:** Binds strings to QML (`CalendarView.qml`, `configAppearance.qml`, `Tooltip.qml`) and C++ plugin pieces (`clipboardmenu.cpp`, `timezonemodel.cpp`), directly affecting runtime text in panel clock popup/config.
- **Risks/study notes:** Very large `#~` obsolete block (legacy time zone/country names, old UI labels) increases merge noise and maintenance burden; verify active vs obsolete strings during localization QA.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for the Icon plasmoid (file/folder opening, properties, icon widget setup errors).
- **Important symbols/config:** Error-path strings from `iconapplet.cpp`, action labels from QML (`Properties`), standard KDE plural config.
- **Dependencies/integration role:** Used by file-like desktop/panel icon widget behavior and error reporting.
- **Risks/study notes:** PO revision is from 2017 while POT is 2025, so translation freshness is likely low; higher chance of untranslated/new strings in upstream evolution.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout/power actions plasmoid.
- **Important symbols/config:** Action inventory in `data.js` (lock, switch user, shutdown, restart, sleep, hibernate), tooltip/context strings, “Unavailable” state.
- **Dependencies/integration role:** Hooks into session/power management actions exposed in panel applet UI.
- **Risks/study notes:** Contains fuzzy obsolete entries; active strings are current (2026), but historical variants suggest frequent UX wording changes.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Localization for virtual keyboard/input-method management applet.
- **Important symbols/config:** State labels (unavailable/disabled/visible), behavior modes (“show on non-mouse input”), config launcher string.
- **Dependencies/integration role:** QML-only surface for OSK state toggling and settings entry.
- **Risks/study notes:** Small file but state wording must stay consistent with system settings terminology to avoid UX ambiguity.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media controller widget (transport controls, playback rate, player switching).
- **Important symbols/config:** Distinct `msgctxt` for play/pause semantics, tooltip templates with artist/app placeholders, rate formatting (`%1x`).
- **Dependencies/integration role:** Used across compact and expanded QML representations for MPRIS-like control UX.
- **Risks/study notes:** PO date (2025-08) predates POT (2025-11); minor drift risk for newer strings/options.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Major localization set for notifications/jobs UI (history, DND, actions, file-job progress).
- **Important symbols/config:** Heavy pluralization for files/items/time remaining; many action contexts; DND scheduling phrases; global shortcut labels.
- **Dependencies/integration role:** Spans QML components and C++ helpers (`filemenu.cpp`, `globalshortcuts.cpp`), central to shell notification center and transfer jobs UX.
- **Risks/study notes:** High string volume and dynamic placeholders make regression-prone area; ensure plural/case correctness and consistency between “unread” vs “active” counts.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Localization for System Monitor plasmoid shell/config.
- **Important symbols/config:** Minimal strings for appearance/details tabs and “Open System Monitor…” action.
- **Dependencies/integration role:** Bridges compact plasmoid view to full System Monitor app.
- **Risks/study notes:** PO revision is older (2023) than POT (2025); likely stale for any newly added options.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for System Tray applet and its configuration.
- **Important symbols/config:** Visibility policies, category labels, icon size/spacing/direction controls, high-impact warning tooltips about disabling tray items.
- **Dependencies/integration role:** Drives tray config UX and hidden-items popup behavior.
- **Risks/study notes:** Complex advisory text (`kde-kuit-format`) is sensitive to translation accuracy; semantic mistakes here can mislead users about breakage/support expectations.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin tied to application launcher behavior.
- **Important symbols/config:** Checkbox label in `config.ui`, plugin config title.
- **Dependencies/integration role:** Desktop/panel mouse/containment action system.
- **Risks/study notes:** Very small and older PO (2021) vs newer POT; low complexity but freshness risk.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop contextual menu containment actions.
- **Important symbols/config:** Actions like KRunner, terminal, lock/logout screen, display config, separators, wallpaper actions.
- **Dependencies/integration role:** Maps right-click containment menu entries to user-visible labels.
- **Risks/study notes:** Moderate churn visible via obsolete entries; ensure consistent terminology with modern Plasma menus.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for window-switch containment action plugin.
- **Important symbols/config:** Config radio modes (all windows, per-desktop submenu, current desktop only), “All Desktops”.
- **Dependencies/integration role:** Integrated into containment action dispatch for window navigation.
- **Risks/study notes:** PO revision is very old (2014) while POT is 2026; likely stale wording and potential missing new strings.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_interactiveconsole.po`
- **Purpose:** Localization for Plasma scripting interactive console.
- **Important symbols/config:** Toolbar mode toggles (Plasma/KWin), file load/save/open strings, runtime/output messages.
- **Dependencies/integration role:** Developer tooling for scripting shell behavior.
- **Risks/study notes:** Compact but technical; error strings with HTML (`<b>%1</b>`) must preserve markup safely.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel package UI (logout/shutdown/restart dialogs, splash text).
- **Important symbols/config:** Countdown plurals, firmware/bootloader transition warnings, update-and-restart/shutdown action variants.
- **Dependencies/integration role:** Shared session-end UX across lock/logout flows and splash branding.
- **Risks/study notes:** Safety-critical wording (session loss, firmware boot) must be precise; action labels must clearly distinguish immediate vs delayed operations.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream runner (discover non-installed software).
- **Important symbols/config:** Query help text (`:q:` pattern), install action label (`Get %1…`).
- **Dependencies/integration role:** KRunner plugin discovery/install workflow.
- **Risks/study notes:** Older PO (2021) vs newer POT; check for translated clarity of discovery intent.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_runner_baloosearch.po`
- **Purpose:** Localization for KRunner file/content search runner backed by Baloo indexing.
- **Important symbols/config:** Category labels (Audio, Images, Videos, etc.), “Open Containing Folder”, runner name.
- **Dependencies/integration role:** Connects indexed search results to KRunner UI.
- **Risks/study notes:** Category nouns should match global file-manager vocabulary for consistency.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for browser bookmarks runner.
- **Important symbols/config:** Search/list help strings and keyword trigger (`bookmarks`).
- **Dependencies/integration role:** KRunner integration with browser bookmark sources.
- **Risks/study notes:** Very old PO (2010) indicates high stale risk despite small string set.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner.
- **Important symbols/config:** Clipboard action, parser help text for supported operators, approximation marker.
- **Dependencies/integration role:** KRunner math evaluation UI and result actions.
- **Risks/study notes:** Help text should stay aligned with actual parser capabilities to avoid misleading users.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination runner.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word config, sorting options in config UI.
- **Dependencies/integration role:** KRunner admin-style process control path.
- **Risks/study notes:** Security/safety sensitive action names; explicit signal wording is good, but config tooltip already notes uncertain effect.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_runner_locations.po`
- **Purpose:** Localization for location/path runner (files, network locations, URLs, email targets).
- **Important symbols/config:** Action templates (“Open”, “Go to”, “Launch with”, “Send email to”).
- **Dependencies/integration role:** KRunner generic location resolution.
- **Risks/study notes:** Old PO (2013); verify modern URI/network terminology.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_runner_placesrunner.po`
- **Purpose:** Localization for file-manager “Places” runner.
- **Important symbols/config:** Trigger keyword `places`, list/search descriptions.
- **Dependencies/integration role:** KRunner integration with Dolphin/KIO places model.
- **Risks/study notes:** Minimal but old translation vintage.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents runner.
- **Important symbols/config:** “Open Containing Folder”, query help.
- **Dependencies/integration role:** KRunner recent files workflow.
- **Risks/study notes:** Straightforward; ensure consistent wording with other runners using the same open-folder action.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner (name/description matching and jump-list actions).
- **Important symbols/config:** `%1 - %2` jump-list format, search help text.
- **Dependencies/integration role:** Core KRunner app-launch result provider.
- **Risks/study notes:** PO is older (2020) than POT (2025-12); potential mismatch for newer service metadata features.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_runner_sessions.po`
- **Purpose:** Localization for session-control runner (logout/reboot/shutdown/lock/save session/switch user).
- **Important symbols/config:** Keyword aliases separated by semicolons, command labels, descriptive help strings.
- **Dependencies/integration role:** KRunner session management command layer.
- **Risks/study notes:** Keyword translations are operational (affect discoverability); duplicated variants suggest cleanup opportunities.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_runner_shell.po`
- **Purpose:** Localization for shell-command runner.
- **Important symbols/config:** “Run in Terminal Window”, query syntax help, action template “Run %1”.
- **Dependencies/integration role:** KRunner command execution pipeline.
- **Risks/study notes:** Old PO (2016); ensure terms align with current terminal/command UX wording.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcuts runner, including DuckDuckGo bang behavior.
- **Important symbols/config:** Search action templates, private/incognito window variants, help text with `:q:`.
- **Dependencies/integration role:** KRunner web search dispatch using browser/webshortcut providers.
- **Risks/study notes:** PO (2021) may miss newer shortcut UX changes; private/incognito wording should match browser defaults.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Color chooser labels only.
- **Dependencies/integration role:** Wallpaper configuration dialog.
- **Risks/study notes:** Tiny and old (2014), but low complexity and low breakage surface.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization for image/slideshow wallpaper plugin plus CLI/apply helpers.
- **Important symbols/config:** Positioning/fill modes, dynamic wallpaper switching modes, slideshow ordering/interval units, folder/image management actions, CLI error/success paths in `plasma-apply-wallpaperimage.cpp`.
- **Dependencies/integration role:** Integrates QML config UI, backend plugin, file-item action plugin (“Set as Wallpaper”), and command-line wallpaper apply tool.
- **Risks/study notes:** High functional coupling (UI + CLI + plugin); placeholder-heavy error strings and mode names must stay exact with backend expectations.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasmashell.po`
- **Purpose:** Core Plasma Shell localization (startup/errors, desktop/panel controls, OSD messages, shortcuts, edit mode).
- **Important symbols/config:** Version banner strings, preview-banner hide workflow, shell command-line options, many OSD state notifications (audio, radios, touchpad, power profile).
- **Dependencies/integration role:** Central shell executable and runtime UI text across desktop/panel/system OSD.
- **Risks/study notes:** Very broad blast radius; inconsistent translation of technical terms can affect diagnostics and user trust during startup failures.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasmashellprivateplugin.po`
- **Purpose:** Localization for private shell plugin internals (calendar components, widget explorer, session/private models, timezone selector).
- **Important symbols/config:** Widget category taxonomy, compatibility warnings for widget Plasma version mismatches, timezone map selectors, calendar navigation labels.
- **Dependencies/integration role:** Shared internal UI layer used by multiple shell-facing components.
- **Risks/study notes:** Mixed domains in one catalog (calendar, widgets, session) increase review complexity; compatibility warnings must remain clear and actionable.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` host app (running plasmoids in standalone windows).
- **Important symbols/config:** CLI descriptions (debugger, shell plugin, applet args, stay-alive in tray), close action template.
- **Dependencies/integration role:** Developer/user tool for launching applets outside panel/desktop containment.
- **Risks/study notes:** PO is from 2023 vs POT 2026; potential staleness for newer command options.

### FILE: `sources/desktop/plasma-workspace/po/pl/session-shortcuts-kded.po`
- **Purpose:** Localization for session-management global shortcut daemon module.
- **Important symbols/config:** Action names for logout/shutdown/reboot with and without confirmation.
- **Dependencies/integration role:** KDED shortcut registration/UI labels in shortcut settings.
- **Risks/study notes:** Small, direct mapping; correctness matters because these labels describe destructive actions.

### FILE: `sources/desktop/plasma-workspace/po/pl/soliduiserver.po`
- **Purpose:** Localization for Solid UI server prompts (device access password requests).
- **Important symbols/config:** Main authentication prompt with device placeholder `%1`.
- **Dependencies/integration role:** Hardware/storage access UX via Solid stack.
- **Risks/study notes:** Minimal catalog; wording must stay unambiguous for security prompts.

