# Research: sources/desktop/plasma-workspace/po/nds/plasma_applet_org.kde.plasma.mediacontroller.po

Source group: `group-012910-a275d9f8e972`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/nds/klipper.po`
- **Purpose:** Low Saxon localization for Klipper (clipboard manager) UI, config pages, actions, history, and QML clipboard applet views.
- **Important symbols/config:** `klipper.kcfg` keys are visible in strings (`KeepClipboardContents`, `SyncClipboards`, `IgnoreSelection`, `IgnoreImages`, `MaxClipItems`, action popup timeout/options).
- **Dependencies & integration:** Maps to C++ (`configdialog.cpp`, `historymodel.cpp`, `klipper.cpp`) and QML (`ClipboardMenu.qml`, `EditPage.qml`, `BarcodePage.qml`) across clipboard daemon + plasmoid.
- **Risks:** Many `#, fuzzy` and empty `msgstr` entries indicate translation drift; `PO-Revision-Date` (2014) is much older than `POT-Creation-Date` (2026), so new UX text is likely untranslated.
- **Study notes:** Good file to trace clipboard feature evolution (QR code flow, starred items, explicit “selection vs clipboard” semantics).

### `sources/desktop/plasma-workspace/po/nds/krdb.po`
- **Purpose:** Localization for KRDB-generated GTK color/settings integration comments.
- **Important symbols/config:** Main active string is header comment template (`# created by KDE Plasma, %1`).
- **Dependencies & integration:** Tied to `krdb.cpp` output file generation; mostly user-facing comments in generated config.
- **Risks:** Very small file, but old obsolete entry references KDE4 wording; potential mismatch with current Plasma/Qt wording.
- **Study notes:** Low functional risk; mostly branding/help text correctness.

### `sources/desktop/plasma-workspace/po/nds/krunner.po`
- **Purpose:** Localization for KRunner app shell and main command UI.
- **Important symbols/config:** CLI options in `main.cpp` (`-c` clipboard query behavior, replace instance, plugin filtering/listing); QML actions in `RunCommand.qml`.
- **Dependencies & integration:** Bridges core KRunner executable and QML frontend (search field placeholders, config/pin controls, recent queries).
- **Risks:** Placeholder/command-line help strings partly untranslated; could degrade discoverability for nds users.
- **Study notes:** Useful index for runtime options and plugin-selection UX.

### `sources/desktop/plasma-workspace/po/nds/ksmserver.po`
- **Purpose:** Localization for Plasma session manager (login/logout/session lifecycle).
- **Important symbols/config:** Startup diagnostics, session restore/lock flags, XSMP wording, resource exhaustion warnings.
- **Dependencies & integration:** Used by `main.cpp`, `logout.cpp`, `server.cpp`; integrates with session restoration and lock-screen support.
- **Risks:** Newer reliability/error messages are untranslated; session-failure messaging clarity may suffer.
- **Study notes:** Includes modern resource-throttling notifications for broken apps exhausting session restore resources.

### `sources/desktop/plasma-workspace/po/nds/libkicker.po`
- **Purpose:** Localization for app launcher/menu library models and actions (favorites, recent, system actions).
- **Important symbols/config:** Action labels from `actionlist.cpp`, category labels from models (`appsmodel`, `recentusagemodel`, `rootmodel`, `systementry`).
- **Dependencies & integration:** Shared by kickoff-style launchers, task pinning, recent usage surfaces, and power/session entries.
- **Risks:** Mixed old/new terminology and fuzzy entries; “Often Used/Recent” distinctions may be inconsistent.
- **Study notes:** Strong map of launcher information architecture (Applications, Places, Files, Favorites, Power/Session).

### `sources/desktop/plasma-workspace/po/nds/libkworkspace.po`
- **Purpose:** Localization for display/session naming in workspace support library.
- **Important symbols/config:** `kdisplaymanager.cpp` strings for TTY/X login labels and session/location formatting.
- **Dependencies & integration:** Used where sessions/users/displays are listed (login/session switch flows).
- **Risks:** Small file; main risk is context-sensitive phrasing (`msgctxt`) quality.
- **Study notes:** Mostly formatting-level strings, not feature-level behavior.

### `sources/desktop/plasma-workspace/po/nds/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock plasmoid config and tooltip.
- **Important symbols/config:** `Show seconds hand`, `Show time zone`, tooltip format with current time/date.
- **Dependencies & integration:** QML config pages (`configGeneral.qml`) and runtime tooltip (`main.qml`).
- **Risks:** New tooltip text untranslated; basic options mostly translated.
- **Study notes:** Minimal surface area; low complexity.

### `sources/desktop/plasma-workspace/po/nds/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for Calendar plasmoid configuration.
- **Important symbols/config:** Calendar version mode, week numbers, compact icon content mode.
- **Dependencies & integration:** `configGeneral.qml` for popup/calendar icon behavior.
- **Risks:** Nearly all visible strings untranslated; nds users likely see English in settings.
- **Study notes:** Short but clearly stale translation coverage.

### `sources/desktop/plasma-workspace/po/nds/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Localization for Clipboard plasmoid shell UI (not full Klipper config).
- **Important symbols/config:** `Clipboard Contents`, empty state, `Clear History`, `Configure Clipboard…`.
- **Dependencies & integration:** `qml/main.qml` applet entry point; complements `klipper.po`.
- **Risks:** Partial translation with fuzzy entries; duplicates concepts from Klipper can diverge.
- **Study notes:** Keep synchronized terminology with `klipper.po` (“history”, “clipboard”).

### `sources/desktop/plasma-workspace/po/nds/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable-device notifications/actions.
- **Important symbols/config:** Mount/eject/remove/repair/check actions; rich status/error messages and authorization failures.
- **Dependencies & integration:** C++ action/message classes + QML device list/item UI.
- **Risks:** Safety-critical messaging (safe remove, busy files, repair) partly untranslated/fuzzy.
- **Study notes:** Good reference for error taxonomy (busy, auth, unknown, fs-errors, repair success).

### `sources/desktop/plasma-workspace/po/nds/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Localization for Digital Clock applet, calendar popup, time zones, formatting, and tooltip.
- **Important symbols/config:** Time/date format choices, 12/24h settings, time zone switching, add-ons, no-timezone warnings.
- **Dependencies & integration:** Multiple QML config pages + plugin C++ (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Risks:** Large number of untranslated modern strings; many UX flows will fall back to English.
- **Study notes:** High-value file for localization completeness due to breadth of daily-visible UI.

### `sources/desktop/plasma-workspace/po/nds/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout widget actions and descriptions.
- **Important symbols/config:** `data.js` action model (Lock, Switch user, Shut down, Restart, Log out, Sleep, Hibernate).
- **Dependencies & integration:** Plasmoid config + system session/power action entry points.
- **Risks:** Core actions partly untranslated/fuzzy; inconsistent capitalization style.
- **Study notes:** Mirrors many strings in session runner/look-and-feel logout screens; consistency matters.

### `sources/desktop/plasma-workspace/po/nds/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media control applet (transport, playback rate, player selection, tooltips).
- **Important symbols/config:** Actions for previous/play/pause/next/stop/quit/shuffle/repeat and playback speed labels.
- **Dependencies & integration:** QML main and expanded representations, media player integration.
- **Risks:** New controls (rate, player auto-choice) untranslated; can hurt usability.
- **Study notes:** Distinguishes app name + artist in tooltip context, so placeholder accuracy is important.

### `sources/desktop/plasma-workspace/po/nds/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for notifications/jobs center, including DND mode and transfer progress.
- **Important symbols/config:** Time-ago labels, remaining-time abbreviations, job summaries, quick reply, global shortcuts, DND presets.
- **Dependencies & integration:** Many QML components + C++ helpers (`filemenu.cpp`, `globalshortcuts.cpp`).
- **Risks:** High-volume untranslated strings in heavily-used UI; short-format labels (`%1 s`, `%1%`) need careful localization.
- **Study notes:** Critical for correctness of plural forms and concise status phrasing.

### `sources/desktop/plasma-workspace/po/nds/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for system tray UI and configuration.
- **Important symbols/config:** Per-entry visibility policies, icon size/spacing/direction, risk warnings for disabling tray items.
- **Dependencies & integration:** QML config and expanded views, app-specific tray control behavior.
- **Risks:** Safety/usability warning texts untranslated; users may not understand side effects (clipboard/notifications disable warnings).
- **Study notes:** Good source for policy language and accessibility text (`Grid with %1 items...`).

### `sources/desktop/plasma-workspace/po/nds/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop right-click contextual menu plugin.
- **Important symbols/config:** Actions like Show KRunner, Open Terminal, Lock Screen, Logout Screen, Display Configuration.
- **Dependencies & integration:** `menu.cpp` containment action plugin.
- **Risks:** A few fuzzy strings; action naming should stay aligned with global actions elsewhere.
- **Study notes:** Small but user-facing on every desktop.

### `sources/desktop/plasma-workspace/po/nds/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for “switch windows” containment action plugin.
- **Important symbols/config:** Config modes (`all windows`, `submenu per desktop`, `current desktop only`), menu labels.
- **Dependencies & integration:** `config.ui` + `switch.cpp`.
- **Risks:** Low; largely translated and stable.
- **Study notes:** Useful for understanding desktop-scoped window listing options.

### `sources/desktop/plasma-workspace/po/nds/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel package logout/splash screens.
- **Important symbols/config:** Countdown messaging, update+restart/shutdown actions, multi-user warning, firmware/bootloader restart intents.
- **Dependencies & integration:** `Logout.qml` and `Splash.qml`.
- **Risks:** Many critical shutdown/restart prompts untranslated; risk of user confusion at high-stakes actions.
- **Study notes:** Includes nuanced contexts (`Suspend to RAM`, button-short labels) that should remain consistent with other session UIs.

### `sources/desktop/plasma-workspace/po/nds/plasma_runner_baloosearch.po`
- **Purpose:** Localization for KRunner file search runner (Baloo).
- **Important symbols/config:** Category facets (Audio, Images, Videos, Documents, etc.) and action `Open Containing Folder`.
- **Dependencies & integration:** `baloosearchrunner.cpp` in KRunner result pipeline.
- **Risks:** Translator metadata placeholders still empty; category labels partly fuzzy.
- **Study notes:** Small but affects search result grouping readability.

### `sources/desktop/plasma-workspace/po/nds/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for bookmarks runner.
- **Important symbols/config:** Keywords and descriptions for listing/matching browser bookmarks.
- **Dependencies & integration:** `bookmarksrunner.cpp`.
- **Risks:** Minimal; mostly translated and stable.
- **Study notes:** Duplicate keyword contexts (`bookmarks`) appear intentionally for different providers.

### `sources/desktop/plasma-workspace/po/nds/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner.
- **Important symbols/config:** Expression capability text includes operators `+, -, /, *, !, ^`; action `Copy to Clipboard`; `Approximation` marker.
- **Dependencies & integration:** `calculatorrunner.cpp`.
- **Risks:** Some new strings untranslated; math-help text may lag implementation changes.
- **Study notes:** Good quick indicator of expression parser feature surface.

### `sources/desktop/plasma-workspace/po/nds/plasma_runner_kill.po`
- **Purpose:** Localization for process-kill runner and config UI.
- **Important symbols/config:** Signals (`SIGTERM`, `SIGKILL`), trigger word (`kill`), sort options (`CPU usage`, inverted, none).
- **Dependencies & integration:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Risks:** Potentially destructive action labels must be clear; mixed legacy phrasing.
- **Study notes:** Includes user-configurable trigger behavior, relevant for accidental command avoidance.

### `sources/desktop/plasma-workspace/po/nds/plasma_runner_locations.po`
- **Purpose:** Localization for location runner (files/dirs/network URLs/email links).
- **Important symbols/config:** Result actions: open, launch with app, go to URL, send email.
- **Dependencies & integration:** `locationrunner.cpp`.
- **Risks:** Low; mostly translated.
- **Study notes:** Useful for understanding protocol-sensitive action branching.

### `sources/desktop/plasma-workspace/po/nds/plasma_runner_placesrunner.po`
- **Purpose:** Localization for “places” runner (file manager places/bookmarks).
- **Important symbols/config:** Trigger keyword `places`, list/match descriptions.
- **Dependencies & integration:** `placesrunner.cpp`.
- **Risks:** Very small file; little risk beyond wording clarity.
- **Study notes:** Straightforward keyword-driven runner.

### `sources/desktop/plasma-workspace/po/nds/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent documents runner.
- **Important symbols/config:** Search description and `Open Containing Folder`.
- **Dependencies & integration:** `recentdocuments.cpp`.
- **Risks:** Sparse coverage, one key action string untranslated.
- **Study notes:** Complements recent-usage UI in launcher models.

### `sources/desktop/plasma-workspace/po/nds/plasma_runner_services.po`
- **Purpose:** Localization for app/service runner.
- **Important symbols/config:** Match description for app name/description; jump-list formatting `%1 - %2`.
- **Dependencies & integration:** `servicerunner.cpp` in KRunner app-launch results.
- **Risks:** Limited new text but some untranslated content.
- **Study notes:** Critical runner for general app launching.

### `sources/desktop/plasma-workspace/po/nds/plasma_runner_sessions.po`
- **Purpose:** Localization for session/power commands in KRunner.
- **Important symbols/config:** Keyword sets (`logout`, `shutdown`, `restart`, `lock`, `save session`, `switch user`) and action labels.
- **Dependencies & integration:** `sessionrunner.cpp`; maps textual commands to session manager operations.
- **Risks:** Command keyword accuracy is high impact; fuzzy entries could reduce trigger reliability/usability.
- **Study notes:** Strong source for canonical command vocabulary.

### `sources/desktop/plasma-workspace/po/nds/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** Action `Run in Terminal Window`, generic match description, `Run %1`.
- **Dependencies & integration:** `shellrunner.cpp`.
- **Risks:** Minimal current scope; many obsolete advanced-run options remain as historical strings.
- **Study notes:** Current active UI is compact compared to older KRun-style dialogs.

### `sources/desktop/plasma-workspace/po/nds/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web-shortcut runner.
- **Important symbols/config:** `Search %1 for %2`, DuckDuckGo bang syntax support, private/incognito search actions.
- **Dependencies & integration:** `webshortcutrunner.cpp`.
- **Risks:** New privacy-mode options untranslated; may confuse feature availability.
- **Study notes:** Shows modern browser-mode branching (private vs incognito naming).

### `sources/desktop/plasma-workspace/po/nds/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Color picker label and background color selection prompt.
- **Dependencies & integration:** `contents/ui/config.qml`.
- **Risks:** Very low; tiny file.
- **Study notes:** Good baseline style for simple wallpaper plugins.

### `sources/desktop/plasma-workspace/po/nds/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Localization for image/slideshow wallpaper plugin and CLI wallpaper apply tool.
- **Important symbols/config:** Fill/positioning modes, dynamic wallpaper switching policy, slideshow order/timing, add/get/select actions, CLI diagnostics (`plasma-apply-wallpaperimage.cpp`).
- **Dependencies & integration:** QML config UIs, backend plugin, file-item action plugin, command-line setter.
- **Risks:** Many new strings untranslated; operational error messages (invalid fill mode, DBus failure) may be English-only.
- **Study notes:** Richest wallpaper file; combines user UI + automation/CLI paths.

### `sources/desktop/plasma-workspace/po/nds/plasmashell.po`
- **Purpose:** Localization for core Plasma shell UI, startup/runtime OSDs, panel/desktop actions.
- **Important symbols/config:** Preview banner/version labels, edit mode toggles, crash/OpenGL errors, OSD toggles (audio/mic/wifi/bluetooth/power modes), panel config actions.
- **Dependencies & integration:** `main.cpp`, `desktopview.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`.
- **Risks:** Many untranslated modern strings; high-visibility shell messages may be inconsistent or fallback to English.
- **Study notes:** Central file for user-facing shell diagnostics and global actions.

### `sources/desktop/plasma-workspace/po/nds/plasmashellprivateplugin.po`
- **Purpose:** Localization for private shell plugin components (calendar internals, widget explorer, timezone selector, session models, battery naming).
- **Important symbols/config:** Widget compatibility warnings across Plasma versions, widget categories, timezone selector labels, screen lock settings metadata.
- **Dependencies & integration:** Mixed C++/QML internals used by widget explorer and shared shell components.
- **Risks:** Large untranslated surface; compatibility warning clarity is important for troubleshooting.
- **Study notes:** Key file for internal framework UX rather than a single applet.

### `sources/desktop/plasma-workspace/po/nds/soliduiserver.po`
- **Purpose:** Localization for Solid UI server prompts (device/password access prompts).
- **Important symbols/config:** Primary active prompt requiring password for `%1`.
- **Dependencies & integration:** `soliduiserver.cpp`, invoked during device access flows.
- **Risks:** Minimal active strings; legacy obsolete prompts indicate older device-chooser UX no longer in use.
- **Study notes:** Small but security-relevant prompt wording should remain clear.

