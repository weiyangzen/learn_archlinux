# Research: sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012831-5ae2816a8347`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Hungarian localization for the Digital Clock applet (clock face, tooltip, calendar/events, time zones, appearance/config UIs, clipboard calendar formats).
- **Important symbols/config:** `Plural-Forms: nplurals=2`; many `msgctxt` markers for UI role clarity (`@action:button`, `@label:listbox`, tooltip contexts); source anchors span QML and C++ plugin files.
- **Dependencies/integration:** Binds to `CalendarView.qml`, `config*.qml`, `Tooltip.qml`, and plugin code (`clipboardmenu.cpp`, `timezonemodel.cpp`) in `plasma-workspace`.
- **Risks/study notes:** Several active entries are untranslated (`msgstr ""` in `main.qml` time-offset strings and tooltip middle-click hint). Very large obsolete (`#~`) block indicates heavy churn; avoid mining obsolete strings as current behavior.

## `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for the Icon applet (file operations, properties, open containing folder).
- **Important symbols/config:** Error-path strings from `iconapplet.cpp` are operationally important (`Failed to create/copy...`).
- **Dependencies/integration:** QML front (`qml/main.qml`) plus backend `iconapplet.cpp`.
- **Risks/study notes:** `PO-Revision-Date` is old (2019) vs newer POT, so new upstream strings may be missing.

## `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout applet actions (lock, switch user, shutdown, restart, sleep, hibernate, logout screen).
- **Important symbols/config:** Action definitions come from `data.js`; config labels in `ConfigGeneral.qml`.
- **Dependencies/integration:** Integrates with session/power management actions exposed by Plasma.
- **Risks/study notes:** Contains empty translation (`"Unavailable"`) and fuzzy entries (e.g., punctuation/casing updates); likely partial update against 2026 POT.

## `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Localization for Virtual Keyboard tray applet states and actions.
- **Important symbols/config:** State strings distinguish `unavailable`, `disabled`, `visible`, and show-policy modes.
- **Dependencies/integration:** QML-only surface (`qml/main.qml`) tied to input-method subsystem.
- **Risks/study notes:** Two fuzzy strings for newer “show policy” modes suggest terminology may be provisional.

## `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media control widget (transport controls, playback rate, shuffle/repeat, player selection).
- **Important symbols/config:** Context-heavy strings (`Play/Pause` as verb states, rate formatting `%1x`, remaining time `-%1`).
- **Dependencies/integration:** Uses `ExpandedRepresentation.qml`, `AlbumArtStackView.qml`, `main.qml`; reflects MPRIS-style player control UX.
- **Risks/study notes:** Revision predates POT by months; check for missing post-2025 additions.

## `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Full localization for notifications/jobs applet, including DND controls, job progress, context actions, shortcuts, and status text.
- **Important symbols/config:** Rich plural handling for jobs/items/time; many `msgctxt` usage constraints (“keep short”, action roles).
- **Dependencies/integration:** Crosses QML UI and C++ helpers (`filemenu.cpp`, `fileinfo.cpp`, `globalshortcuts.cpp`).
- **Risks/study notes:** Recently revised and largely current; still worth validating terse OSD strings for space-constrained layouts.

## `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Localization for System Monitor widget shell and its config tabs.
- **Important symbols/config:** `%1 Details`, sensor label format `%1: %2`, launch action.
- **Dependencies/integration:** `package/contents/...` QML package strings for widget config and main display.
- **Risks/study notes:** Old PO revision (2023) against 2025 POT may miss newer strings.

## `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for System Tray UI/configuration, visibility policies, icon size/spacing, directionality, and safety warnings.
- **Important symbols/config:** Important risk warnings in `ConfigGeneral.qml` about disabling tray icons/clipboard/notifications.
- **Dependencies/integration:** QML-driven tray config and expanded representation.
- **Risks/study notes:** Several active entries are empty/fuzzy (`Quit %1`, “Show only in popup”, “Never show (disabled)”, etc.); this file likely needs completion pass.

## `sources/desktop/plasma-workspace/po/hu/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin that opens application launcher.
- **Important symbols/config:** One config checkbox (`Show applications by name`) and plugin config title.
- **Dependencies/integration:** `config.ui` + `launch.cpp` containment-action plugin surface.
- **Risks/study notes:** Very small file but old revision; easy candidate for quick freshness audit.

## `sources/desktop/plasma-workspace/po/hu/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization of desktop/panel context menu actions (KRunner, terminal, lock, logout screen, display config).
- **Important symbols/config:** Uses plugin-scoped contexts `plasma_containmentactions_contextmenu`.
- **Dependencies/integration:** `menu.cpp` containment action provider.
- **Risks/study notes:** Stable core strings; check if newer actions were added since 2024 revision.

## `sources/desktop/plasma-workspace/po/hu/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for “switch window” containment action and its display modes.
- **Important symbols/config:** Config radio options: flat list, per-desktop submenu, current desktop only.
- **Dependencies/integration:** `config.ui` and `switch.cpp`.
- **Risks/study notes:** PO is very old (2014) vs 2026 POT; high chance of untranslated new strings outside shown subset.

## `sources/desktop/plasma-workspace/po/hu/plasma_interactiveconsole.po`
- **Purpose:** Localization for Plasma interactive scripting console UI.
- **Important symbols/config:** Mode toggles (`Plasma`, `KWin`), execute/load/save workflow, runtime output.
- **Dependencies/integration:** `interactiveconsole.cpp`; developer-facing tool in Plasma workspace.
- **Risks/study notes:** Small and clear; verify consistency with similar strings in `plasmashellprivateplugin.po` obsolete copies.

## `sources/desktop/plasma-workspace/po/hu/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for logout/splash look-and-feel package (countdowns, update+restart/shutdown actions, firmware/boot-menu notices).
- **Important symbols/config:** Critical plural countdown strings and short button labels (`Keep short` context).
- **Dependencies/integration:** `contents/logout/Logout.qml` and splash screen text.
- **Risks/study notes:** At least one apparent semantic mismatch: `"Shutting down in 1 second"` translated as restart wording in singular form; fuzzy entries around UEFI/boot-target text need review.

## `sources/desktop/plasma-workspace/po/hu/plasma_runner_appstream.po`
- **Purpose:** Localization for AppStream KRunner plugin (discover non-installed software/components).
- **Important symbols/config:** Runner description and action label `Get %1…`.
- **Dependencies/integration:** `appstreamrunner.cpp`; ties KRunner to software metadata/app installers.
- **Risks/study notes:** Old PO revision (2021) vs 2025 POT.

## `sources/desktop/plasma-workspace/po/hu/plasma_runner_baloosearch.po`
- **Purpose:** Localization for Baloo-backed file search runner categories and actions.
- **Important symbols/config:** Category labels (`Audio`, `Images`, `Videos`, etc.) and “Open Containing Folder”.
- **Dependencies/integration:** `baloosearchrunner.cpp`; depends on Baloo indexing availability.
- **Risks/study notes:** Recently updated (2026), comparatively low localization drift risk.

## `sources/desktop/plasma-workspace/po/hu/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for browser bookmarks search runner.
- **Important symbols/config:** Trigger keyword `bookmarks`, query description strings.
- **Dependencies/integration:** `bookmarksrunner.cpp`; integrates browser/KDE bookmark sources.
- **Risks/study notes:** Very old revision (2010); likely stale terminology and potentially missing newer behavior.

## `sources/desktop/plasma-workspace/po/hu/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner (expression evaluation and copy result action).
- **Important symbols/config:** Syntax description includes operators `+, -, /, *, !, ^`; approximation marker.
- **Dependencies/integration:** `calculatorrunner.cpp`; KRunner math parser/executor.
- **Risks/study notes:** Functional strings look complete; verify math terminology consistency with other locales.

## `sources/desktop/plasma-workspace/po/hu/plasma_runner_kill.po`
- **Purpose:** Localization for process termination runner and its config UI.
- **Important symbols/config:** Actions `Send SIGTERM`, `Send SIGKILL`, trigger word `kill`, sorting options.
- **Dependencies/integration:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Risks/study notes:** Safety-sensitive wording; ensure user-facing “terminate” text stays unambiguous.

## `sources/desktop/plasma-workspace/po/hu/plasma_runner_locations.po`
- **Purpose:** Localization for location/path runner (local paths, network locations, URLs, mailto).
- **Important symbols/config:** Result action verbs: `Open`, `Launch with`, `Go to`, `Send email to`.
- **Dependencies/integration:** `locationrunner.cpp`; bridges typed paths to launcher behavior.
- **Risks/study notes:** Old translation snapshot (2013); review for modern URI terminology.

## `sources/desktop/plasma-workspace/po/hu/plasma_runner_placesrunner.po`
- **Purpose:** Localization for “Places” runner (file manager locations).
- **Important symbols/config:** Trigger `places`; list/search descriptions.
- **Dependencies/integration:** `placesrunner.cpp`, likely tied to KFilePlaces model.
- **Risks/study notes:** Contains awkward Hungarian in one line (“listázásakeresés”); needs copy edit.

## `sources/desktop/plasma-workspace/po/hu/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recently used documents runner.
- **Important symbols/config:** Query-description and action “Open Containing Folder”.
- **Dependencies/integration:** `recentdocuments.cpp`; probably pulls from recent-documents store.
- **Risks/study notes:** Sentence punctuation/flow can be improved; translation is dated (2017).

## `sources/desktop/plasma-workspace/po/hu/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner and jump-list action formatting.
- **Important symbols/config:** Composite label `%1 - %2` (action + app), generic app search description.
- **Dependencies/integration:** `servicerunner.cpp`; desktop entry/service discovery path.
- **Risks/study notes:** 2020 PO against 2025 POT suggests likely missing newer strings.

## `sources/desktop/plasma-workspace/po/hu/plasma_runner_sessions.po`
- **Purpose:** Localization for session-management runner commands (logout, shutdown, restart, lock, save session, switch user).
- **Important symbols/config:** Localized keyword triggers split by semicolons; command labels and descriptions.
- **Dependencies/integration:** `sessionrunner.cpp`; hooks into session manager/power actions.
- **Risks/study notes:** Recently updated; keyword quality matters for discoverability and should be regression-tested.

## `sources/desktop/plasma-workspace/po/hu/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** Action “Run in Terminal Window”, run result `Run %1`, syntax-help description.
- **Dependencies/integration:** `shellrunner.cpp`; command lookup/launch flow.
- **Risks/study notes:** Old (2017) but minimal; check if newer security prompts/options were added upstream.

## `sources/desktop/plasma-workspace/po/hu/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web-shortcuts runner including DuckDuckGo bang syntax and private/incognito search actions.
- **Important symbols/config:** Main pattern `Search %1 for %2`; descriptive string for shortcut-based browser queries.
- **Dependencies/integration:** `webshortcutrunner.cpp`; uses web shortcut providers and browser launch context.
- **Risks/study notes:** PO is 2021 with 2026 POT; private/incognito wording should be checked against current browser semantics.

## `sources/desktop/plasma-workspace/po/hu/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin.
- **Important symbols/config:** Two key config labels (`Color:`, color-picker dialog title).
- **Dependencies/integration:** `contents/ui/config.qml`.
- **Risks/study notes:** Tiny and stable; low risk.

## `sources/desktop/plasma-workspace/po/hu/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Major localization surface for image/slideshow wallpaper plugin plus CLI helper and file-manager action plugin.
- **Important symbols/config:** Fill/positioning modes, dynamic wallpaper switching policies, slideshow order/interval/folders, CLI error/success strings (`plasma-apply-wallpaperimage.cpp`).
- **Dependencies/integration:** Multiple modules: QML package UI, backend (`imagebackend.cpp`), command tool, file item action plugin.
- **Risks/study notes:** Recently revised and broad coverage; verify long error messages and technical terms (fill modes, DBus errors) for accuracy.

## `sources/desktop/plasma-workspace/po/hu/plasmashell.po`
- **Purpose:** Core Plasma Shell localization (startup errors, preview banner, edit mode, OSD texts, panel actions, global shell actions).
- **Important symbols/config:** Version-banner formats, OSD short labels, safety/diagnostic messages, command-line option descriptions.
- **Dependencies/integration:** Deeply tied to `plasmashell` C++ core (`desktopview.cpp`, `osd.cpp`, `shellcorona.cpp`, `main.cpp`, etc.).
- **Risks/study notes:** Includes hardcoded historical version labels (e.g., Plasma 6.0 beta/RC strings) that may be obsolete in active UI paths; review only if those code paths still reachable.

## `sources/desktop/plasma-workspace/po/hu/plasmashellprivateplugin.po`
- **Purpose:** Localization for internal shell plugin pieces: calendar delegates, widget explorer, timezone selector, applet compatibility warnings, session settings.
- **Important symbols/config:** Widget category taxonomy, “Get New Widgets”, compatibility diagnostics for Plasma version mismatch.
- **Dependencies/integration:** Mix of QML (`TimezoneSelector.qml`) and C++ (`widgetexplorer.cpp`, `plasmaappletitemmodel.cpp`, calendar helpers).
- **Risks/study notes:** Contains several fuzzy entries, including user-facing compatibility warnings; correctness here is important for troubleshooting UX.

## `sources/desktop/plasma-workspace/po/hu/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` executable (run plasmoids in windows, tray persistence behavior, CLI args).
- **Important symbols/config:** Option text for keep-alive in notification area and plugin/app-argument parameters.
- **Dependencies/integration:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Risks/study notes:** PO date (2023) suggests potential drift with 2026 POT.

## `sources/desktop/plasma-workspace/po/hu/session-shortcuts-kded.po`
- **Purpose:** Localization for session-management global shortcut action names.
- **Important symbols/config:** Confirmed vs “without confirmation” variants for logout/shutdown/reboot.
- **Dependencies/integration:** `kded` module `main.cpp` exposing actions to shortcut system.
- **Risks/study notes:** Small but high-impact labels; clarity is important to prevent accidental destructive actions.

## `sources/desktop/plasma-workspace/po/hu/soliduiserver.po`
- **Purpose:** Localization for Solid UI server prompts, especially password requirement for device access.
- **Important symbols/config:** Primary active string is device password prompt.
- **Dependencies/integration:** `soliduiserver.cpp`; storage/device handling UI path.
- **Risks/study notes:** Most legacy interaction strings are obsolete (`#~`); active coverage is minimal and may miss newer device UX text.

