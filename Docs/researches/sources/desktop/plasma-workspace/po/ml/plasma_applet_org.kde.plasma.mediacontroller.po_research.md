# Research: sources/desktop/plasma-workspace/po/ml/plasma_applet_org.kde.plasma.mediacontroller.po

Source group: `group-012902-2e125556b4e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ml/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Malayalam localization for the Digital Clock applet (clock face, tooltip, calendar popup, time-zone management, and appearance settings).
- **Important symbols/config:** `Plural-Forms: nplurals=2; plural=(n != 1);`; many context-heavy entries (`msgctxt` for buttons/tooltips/listbox labels); references span `CalendarView.qml`, `configAppearance.qml`, `configTimeZones.qml`, `main.qml`, and plugin C++ files.
- **Dependencies/integration:** Feeds UI text for QML and plugin backends (`plugin/timezonemodel.cpp`, `plugin/clipboardmenu.cpp`) used by Plasma’s clock widget.
- **Risks:** High untranslated/fuzzy count (`msgstr ""`, `#, fuzzy`) in newer UI (time-zone switching, typography options, missing-timezone warnings, offset strings), which will cause mixed Malayalam/English UX.
- **Study notes:** Obsolete `#~` block is very large (legacy timezone city/catalog strings), useful for historical term consistency but not active at runtime.

### `sources/desktop/plasma-workspace/po/ml/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for the Icon applet (desktop-file copy/setup errors, properties dialog, open containing folder).
- **Important symbols/config:** Key strings come from `iconapplet.cpp` and `qml/main.qml`.
- **Dependencies/integration:** Tied to icon widget file operations and context actions in Plasma panel/desktop.
- **Risks:** POT is newer than PO revision; likely partial drift if new strings were added after 2020.

### `sources/desktop/plasma-workspace/po/ml/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout applet actions (lock, switch user, shutdown/restart/logout, sleep/hibernate).
- **Important symbols/config:** Action labels/descriptions live in `data.js`; config text in `config.qml`/`ConfigGeneral.qml`.
- **Dependencies/integration:** Connected to session/power control surfaces in Plasma.
- **Risks:** Some untranslated/fuzzy entries (e.g., `Unavailable`, `Log out`, tooltip text), so action menu may appear inconsistent.

### `sources/desktop/plasma-workspace/po/ml/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media controller widget (playback controls, playback rate, player selection, tooltips).
- **Important symbols/config:** Strings in `ExpandedRepresentation.qml`, `AlbumArtStackView.qml`, `main.qml`; includes context/plural-sensitive tooltip text.
- **Dependencies/integration:** Bound to MPRIS-style playback UI in Plasma widget.
- **Risks:** Untranslated/fuzzy lines around new playback-rate and tooltip variants may degrade polish.

### `sources/desktop/plasma-workspace/po/ml/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Malayalam strings for notification center, job progress UI, DND controls, and notification history.
- **Important symbols/config:** Heavy use of context/plural forms in `components/*.qml`, `main.qml`, and helper C++ files (`filemenu.cpp`, `globalshortcuts.cpp`).
- **Dependencies/integration:** Integrates with notification daemon, file transfer job reporting, and global shortcuts.
- **Risks:** Placeholder-evolution risk (`%3 of %2 file` style updates), plus untranslated/fuzzy entries (`Speed`, `Average Speed`, `View`, some DND text) can cause mixed-language and formatting errors if placeholders are mishandled.

### `sources/desktop/plasma-workspace/po/ml/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for System Tray behavior/configuration, hidden items popup, icon sizing/spacing/direction.
- **Important symbols/config:** Major text in `qml/ConfigGeneral.qml`, `ExpandedRepresentation.qml`, `ExpanderArrow.qml`.
- **Dependencies/integration:** Drives tray entry visibility logic and user warnings (clipboard/notifications disable caveats).
- **Risks:** Several critical new warnings/options are untranslated; these are high-impact because they explain potentially unsafe settings.

### `sources/desktop/plasma-workspace/po/ml/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin that launches apps.
- **Important symbols/config:** `config.ui` option “Show applications by name”; plugin config title in `launch.cpp`.
- **Dependencies/integration:** Used in desktop/panel mouse-action plugin configuration.
- **Risks:** Small file, low risk; mostly stable terminology.

### `sources/desktop/plasma-workspace/po/ml/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop context menu containment actions.
- **Important symbols/config:** Menu actions in `menu.cpp` (KRunner, terminal, lock/logout screen, display config, separators).
- **Dependencies/integration:** Directly affects right-click desktop context menu composition.
- **Risks:** Some untranslated/fuzzy entries may expose English in core context menu actions.

### `sources/desktop/plasma-workspace/po/ml/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for “switch window” containment action plugin.
- **Important symbols/config:** `config.ui` radio modes for window listing scope; labels in `switch.cpp`.
- **Dependencies/integration:** Desktop action plugin for navigating windows across desktops.
- **Risks:** Low; strings are concise and mostly present.

### `sources/desktop/plasma-workspace/po/ml/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel package UI, especially logout/restart/shutdown countdown and splash text.
- **Important symbols/config:** Strong plural usage in `contents/logout/Logout.qml`; many action button labels with accelerators (`&Restart`, `&Log Out`).
- **Dependencies/integration:** Used by session-end screens and splash components.
- **Risks:** Several new update-related messages are untranslated; accelerator consistency should be reviewed to avoid key conflicts.

### `sources/desktop/plasma-workspace/po/ml/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream runner (suggesting non-installed components).
- **Important symbols/config:** Query template description and action text `Get %1…`.
- **Dependencies/integration:** Depends on AppStream-backed discovery in KRunner.
- **Risks:** Minimal; small surface area.

### `sources/desktop/plasma-workspace/po/ml/plasma_runner_baloosearch.po`
- **Purpose:** Localization for Baloo file search runner categories and actions.
- **Important symbols/config:** Category labels (`Audio`, `Images`, `Documents`, etc.) and “Open Containing Folder”.
- **Dependencies/integration:** Tied to Baloo indexing and KRunner result classification.
- **Risks:** Translator metadata placeholders (`Your names`, `Your emails`) remain generic; several category terms are fuzzy/untranslated.

### `sources/desktop/plasma-workspace/po/ml/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for bookmark search/list runner.
- **Important symbols/config:** Trigger and description strings for listing browser bookmarks.
- **Dependencies/integration:** KRunner integration with browser/Konqueror bookmark sources.
- **Risks:** Low; mostly straightforward.

### `sources/desktop/plasma-workspace/po/ml/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner (expression evaluation and clipboard action).
- **Important symbols/config:** Expression help text, “Approximation” label, “Copy to Clipboard”.
- **Dependencies/integration:** KRunner math parser/formatter.
- **Risks:** One newer helper string appears untranslated; mathematical symbol explanations should stay exact.

### `sources/desktop/plasma-workspace/po/ml/plasma_runner_kill.po`
- **Purpose:** Localization for process termination runner and its config UI.
- **Important symbols/config:** Actions (`Send SIGTERM`, `Send SIGKILL`), trigger keyword `kill`, sorting options (`CPU usage`, inverted, none), config UI labels.
- **Dependencies/integration:** KRunner process list/termination integration.
- **Risks:** Safety-sensitive domain; wording clarity matters to avoid accidental hard-kill misuse.

### `sources/desktop/plasma-workspace/po/ml/plasma_runner_locations.po`
- **Purpose:** Localization for location/path runner (local files, network paths, URLs, email targets).
- **Important symbols/config:** Action templates `Open %1`, `Go to %1`, `Send email to %1`.
- **Dependencies/integration:** KRunner URI detection/dispatch.
- **Risks:** Low; action verbs should remain unambiguous.

### `sources/desktop/plasma-workspace/po/ml/plasma_runner_placesrunner.po`
- **Purpose:** Localization for “places” runner (file-manager locations).
- **Important symbols/config:** Keyword `places`; list/find descriptions.
- **Dependencies/integration:** Pulls from file manager places model.
- **Risks:** Low.

### `sources/desktop/plasma-workspace/po/ml/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents runner.
- **Important symbols/config:** Query description and “Open Containing Folder”.
- **Dependencies/integration:** KRunner + recent documents history source.
- **Risks:** Low.

### `sources/desktop/plasma-workspace/po/ml/plasma_runner_services.po`
- **Purpose:** Localization for service/application runner and jump-list style actions.
- **Important symbols/config:** Composite label `%1 - %2`; app search description.
- **Dependencies/integration:** KService/App launcher metadata in KRunner.
- **Risks:** Low-to-medium if `%1/%2` ordering is changed incorrectly.

### `sources/desktop/plasma-workspace/po/ml/plasma_runner_sessions.po`
- **Purpose:** Localization for session-control runner (logout, shutdown, restart, lock, save session, switch user).
- **Important symbols/config:** Keyword token strings with semicolon format (must preserve parser-friendly structure), plus command titles.
- **Dependencies/integration:** KRunner command runner for session management.
- **Risks:** Fuzzy status on keyword lines is important; malformed keyword translations can break discoverability.

### `sources/desktop/plasma-workspace/po/ml/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** “Run in Terminal Window”, command matching description, `Run %1`.
- **Dependencies/integration:** KRunner shell execution path.
- **Risks:** Low; command-related wording should remain concise and action-oriented.

### `sources/desktop/plasma-workspace/po/ml/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcut runner (including DuckDuckGo bang support and private/incognito search).
- **Important symbols/config:** Template `Search %1 for %2`; description for `:q:` query handling.
- **Dependencies/integration:** KRunner + browser/web shortcut providers.
- **Risks:** New “DuckDuckGo bang syntax” string untranslated; could reduce feature discoverability.

### `sources/desktop/plasma-workspace/po/ml/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Minimal config labels (`Color:`, color picker dialog title).
- **Dependencies/integration:** Wallpaper plugin settings page.
- **Risks:** Very low.

### `sources/desktop/plasma-workspace/po/ml/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization surface for image/slideshow wallpaper plugin and related CLI/helper tools.
- **Important symbols/config:** QML config (positioning, dynamic wallpaper switching, add/get/select controls), slideshow timing/order, CLI tool messages in `plasma-apply-wallpaperimage.cpp`, context menu plugin actions.
- **Dependencies/integration:** Integrates with wallpaper backend, KPackage assets, file dialogs, slideshow manager, file-item action plugin.
- **Risks:** Many newer strings are fuzzy/untranslated (dynamic wallpaper modes, “Media Files”, set-as-wallpaper menu variants, fill mode validation); placeholder/path error strings require exact formatting.
- **Study notes:** Contains both desktop and lockscreen wallpaper action labels, indicating cross-component integration beyond desktop background only.

### `sources/desktop/plasma-workspace/po/ml/plasmashell.po`
- **Purpose:** Core Plasma Shell localization (startup/error dialogs, OSD messages, panel/desktop actions, preview banner, edit mode, CLI options).
- **Important symbols/config:** Extensive contexts from `desktopview.cpp`, `osd.cpp`, `shellcorona.cpp`, `panelview.cpp`, `main.cpp`; includes many state labels and user-facing diagnostics.
- **Dependencies/integration:** Central text layer for shell runtime behavior and global UX.
- **Risks:** High impact: untranslated/fuzzy lines in preview banner, bug-report flow, power profile OSD, panel warnings can make core shell partially English and reduce clarity in troubleshooting flows.
- **Study notes:** Presence of explicit pre-release version banners and hide-permanently warning suggests active upstream evolution; translation lag is expected.

### `sources/desktop/plasma-workspace/po/ml/plasmashellprivateplugin.po`
- **Purpose:** Localization for internal shell private plugin pieces (battery naming, calendar sections, widget explorer categories, timezone selector, session model, compatibility warnings).
- **Important symbols/config:** Strings across C++ and QML modules (`batterycontrol`, `calendar/qml`, `widgetexplorer.cpp`, `timezoneselector/TimezoneSelector.qml`, `kscreenlockersettings.kcfg`).
- **Dependencies/integration:** Supports shared/private UI components consumed by shell/applets (calendar, widget explorer, timezone picker).
- **Risks:** Large untranslated surface (categories, calendar nav, compatibility warnings, timezone selector labels) can heavily impact discoverability and accessibility.
- **Study notes:** Includes critical compatibility diagnostics for widget Plasma-version mismatch; these should be prioritized for accurate technical translation.

### `sources/desktop/plasma-workspace/po/ml/soliduiserver.po`
- **Purpose:** Localization for Solid UI server device password prompt.
- **Important symbols/config:** Single active string requesting password for `%1`.
- **Dependencies/integration:** Hardware/storage access prompt path in Solid stack.
- **Risks:** Low; short but security-relevant wording should remain clear and trustworthy.

