# Research: sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_applet_org.kde.plasma.mediacontroller.po

Source group: `group-013023-739ed42926ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Serbian (ijekavian) localization for the Plasma Clipboard applet UI.
- **Important symbols/config:** Standard PO header (`Plural-Forms: nplurals=4`), active strings for `qml/main.qml`, many obsolete (`#~`) barcode/QR-related entries indicating removed or refactored features.
- **Dependencies:** KDE i18n pipeline (`kde-format`), QML frontend (`qml/main.qml`) in `plasma-workspace`.
- **Integration role:** Provides runtime UI text for clipboard panel actions like history clearing and configuration.
- **Risks:** Several `fuzzy` entries and old `PO-Revision-Date` (2015) vs recent POT (2026) suggest drift; potential inconsistent terminology/ellipsis style.
- **Study notes:** Compare active clipboard UI code with obsolete QR/barcode history to understand feature churn and translation debt.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for the Device Notifier applet (mount/eject/remove/repair flows).
- **Important symbols/config:** Rich use of `msgctxt` for action semantics, pluralized blocking-app messages, many new empty translations.
- **Dependencies:** C++ action/message classes (`actions/*.cpp`, `messageinfo.cpp`) and QML views (`DeviceItem.qml`, `FullRepresentation.qml`, `main.qml`).
- **Integration role:** Text layer for storage-device UX, authorization errors, filesystem check/repair status, and removable-device filtering.
- **Risks:** Large untranslated surface and fuzzy mappings can degrade safety-critical device operation messaging.
- **Study notes:** Prioritize translating authorization/error strings first; they carry highest user-impact.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Localization for Digital Clock applet, calendar popup, and timezone configuration.
- **Important symbols/config:** Extensive context annotations (`@label:listbox`, `@action:button`), plural offsets for time differences, and very large obsolete timezone city block.
- **Dependencies:** QML config/popup files plus plugin C++ (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Integration role:** Drives clock/calendar/timezone UX copy, including warnings when timezone is unset.
- **Risks:** Many untranslated strings in modern settings paths; old city-name corpus may hide stale localization assumptions.
- **Study notes:** Separate concerns: active UI strings vs archival timezone-name data; validate plural handling for hour/minute offset messages.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for the Icon widget/applet (file-like launcher behavior).
- **Important symbols/config:** Error messages in `iconapplet.cpp` for folder/file-copy failures; properties actions.
- **Dependencies:** C++ applet backend and QML main UI.
- **Integration role:** User-visible diagnostics for icon-widget setup and file interaction.
- **Risks:** Mostly translated, but old revision date may miss newer UX conventions.
- **Study notes:** Verify terminology consistency for “containing folder” and “properties” across Plasma modules.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout applet action catalog.
- **Important symbols/config:** `data.js` defines action labels/tooltips (lock, switch user, shutdown, restart, sleep/hibernate); one config page.
- **Dependencies:** QML config + JavaScript action metadata.
- **Integration role:** Supplies strings for session/power commands exposed in panel widget.
- **Risks:** Multiple untranslated core actions (“Shut down”, “Restart”, “Log out”) can leave mixed-language critical controls.
- **Study notes:** Check alignment with session runner and look-and-feel logout strings to avoid inconsistent verbs.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media playback control applet.
- **Important symbols/config:** Strings for transport controls, repeat/shuffle, playback rate, tooltips with interaction hints.
- **Dependencies:** QML (`ExpandedRepresentation.qml`, `main.qml`, `AlbumArtStackView.qml`).
- **Integration role:** Text for MPRIS-like player controls in tray/panel.
- **Risks:** Newer features (rate, repeat variants) partly untranslated/fuzzy; can reduce discoverability.
- **Study notes:** Validate concise translations for button labels that must fit compact controls.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for Notifications applet, job progress UI, DND controls, and notification actions.
- **Important symbols/config:** Heavy contextualization, many plural forms (`jobs`, `remaining time`, `items/files/folders`), shortcut OSD messages.
- **Dependencies:** Multiple QML components, plus C++ helpers (`filemenu.cpp`, `fileinfo.cpp`, `globalshortcuts.cpp`).
- **Integration role:** Central text layer for notification center, transfer jobs, reply actions, and history management.
- **Risks:** Many fuzzy/untranslated operational strings in high-traffic UI; plural correctness critical for status readability.
- **Study notes:** Audit string families by feature area (job details, DND, context menus) for consistent tone and ellipsis usage.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for System Tray applet and its configuration UX.
- **Important symbols/config:** Visibility-mode enums, category names, panel icon sizing/spacing/direction options, warning tips for disabling tray items.
- **Dependencies:** QML config/representation components.
- **Integration role:** Defines admin/user-facing copy for tray behavior and entry policy.
- **Risks:** Many untranslated modern guidance strings (risk disclaimers, touch-mode note) may weaken safe configuration UX.
- **Study notes:** Prioritize translating safety warning blocks and combobox labels first.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin that launches app menu.
- **Important symbols/config:** `config.ui` option “Show applications by name”; plugin configuration title.
- **Dependencies:** Qt UI form + C++ launcher plugin.
- **Integration role:** Affects desktop/panel mouse-action plugin settings.
- **Risks:** Minimal file, but untranslated config option hurts discoverability.
- **Study notes:** Cross-check phrasing with other app-launcher settings modules.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for contextual-menu containment action plugin.
- **Important symbols/config:** Actions include KRunner, terminal, lock, logout screen, display config; configurable action separators/tokens.
- **Dependencies:** `menu.cpp` plugin logic.
- **Integration role:** Text for right-click desktop/panel contextual action integration.
- **Risks:** Some security/session actions fuzzy or untranslated.
- **Study notes:** Ensure “Show Logout Screen” wording aligns with lock/logout applet.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for window-switch containment action plugin.
- **Important symbols/config:** `config.ui` modes for all windows / per-desktop submenu / current desktop only.
- **Dependencies:** Qt UI + `switch.cpp`.
- **Integration role:** Controls how window lists are exposed from containment actions.
- **Risks:** Mostly translated; stale revision (2014) may miss new terminology conventions.
- **Study notes:** Verify “desktop” term consistency with modern Plasma translation style.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel package text, mainly logout/splash/session UI.
- **Important symbols/config:** Countdown plurals for restart/shutdown/logout, firmware/boot-loader restart targets, update-and-restart actions.
- **Dependencies:** QML in look-and-feel package (`contents/logout/Logout.qml`, `contents/splash/Splash.qml`).
- **Integration role:** Critical power/session confirmation UX text outside applet context.
- **Risks:** Many new safety/state messages untranslated (other users logged in, firmware boot target) can cause misunderstanding.
- **Study notes:** High-priority translation area due to destructive actions and pre-shutdown warnings.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_runner_baloosearch.po`
- **Purpose:** Localization for Baloo file-search KRunner plugin.
- **Important symbols/config:** Category nouns (`Audio`, `Images`, `Documents`, etc.), action “Open Containing Folder”, runner name “File Search”.
- **Dependencies:** `baloosearchrunner.cpp` and Baloo indexing backend.
- **Integration role:** Supplies typed-result labels in KRunner search UI.
- **Risks:** Placeholder translator metadata still present; several categories fuzzy/untranslated.
- **Study notes:** Category nouns should be plural-sensitive and consistent with file manager taxonomy.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for bookmarks KRunner plugin.
- **Important symbols/config:** Trigger keyword `bookmarks`; description and list-all behavior.
- **Dependencies:** `bookmarksrunner.cpp` with browser bookmark providers.
- **Integration role:** Enables bookmark discovery/search from KRunner.
- **Risks:** Old revision (2010); wording may be outdated but core coverage exists.
- **Study notes:** Confirm trigger keywords remain suitable for modern KRunner command discovery.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator KRunner plugin.
- **Important symbols/config:** Description includes supported operators (`+, -, /, *, !, ^`), action “Copy to Clipboard”, approximation marker.
- **Dependencies:** `calculatorrunner.cpp` math parser/evaluator.
- **Integration role:** User guidance and result actions in quick calculations.
- **Risks:** Fuzzy description updated for factorial operator; potential mismatch if translation not refreshed.
- **Study notes:** Validate terminology for “common math function” prompt and approximation label brevity.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination KRunner plugin.
- **Important symbols/config:** Actions for `SIGTERM`/`SIGKILL`, trigger word config, sorting preferences in UI.
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Integration role:** Exposes process-kill operations through KRunner and config dialog.
- **Risks:** High-impact command domain; untranslated “Process ID” and old language might reduce clarity during destructive actions.
- **Study notes:** Ensure command/action strings clearly distinguish graceful vs forceful termination.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_runner_locations.po`
- **Purpose:** Localization for location/path/URL KRunner plugin.
- **Important symbols/config:** Actions “Open”, “Launch with…”, “Go to…”, “Send email to…”.
- **Dependencies:** `locationrunner.cpp` path/URL matching logic.
- **Integration role:** Bridges local files, network paths, and web/mail targets in one runner.
- **Risks:** Mostly translated; check grammatical inflection macros (`|/|`) remain compatible with current localization tooling.
- **Study notes:** Useful exemplar of advanced Serbian grammar handling in PO entries.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_runner_placesrunner.po`
- **Purpose:** Localization for KRunner “places” plugin (file manager locations).
- **Important symbols/config:** Keyword `places`; list-all and query-match descriptions.
- **Dependencies:** `placesrunner.cpp` and file-manager place model.
- **Integration role:** Quick access to bookmarked/special filesystem locations.
- **Risks:** Very old revision (2009) but small stable scope.
- **Study notes:** Check whether keyword aliases should be expanded for discoverability.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents KRunner plugin.
- **Important symbols/config:** “Open Containing Folder” action and query description.
- **Dependencies:** `recentdocuments.cpp` history source.
- **Integration role:** Enables quick reopening of recent files from launcher search.
- **Risks:** Narrow coverage; any untranslated additions would be immediately visible.
- **Study notes:** Verify consistency with same action label used across multiple modules.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_runner_services.po`
- **Purpose:** Localization for application/services KRunner plugin.
- **Important symbols/config:** Search-result format `%1 - %2` for jump-list actions; app/description matcher text.
- **Dependencies:** `servicerunner.cpp` desktop service metadata.
- **Integration role:** Main app-launch and action discovery path in KRunner.
- **Risks:** Limited active strings in snippet; possible hidden untranslated strings outside shown block.
- **Study notes:** Confirm punctuation style in `%1 - %2` matches locale conventions.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_runner_sessions.po`
- **Purpose:** Localization for session-control KRunner plugin (logout/shutdown/restart/lock/save/switch user).
- **Important symbols/config:** Semicolon-separated trigger keywords in `msgctxt`, command labels, and descriptions.
- **Dependencies:** `sessionrunner.cpp`, session manager/system power interfaces.
- **Integration role:** Natural-language command interface for session/power actions.
- **Risks:** Keyword strings are behavior-critical; fuzzy/outdated translations can break discoverability.
- **Study notes:** Treat keyword entries as command aliases, not prose; validate no whitespace errors in semicolon lists.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_runner_shell.po`
- **Purpose:** Localization for shell-command KRunner runner.
- **Important symbols/config:** Action “Run in Terminal Window”, command-match description, “Run %1”.
- **Dependencies:** `shellrunner.cpp`, shell command execution path.
- **Integration role:** Allows direct command launch from KRunner.
- **Risks:** Command execution context is sensitive; wording should clearly indicate terminal vs direct run behavior.
- **Study notes:** Check consistency with terminal-related strings in containment context menu.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web-shortcuts runner (search engines and bang syntax).
- **Important symbols/config:** Core pattern “Search %1 for %2”, support for DuckDuckGo bang syntax, private/incognito window actions.
- **Dependencies:** `webshortcutrunner.cpp`, KDE web shortcuts provider.
- **Integration role:** Fast web queries from KRunner with provider-specific routing.
- **Risks:** New privacy-mode strings untranslated; could hide functionality.
- **Study notes:** Confirm terminology for private/incognito maps cleanly across browsers/locales.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Minimal strings: color label and color-picker dialog title.
- **Dependencies:** QML config for wallpaper plugin.
- **Integration role:** Supplies UI text for choosing desktop background color.
- **Risks:** Low complexity; stable.
- **Study notes:** Use as baseline reference for wallpaper-related terminology (“background color”).

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Localization for image/slideshow wallpaper plugin and CLI/helper tools.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching policies, slideshow ordering/timing, folder/image management, CLI messages in `plasma-apply-wallpaperimage.cpp`.
- **Dependencies:** QML UI components, backend C++ (`imagebackend.cpp`), wallpaper file item action plugin.
- **Integration role:** Full user-facing text for setting/managing wallpaper assets and automation.
- **Risks:** Many untranslated modern features (dynamic variants, error diagnostics, action menus); can impair configuration and troubleshooting.
- **Study notes:** Split translation work into: config UI, slideshow controls, CLI/error outputs, file-manager context actions.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasmashell.po`
- **Purpose:** Core Plasma Shell localization (desktop/panel shell, OSD, startup errors, edit mode, shortcuts).
- **Important symbols/config:** Version/preview banner labels, OpenGL failure message, OSD state strings (audio/wifi/bluetooth/power profile), panel configuration toggles, command-line option descriptions.
- **Dependencies:** Multiple C++ shell components (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.) plus QML OSD.
- **Integration role:** Foundational shell UX and diagnostics text across session runtime.
- **Risks:** High-impact module with many untranslated new strings; outdated hardcoded “Plasma 6.0” preview labels in translation may desync from runtime formatting intent.
- **Study notes:** Prioritize startup failure and configuration-action strings; verify `%1/%2` placeholder semantics in version banners.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/plasmashellprivateplugin.po`
- **Purpose:** Localization for internal shell private plugin components (calendar helpers, widget explorer, timezone selector, session/private settings messages).
- **Important symbols/config:** Widget compatibility warnings, category names, “Get New Widgets”/install flows, timezone selector labels, calendar view navigation labels.
- **Dependencies:** Mixed C++ and QML submodules (`calendar/*`, `shellprivate/*`, `timezoneselector/*`, `sessionsprivate/*`).
- **Integration role:** Supports secondary but broad shell UI surfaces (widget explorer, calendar internals, timezone picker).
- **Risks:** Extensive untranslated content with many UX-critical labels; placeholder translator metadata still unset.
- **Study notes:** Triage by user frequency: widget explorer and timezone selector first, then calendar internals.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavian/soliduiserver.po`
- **Purpose:** Localization for Solid UI server device-password prompt.
- **Important symbols/config:** Single sensitive prompt string requiring password for `%1`.
- **Dependencies:** `soliduiserver.cpp`, Solid hardware/access stack.
- **Integration role:** Authentication prompt text for protected devices.
- **Risks:** Small file but high clarity requirement; mistranslation impacts security UX.
- **Study notes:** Keep wording explicit and imperative; placeholder `%1` likely device label/path.

