# Research: sources/desktop/plasma-workspace/po/sr/plasma_applet_org.kde.plasma.mediacontroller.po

Source group: `group-013019-2fb0e15f4407`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/sr/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Serbian localization for the Plasma Clipboard applet UI.
- **Important symbols/config:** Header has Serbian plural rules (`nplurals=4`), `X-Environment: kde`; key strings include `Clipboard Contents`, `Clear History`, `Configure Clipboard…`; many `#~` obsolete barcode/QR-related entries.
- **Dependencies/integration:** Bound to `qml/main.qml` msgids; consumed by KDE i18n/gettext pipeline at runtime.
- **Risks/study notes:** Old `PO-Revision-Date` (2015) vs recent POT date; several `fuzzy`/untranslated trends indicate stale locale coverage and possible UI inconsistency.

## `sources/desktop/plasma-workspace/po/sr/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable device notifications/actions.
- **Important symbols/config:** Actions from `checkaction.cpp`, `mountaction.cpp`, `mountandopenaction.cpp`; extensive error/status messaging in `messageinfo.cpp`; device state strings in QML (`Checking…`, `Repairing…`, `Don’t unplug yet…`).
- **Dependencies/integration:** Integrates C++ backend + QML frontend messaging for mount/eject/repair flows.
- **Risks/study notes:** Many empty `msgstr` and `fuzzy` entries; authorization/error text quality is critical because it drives user recovery behavior.

## `sources/desktop/plasma-workspace/po/sr/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Localization for Digital Clock applet, calendar popup, time zone UI, and appearance settings.
- **Important symbols/config:** Rich contexts in `configAppearance.qml`, `configCalendar.qml`, `configTimeZones.qml`; pluralized offset strings in `main.qml`; tooltip/no-timezone warnings; plugin strings (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Dependencies/integration:** Touches multiple QML config pages plus C++ plugin helpers; central to panel clock UX.
- **Risks/study notes:** Large untranslated surface and many fuzzy entries; has many placeholders (`%1`, `%2`) and context-specific labels, so incorrect translation can break clarity or formatting.

## `sources/desktop/plasma-workspace/po/sr/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for the Icon widget (launcher/file shortcut style applet).
- **Important symbols/config:** Error messages around folder creation and desktop-file copy (`iconapplet.cpp`), plus context actions (`Open Containing Folder`, `Properties`).
- **Dependencies/integration:** Coupled to C++ icon applet logic and small QML menu surface.
- **Risks/study notes:** Operational errors are user-facing and should remain precise; ensure `%1/%2` substitutions stay intact.

## `sources/desktop/plasma-workspace/po/sr/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout/power applet actions.
- **Important symbols/config:** `data.js` defines action catalog (`Lock`, `Switch user…`, `Shut down`, `Restart`, `Sleep`, `Hibernate`) and tooltips.
- **Dependencies/integration:** JS action metadata feeds applet UI and available session/power operations.
- **Risks/study notes:** Several core actions untranslated; high-visibility panel control should be fully localized to avoid misclick/confusion.

## `sources/desktop/plasma-workspace/po/sr/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for Media Controller applet.
- **Important symbols/config:** Playback controls (`Previous/Play/Pause/Next/Stop`), shuffle/repeat, playback rate labels/tooltips, player selection mode.
- **Dependencies/integration:** QML (`ExpandedRepresentation.qml`, `main.qml`) ties to media session backends (player state/metadata).
- **Risks/study notes:** Mixed translated/untranslated strings; tooltip multi-line strings with `%1/%2` need careful placeholder handling.

## `sources/desktop/plasma-workspace/po/sr/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for notifications center, job progress UI, reply actions, and Do Not Disturb controls.
- **Important symbols/config:** Many QML components (`JobDetails`, `SpeedChart`, `Summary`, `FullRepresentation`), menu actions (`Copy`, `Open`, `Properties`), global shortcut OSD text.
- **Dependencies/integration:** Combines notification backend, file/job metadata helpers (`fileinfo.cpp`, `filemenu.cpp`), and panel applet summary.
- **Risks/study notes:** Large number of new strings and plural forms; incorrect short-status text can degrade live progress readability.

## `sources/desktop/plasma-workspace/po/sr/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for System Tray UI and configuration.
- **Important symbols/config:** Entry visibility modes (`Show when relevant`, `Always show`, popup/disabled), icon sizing/spacing/direction options, risk warnings when disabling tray items.
- **Dependencies/integration:** QML config + expanded tray representation; interacts with hosted tray applets.
- **Risks/study notes:** Safety warnings are important; untranslated warnings reduce user understanding of side effects (clipboard/notifications disable behavior).

## `sources/desktop/plasma-workspace/po/sr/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin that opens app launcher.
- **Important symbols/config:** `config.ui` option `Show applications by name`; plugin config title in `launch.cpp`.
- **Dependencies/integration:** Used in desktop/panel mouse action assignment.
- **Risks/study notes:** Small file but untranslated checkbox affects settings discoverability.

## `sources/desktop/plasma-workspace/po/sr/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop context-menu containment action plugin.
- **Important symbols/config:** Actions include `Show KRunner`, `Open Terminal`, `Lock Screen`, `Show Logout Screen`, `Display Configuration`; special entries `[Other Actions]`, `[Separator]`.
- **Dependencies/integration:** Hooks into containment right-click menus and wallpaper action grouping.
- **Risks/study notes:** Core shell entrypoints should be consistently translated; fuzzy entries indicate drift.

## `sources/desktop/plasma-workspace/po/sr/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for containment action plugin that lists/switches windows.
- **Important symbols/config:** `config.ui` modes: flat list, submenu per desktop, current desktop only; runtime labels `Windows`, `All Desktops`.
- **Dependencies/integration:** Bridges containment action system with window/task listing.
- **Risks/study notes:** Configuration wording must stay precise to avoid ambiguity in multi-desktop behavior.

## `sources/desktop/plasma-workspace/po/sr/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel package texts, especially logout/restart/shutdown screens and splash.
- **Important symbols/config:** Countdown plural strings, update-install variants, boot/firmware entry notices, action buttons (`Restart`, `Shut Down`, `Log Out`, `Cancel`).
- **Dependencies/integration:** QML in `contents/logout/Logout.qml` and splash UI; tied to session manager flows.
- **Risks/study notes:** High-impact session actions; untranslated or fuzzy labels can create serious UX risk during shutdown/reboot decisions.

## `sources/desktop/plasma-workspace/po/sr/plasma_runner_baloosearch.po`
- **Purpose:** Localization for KRunner file-search runner.
- **Important symbols/config:** Runner title `File Search`; result categories (`Audio`, `Images`, `Videos`, `Documents`, etc.); action `Open Containing Folder`.
- **Dependencies/integration:** KRunner + Baloo index categories.
- **Risks/study notes:** Category strings should be plural-noun accurate as noted by context comments.

## `sources/desktop/plasma-workspace/po/sr/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for KRunner bookmarks runner.
- **Important symbols/config:** Descriptive text for matching/listing browser bookmarks; keyword `bookmarks`.
- **Dependencies/integration:** KRunner integration with browser/konqueror bookmark sources.
- **Risks/study notes:** Older translation but mostly complete; verify trigger phrasing still matches current runner behavior.

## `sources/desktop/plasma-workspace/po/sr/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner.
- **Important symbols/config:** Description of supported operators (`+, -, /, *, !, ^`), `Copy to Clipboard`, `Approximation`, prompt for common math function.
- **Dependencies/integration:** KRunner calculator backend and clipboard action.
- **Risks/study notes:** Operator list changed over time (`!` added); keep translated help text aligned with parser capabilities.

## `sources/desktop/plasma-workspace/po/sr/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination runner.
- **Important symbols/config:** Actions `Send SIGTERM`/`Send SIGKILL`; trigger `kill`; config UI for trigger word and sorting by CPU usage.
- **Dependencies/integration:** KRunner process query/control + config dialog.
- **Risks/study notes:** Security/intent clarity matters; wording should clearly distinguish graceful terminate vs force kill.

## `sources/desktop/plasma-workspace/po/sr/plasma_runner_locations.po`
- **Purpose:** Localization for location/path runner (files, network, URLs, email targets).
- **Important symbols/config:** Action strings `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`.
- **Dependencies/integration:** KRunner path detection + URL/email handling.
- **Risks/study notes:** Grammar-aware Serbian forms are present; preserve argument markers and inflection directives.

## `sources/desktop/plasma-workspace/po/sr/plasma_runner_placesrunner.po`
- **Purpose:** Localization for KRunner “places” runner (file manager locations).
- **Important symbols/config:** Keyword `places`; list/find descriptions for file-manager locations.
- **Dependencies/integration:** KRunner with Places model.
- **Risks/study notes:** Small stable file; ensure keyword translation still aligns with expected user query behavior.

## `sources/desktop/plasma-workspace/po/sr/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents runner.
- **Important symbols/config:** `Open Containing Folder`; search description for recently used documents.
- **Dependencies/integration:** KRunner + recent document history provider.
- **Risks/study notes:** Low surface area; message clarity around “recent” semantics is key.

## `sources/desktop/plasma-workspace/po/sr/plasma_runner_services.po`
- **Purpose:** Localization for application/services runner.
- **Important symbols/config:** Match description for app name/description; jump-list formatting `%1 - %2`.
- **Dependencies/integration:** KRunner service discovery and app actions.
- **Risks/study notes:** Deprecated strings suggest evolution of categories; validate current taxonomy terms.

## `sources/desktop/plasma-workspace/po/sr/plasma_runner_sessions.po`
- **Purpose:** Localization for session-management runner commands.
- **Important symbols/config:** Keyword lists (semicolon-separated) for logout/shutdown/restart/lock/save/switch; action labels (`Log Out`, `Shut Down`, `Restart`, etc.).
- **Dependencies/integration:** KRunner commands mapped to session manager/power actions.
- **Risks/study notes:** Trigger keywords are behavior-critical; mistranslation can break discoverability of commands.

## `sources/desktop/plasma-workspace/po/sr/plasma_runner_shell.po`
- **Purpose:** Localization for shell-command runner.
- **Important symbols/config:** `Run in Terminal Window`, command matching description, `Run %1`.
- **Dependencies/integration:** KRunner shell execution mode and terminal launch path.
- **Risks/study notes:** Action wording should clearly communicate command execution context.

## `sources/desktop/plasma-workspace/po/sr/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcuts runner.
- **Important symbols/config:** `Search %1 for %2`, DuckDuckGo bang syntax support, private/incognito window variants.
- **Dependencies/integration:** KRunner web-shortcut providers and browser launch modes.
- **Risks/study notes:** `%1/%2` order matters semantically; browser privacy-mode naming may vary by browser.

## `sources/desktop/plasma-workspace/po/sr/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin.
- **Important symbols/config:** `Color:` and dialog title `Select Background Color`.
- **Dependencies/integration:** Wallpaper config QML.
- **Risks/study notes:** Minimal file; low risk.

## `sources/desktop/plasma-workspace/po/sr/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Localization for image/slideshow wallpaper plugin and wallpaper CLI helper.
- **Important symbols/config:** Fill modes/positioning, dynamic wallpaper switching modes, slideshow ordering and intervals, folder/image management actions, CLI messages in `plasma-apply-wallpaperimage.cpp`, file-item action plugin strings.
- **Dependencies/integration:** QML config + C++ backend (`imagebackend.cpp`) + command-line tool + context-menu plugin.
- **Risks/study notes:** Very broad surface with many new untranslated strings; includes error-path text and placeholders, so translation quality affects both GUI and scripting workflows.

## `sources/desktop/plasma-workspace/po/sr/plasmashell.po`
- **Purpose:** Core Plasma Shell localization (desktop/panel actions, startup/errors, OSD, version/preview banner, global actions).
- **Important symbols/config:** `desktopview.cpp` version banners and bug-report actions, `main.cpp` startup flags/errors, `osd.cpp` short status labels, panel config toggles, shell actions (`Show Desktop`, launcher/activity controls).
- **Dependencies/integration:** Central shell C++/QML components and system OSD notifications.
- **Risks/study notes:** High-impact strings across shell lifecycle; many new untranslated labels and fuzzy legacy version strings warrant refresh.

## `sources/desktop/plasma-workspace/po/sr/plasmashellprivateplugin.po`
- **Purpose:** Localization for private shell plugin components (battery/calendar/session models/widget explorer/timezone selector).
- **Important symbols/config:** Calendar section headers, month navigation labels, widget compatibility warnings, widget categories/filters, install/download flows, timezone selector labels.
- **Dependencies/integration:** Mixed C++, QML, and KConfig entries (`kscreenlockersettings.kcfg`), shared by shell internals and widget explorer UI.
- **Risks/study notes:** Mixed legacy and current strings; compatibility warning texts are important for debugging unsupported widgets.

## `sources/desktop/plasma-workspace/po/sr/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt when accessing protected devices.
- **Important symbols/config:** Single prompt with `%1` device placeholder.
- **Dependencies/integration:** Solid device-access UX path.
- **Risks/study notes:** Security prompt clarity is essential; keep imperative text precise and unambiguous.

