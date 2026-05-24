# Research: sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.mediacontroller.po

Source group: `group-013025-4c2cd64d0b78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.digitalclock.po`
- Purpose: Serbian (ijekavian latin) localization for Digital Clock plasmoid UI (calendar/events, time zones, tooltip, formatting, clipboard actions).
- Important symbols/configuration: `Plural-Forms` with 4 forms; many `msgctxt`-qualified entries (`@action:button`, `@label:listbox`, tooltip contexts); many `#, fuzzy` and many empty `msgstr`.
- Dependencies: QML/C++ source references (`CalendarView.qml`, `configAppearance.qml`, `configTimeZones.qml`, `main.qml`, `plugin/*.cpp`, `Tooltip.qml`), KDE i18n tooling.
- Integration role: Supplies runtime strings across clock popup, settings pages, and timezone switching behavior text.
- Risks: High translation staleness (`PO-Revision-Date: 2016` vs POT 2026); untranslated/fuzzy strings can degrade UX consistency and plural correctness in Serbian.
- Study notes: Prioritize new timezone/settings/tooltip strings and pluralized offset messages; review obsolete huge timezone-city block (`#~`) only if resurrected upstream.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.icon.po`
- Purpose: Localization for Icon plasmoid (file/folder interaction and properties).
- Important symbols/configuration: Error strings for folder/desktop-file creation/copy; actions like “Open Containing Folder”, “Properties”.
- Dependencies: `iconapplet.cpp`, `qml/main.qml`.
- Integration role: User-visible feedback for icon widget setup failures and context actions.
- Risks: Old translation revision (2017) vs newer POT may miss newer strings.
- Study notes: Validate filesystem error phrasing quality; ensure consistency with other “Open Containing Folder” translations.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.lock_logout.po`
- Purpose: Localization for lock/logout plasmoid action list and descriptions.
- Important symbols/configuration: Action names in `data.js` (Lock, Switch user, Shut down, Restart, Log out, Sleep, Hibernate); one config label in `ConfigGeneral.qml`.
- Dependencies: QML + JS action metadata.
- Integration role: Drives labels/tooltips for session/power quick actions.
- Risks: Several empty/fuzzy strings in core power/session actions.
- Study notes: Confirm terminology consistency with session runner and look-and-feel logout screen.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.mediacontroller.po`
- Purpose: Localization for media controller widget (playback controls, tooltips, speed, shuffle/repeat, player selection).
- Important symbols/configuration: Context-heavy entries (`Play/Pause/Next/Previous`, rate `%1x`, menu label `%1 (Normal)`); tooltip multiline messages.
- Dependencies: `main.qml`, `ExpandedRepresentation.qml`, `AlbumArtStackView.qml`.
- Integration role: Text layer for both compact and expanded player controls.
- Risks: Missing translations for newer features (playback rate, shuffle/repeat labels).
- Study notes: Review action verbs and media-state phrasing; preserve concise imperative style.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.notifications.po`
- Purpose: Localization for notifications applet and job-progress UI.
- Important symbols/configuration: Many pluralized progress/time strings (`%1 min ago`, `%1 s remaining`, `%3 of %2 files`), DND presets, global shortcut OSD strings.
- Dependencies: Numerous QML components (`JobDetails`, `FullRepresentation`, `HeadingButtons`) plus C++ (`filemenu.cpp`, `globalshortcuts.cpp`).
- Integration role: Core wording for notifications center, inline replies, transfer jobs, DND mode and history controls.
- Risks: Large untranslated/fuzzy surface; high chance of mixed-language UI in primary shell component.
- Study notes: Audit all plural forms and reordered placeholders (`%2 of %1` etc.); prioritize actionable buttons and DND status lines.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.systemtray.po`
- Purpose: Localization for System Tray widget and configuration.
- Important symbols/configuration: Visibility policies (“Show when relevant/always/popup/never”), panel icon size/spacing/direction, warning usage tips for disabling tray entries.
- Dependencies: `qml/ConfigGeneral.qml`, `ExpandedRepresentation.qml`, `ExpanderArrow.qml`, etc.
- Integration role: Governs discoverability and safety messaging for tray behavior customization.
- Risks: Many empty/fuzzy strings in safety warnings and modern config labels.
- Study notes: Keep warning tone precise; verify directional labels match panel orientation logic.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_containmentactions_applauncher.po`
- Purpose: Localization for containment action plugin that launches apps from desktop/panel actions.
- Important symbols/configuration: `config.ui` option “Show applications by name”; plugin config dialog title.
- Dependencies: Qt Widgets UI + `launch.cpp`.
- Integration role: Affects context-triggered launcher menu behavior.
- Risks: Very small file but contains untranslated user-facing option.
- Study notes: Confirm whether “applications by name” maps to sorting/grouping semantics upstream.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_containmentactions_contextmenu.po`
- Purpose: Localization for desktop contextual menu actions.
- Important symbols/configuration: Actions for KRunner, terminal, lock/logout screen, display configuration; plugin config labels and special placeholders (`[Other Actions]`, `[Separator]`).
- Dependencies: `menu.cpp`.
- Integration role: Text for right-click desktop menu assembly and plugin configuration.
- Risks: Core actions still untranslated/fuzzy (e.g., Show Logout Screen).
- Study notes: Maintain capitalization/style consistency with other Plasma menus.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_containmentactions_switchwindow.po`
- Purpose: Localization for window-switch containment action plugin.
- Important symbols/configuration: `config.ui` radio options for listing windows by desktop scope; labels “Windows”, “All Desktops”.
- Dependencies: Qt UI + `switch.cpp`.
- Integration role: Describes how desktop context action exposes task switching.
- Risks: Older translation revision; potential mismatch with modern virtual desktop wording.
- Study notes: Re-check terminology for “desktop” vs “workspace” conventions in Plasma 6.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_lookandfeel_org.kde.lookandfeel.po`
- Purpose: Localization for look-and-feel package strings, mainly logout/restart/shutdown dialog and splash.
- Important symbols/configuration: Countdown plurals; update-aware shutdown/restart actions; firmware/boot-loader messages; action labels with accelerators (`&Restart`, `&Shut Down`).
- Dependencies: `contents/logout/Logout.qml`, `contents/splash/Splash.qml`.
- Integration role: Critical session-end UX text, including safety warnings about other logged-in users.
- Risks: Many new strings empty; incorrect accelerators/plurals can affect usability.
- Study notes: Validate all countdown forms and update-install variants first.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_runner_baloosearch.po`
- Purpose: Localization for KRunner file search (Baloo) runner.
- Important symbols/configuration: Category labels (“Audio”, “Images”, “Files”, etc.), action “Open Containing Folder”, runner name “File Search”.
- Dependencies: `baloosearchrunner.cpp`, Baloo indexing backend via runner logic.
- Integration role: User-facing taxonomy and actions in KRunner results.
- Risks: Placeholder translator metadata still default; some category strings fuzzy/untranslated.
- Study notes: Ensure plural-noun guidance respected for category labels.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_runner_bookmarksrunner.po`
- Purpose: Localization for bookmarks runner.
- Important symbols/configuration: Query help text and keyword trigger `bookmarks`.
- Dependencies: `bookmarksrunner.cpp`; browser bookmark providers.
- Integration role: KRunner discoverability/help and listing mode.
- Risks: Very old translation (2010); phrasing quality may be dated.
- Study notes: Revisit grammar in descriptive strings (“matching :q:” sentence quality).

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_runner_calculatorrunner.po`
- Purpose: Localization for calculator runner and clipboard action.
- Important symbols/configuration: Math-symbol description now includes `!`; approximation label; prompt “Enter a common math function”.
- Dependencies: `calculatorrunner.cpp`.
- Integration role: KRunner inline computation UX.
- Risks: Newer help text changed while translation is fuzzy/older.
- Study notes: Confirm mathematical terminology and punctuation for symbol lists.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_runner_kill.po`
- Purpose: Localization for process termination runner and its config UI.
- Important symbols/configuration: Actions “Send SIGTERM/SIGKILL”; trigger word `kill`; sort options (`CPU usage`, inverted, none); config labels.
- Dependencies: `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- Integration role: Exposes process-kill workflows in KRunner and settings.
- Risks: Safety-critical wording (“Terminate”) should be unambiguous; one tooltip already indicates uncertain effect.
- Study notes: Keep imperative verbs clear and consistent with system monitor semantics.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_runner_locations.po`
- Purpose: Localization for location/path runner (files, network locations, URLs, emails).
- Important symbols/configuration: Actions “Open %1”, “Launch with %1”, “Go to %1”, “Send email to %1”.
- Dependencies: `locationrunner.cpp`.
- Integration role: Generic URI/path interpretation in KRunner.
- Risks: Contains complex Serbian grammar inflection markers in translations (`|/|` forms), which are easy to break.
- Study notes: Preserve placeholder grammar macros exactly.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_runner_placesrunner.po`
- Purpose: Localization for file-manager “Places” runner.
- Important symbols/configuration: Trigger keyword `places`; list/find descriptions.
- Dependencies: `placesrunner.cpp`, places model from file manager stack.
- Integration role: Fast access to bookmarked/system locations via KRunner.
- Risks: Old translation vintage; terminology may diverge from current Dolphin/Plasma wording.
- Study notes: Check “mjesta” consistency with other locale files.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_runner_recentdocuments.po`
- Purpose: Localization for recent documents runner.
- Important symbols/configuration: Description query string and “Open Containing Folder”.
- Dependencies: `recentdocuments.cpp`, recent-documents source.
- Integration role: KRunner surface for recently used docs.
- Risks: Minimal file but still subject to stale wording.
- Study notes: Align “recently used” phrase with notifications/history vocabulary.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_runner_services.po`
- Purpose: Localization for application/service runner.
- Important symbols/configuration: Jump-list result formatter `%1 - %2`; app search description.
- Dependencies: `servicerunner.cpp`, desktop services metadata.
- Integration role: Main app-launch search messaging in KRunner.
- Risks: Very small coverage; newer strings may live in other catalogs, causing split translation quality.
- Study notes: Validate punctuation choice for `%1 - %2` style against locale norms.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_runner_sessions.po`
- Purpose: Localization for session-management runner commands.
- Important symbols/configuration: Semicolon-separated trigger keywords (`logout;log out`, `shutdown;poweroff`, `restart;reboot`, etc.); action labels (Log Out, Shut Down, Restart, Lock, Save Session, Switch User).
- Dependencies: `sessionrunner.cpp`.
- Integration role: Natural-language command interface for power/session control in KRunner.
- Risks: Keyword translation/fuzziness can break discoverability; action strings partly untranslated.
- Study notes: Preserve delimiter rules (“split by semicolons without whitespace”) exactly.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_runner_shell.po`
- Purpose: Localization for shell command runner.
- Important symbols/configuration: “Run in Terminal Window”, search description, run action template `Run %1`.
- Dependencies: `shellrunner.cpp`.
- Integration role: Command execution path in KRunner.
- Risks: Like locations runner, has grammar macro in translation for `%1`; fragile if edited casually.
- Study notes: Keep shell terminology consistent with Konsole/terminal translations.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_runner_webshortcuts.po`
- Purpose: Localization for web shortcuts runner (search engine shortcuts / bangs).
- Important symbols/configuration: Template `Search %1 for %2`; support text for DuckDuckGo bang syntax; private/incognito search actions.
- Dependencies: `webshortcutrunner.cpp`, web shortcut providers.
- Integration role: Converts prefixed queries into browser searches.
- Risks: New privacy-window strings untranslated; could reduce feature discoverability.
- Study notes: Keep `%1/%2` semantics clear (engine vs query).

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_wallpaper_org.kde.color.po`
- Purpose: Localization for solid-color wallpaper plugin config.
- Important symbols/configuration: “Color:” and color picker dialog title.
- Dependencies: `contents/ui/config.qml`.
- Integration role: Minimal settings UI for color wallpaper backend.
- Risks: Low complexity; mostly stable.
- Study notes: Ensure title matches style used in image wallpaper dialogs.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_wallpaper_org.kde.image.po`
- Purpose: Localization for image/slideshow wallpaper plugin, CLI helper, and file-item action plugin.
- Important symbols/configuration: Positioning modes; dynamic wallpaper switch modes; slideshow order/interval/folders; action labels (“Add…”, “Get New…”, “Set as Wallpaper” Desktop/Lockscreen/Both); CLI diagnostics in `plasma-apply-wallpaperimage.cpp`.
- Dependencies: Multiple QML components, `plugin/imagebackend.cpp`, `plasma-apply-wallpaperimage.cpp`, file-item action plugin.
- Integration role: Full wallpaper management UX and command-line wallpaper setting feedback.
- Risks: Large set with many untranslated/fuzzy entries; includes error handling text users rely on when wallpaper setting fails.
- Study notes: Prioritize operational/error messages and new dynamic-wallpaper settings; verify plural forms for hour/minute/second intervals.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasmashell.po`
- Purpose: Core Plasma Shell localization (desktop/panel actions, startup errors, OSD labels, preview banners, power profile notifications).
- Important symbols/configuration: Version banner labels, bug-report actions, edit-mode toggles, startup failure OpenGL/software fallback message, OSD status strings (audio/mic/wifi/bluetooth/touchpad/power profile), panel warnings.
- Dependencies: Major C++ shell sources (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `shellcorona.cpp`, `panelview.cpp`, etc.) and QML OSD.
- Integration role: Central shell UX text across desktop lifecycle and system feedback.
- Risks: POT is 2026 while PO revision is 2016; many newer strings empty/fuzzy in high-visibility areas.
- Study notes: Highest-priority catalog for end-user consistency; audit all OSD “keep short” strings and bug-report/banner actions.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasmashellprivateplugin.po`
- Purpose: Localization for plasmashell private plugin components (calendar, battery naming, widget explorer, timezone selector, session private settings).
- Important symbols/configuration: Calendar section titles (“Holidays/Events/Todo”), widget compatibility warnings across Plasma versions, widget categories/filters, timezone selector labels/actions, session lock settings metadata.
- Dependencies: Mixed C++, QML, and KConfig (`kscreenlockersettings.kcfg`).
- Integration role: Provides shared/private shell UI strings reused by multiple shell features.
- Risks: Many placeholder translator entries and many untranslated strings; compatibility warning text is long and user-critical.
- Study notes: Focus on widget explorer/filter labels and compatibility warnings first; ensure timezone-selector wording clarity.

## FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/soliduiserver.po`
- Purpose: Localization for Solid UI server password prompt for device/resource access.
- Important symbols/configuration: Single prompt template with `%1` device/resource name.
- Dependencies: `soliduiserver.cpp`, Solid hardware/access stack.
- Integration role: Authentication prompt text during device mount/access flows.
- Risks: Small surface but security-adjacent messaging; must remain clear.
- Study notes: Verify wording distinguishes “requires password” vs generic failure.

