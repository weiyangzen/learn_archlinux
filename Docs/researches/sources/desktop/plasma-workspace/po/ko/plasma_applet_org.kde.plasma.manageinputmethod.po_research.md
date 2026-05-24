# Research: sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012885-d05d2ea6faf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Korean localization for the Lock/Logout applet (lock, switch user, shutdown, restart, logout, sleep/hibernate).
- **Important symbols/config:** `Plural-Forms: nplurals=1; plural=0;`; strings mapped to `data.js`, `ConfigGeneral.qml`, `config.qml`; includes obsolete (`#~`) historical strings.
- **Dependencies:** Plasma applet QML/JS IDs and KDE i18n runtime lookup.
- **Integration role:** Supplies user-facing labels/tooltips in session/power actions UI.
- **Risks:** One untranslated/`fuzzy` historical entry; potential terminology drift across “Sleep/Suspend/Hibernate” wording.
- **Study notes:** Verify current source only uses non-obsolete keys; check consistency with other session-action catalogs.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Korean strings for virtual keyboard/input-method tray applet.
- **Important symbols/config:** Status strings in `qml/main.qml` (unavailable/disabled/visible/show modes).
- **Dependencies:** Virtual keyboard service state logic exposed to QML.
- **Integration role:** Localizes runtime state messages and configuration entry point.
- **Risks:** Active `fuzzy` entries for new “Show on non-mouse input / all input devices” strings; `PO-Revision-Date` (2023) is older than `POT` (2026), so likely stale coverage.
- **Study notes:** Prioritize unfuzzy review of new behavior labels; confirm style matches current KDE Korean terminology.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Korean localization for media controller applet (transport controls, playback rate, shuffle/repeat, tooltips).
- **Important symbols/config:** Strings tied to `ExpandedRepresentation.qml`, `main.qml`, `AlbumArtStackView.qml`.
- **Dependencies:** MPRIS/player state surfaced in QML.
- **Integration role:** Drives text in compact/expanded media controls and hover tooltips.
- **Risks:** Some English fragments preserved intentionally (“by %1”); ensure localization quality for mixed-format tooltip lines.
- **Study notes:** Validate line breaks and `%1/%2` placeholders in multiline tooltips.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Korean strings for notifications applet, job progress UI, DND mode, actions, shortcuts.
- **Important symbols/config:** Broad QML/C++ coverage (`components/*.qml`, `main.qml`, `filemenu.cpp`, `globalshortcuts.cpp`), pluralized time/progress/job counts.
- **Dependencies:** Notification daemon, jobs subsystem, global shortcut actions.
- **Integration role:** Central localization for notification center + file job controls.
- **Risks:** High-change surface; many short “keep short” OSD/timer strings can regress if untranslated widths/context mismatch.
- **Study notes:** Re-test plural/time units and context-sensitive verbs (“View”, “Open”, “Clear”) in compact UI states.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Korean localization for System Monitor plasmoid entry/config labels.
- **Important symbols/config:** `package/contents/config/config.qml`, `package/contents/ui/main.qml`.
- **Dependencies:** System monitor applet package metadata/QML.
- **Integration role:** Localizes applet title, sensor label format, “Open System Monitor”.
- **Risks:** `PO-Revision-Date` (2023) predates `POT` (2025), so new strings may be missing in future updates.
- **Study notes:** Check `%1: %2` sensor format remains natural in Korean for all sensor names.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Korean localization for System Tray applet and its configuration UI.
- **Important symbols/config:** Extensive `ConfigGeneral.qml` policy/visibility/category/direction/spacing strings; expanded representation actions.
- **Dependencies:** System tray model, per-item visibility policies, panel/touch mode logic.
- **Integration role:** Text for tray behavior settings and runtime popup navigation.
- **Risks:** One active empty translation (`"Quit %1"` has blank `msgstr`); warnings/disclaimers are long and sensitive.
- **Study notes:** Fix missing `Quit %1`; verify safety warning text wrapping and KUIT tags (`<application>`, `<nl/>`).

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_containmentactions_applauncher.po`
- **Purpose:** Korean strings for containment action plugin that opens application launcher.
- **Important symbols/config:** `config.ui` option “Show applications by name”; `launch.cpp` configure action label.
- **Dependencies:** Plasma containment action plugin API.
- **Integration role:** Localizes desktop/panel action plugin settings.
- **Risks:** Very old translation revision (2021) vs newer template.
- **Study notes:** Confirm option semantics still match current launcher behavior.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_containmentactions_contextmenu.po`
- **Purpose:** Korean localization for containment contextual menu actions.
- **Important symbols/config:** `menu.cpp` actions (KRunner, terminal, lock screen, logout screen, display config, separators/categories).
- **Dependencies:** Desktop containment context menu plugin.
- **Integration role:** User-visible right-click menu labels for desktop/panel.
- **Risks:** Action naming consistency with session/global shortcuts.
- **Study notes:** Ensure “Display Configuration” wording matches current KCM naming.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_containmentactions_switchwindow.po`
- **Purpose:** Korean localization for “switch window” containment action plugin.
- **Important symbols/config:** `config.ui` radio options for window listing scope; `switch.cpp` labels.
- **Dependencies:** Virtual desktop/window listing subsystem.
- **Integration role:** Localizes contextual window-switch menus.
- **Risks:** Stale translation date (2020) may miss terminology updates.
- **Study notes:** Recheck “desktop” vs “workspace” wording consistency in Plasma 6 UI.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_interactiveconsole.po`
- **Purpose:** Korean strings for Plasma interactive scripting console UI.
- **Important symbols/config:** `interactiveconsole.cpp` toolbar actions, file dialogs, output/runtime/error messages.
- **Dependencies:** Plasma/KWin scripting execution engine and editor UI.
- **Integration role:** Localizes developer-facing scripting tool.
- **Risks:** Technical wording must remain precise (`Runtime`, script load failures).
- **Study notes:** Validate HTML-marked error (`<b>%1</b>`) rendering and file dialog terminology.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Korean localization for Look-and-Feel package text, especially logout/restart/shutdown flows and splash tagline.
- **Important symbols/config:** `contents/logout/Logout.qml` countdowns, firmware/boot-loader messages, action buttons; pluralized second counts.
- **Dependencies:** Session management, update triggers, boot options, splash screen package.
- **Integration role:** Text shown in critical session transition screens.
- **Risks:** High-impact correctness area; nuanced warnings about other logged-in users and firmware boot paths.
- **Study notes:** Verify imperative button forms (“Now”) and countdown phrasing under 1-second/plural paths.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_runner_appstream.po`
- **Purpose:** Korean strings for KRunner AppStream runner (discover uninstalled components).
- **Important symbols/config:** `appstreamrunner.cpp` query description and “Get %1…” action.
- **Dependencies:** AppStream metadata/search backend.
- **Integration role:** Localizes install/discovery results in KRunner.
- **Risks:** Old revision (2021) vs recent template may hide missing new strings.
- **Study notes:** Confirm action tone aligns with software-center integration wording.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_runner_baloosearch.po`
- **Purpose:** Korean localization for Baloo file search runner categories/actions.
- **Important symbols/config:** `baloosearchrunner.cpp` categories (Audio/Images/Documents/etc.), “Open Containing Folder”.
- **Dependencies:** Baloo indexing/search and KRunner interfaces.
- **Integration role:** Classifies and labels search results in launcher/runner UI.
- **Risks:** Category naming consistency with Dolphin/System Search.
- **Study notes:** Check plural noun semantics and category filters in Korean UX.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_runner_bookmarksrunner.po`
- **Purpose:** Korean strings for web bookmarks runner.
- **Important symbols/config:** Trigger/help text and “list all bookmarks” command hints.
- **Dependencies:** Browser bookmark providers and KRunner plugin framework.
- **Integration role:** Search/list bookmark results via KRunner.
- **Risks:** `bookmarks` keyword localization can affect discoverability.
- **Study notes:** Verify trigger words remain practical for Korean users.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_runner_calculatorrunner.po`
- **Purpose:** Korean localization for calculator runner.
- **Important symbols/config:** Expression help text with operator list; “Copy to Clipboard”; approximation label.
- **Dependencies:** Math parser/evaluator in KRunner.
- **Integration role:** Guides input usage and result actions.
- **Risks:** Symbol/operator explanation must stay accurate with parser capabilities.
- **Study notes:** Validate phrasing for functions vs operators (“common math function”).

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_runner_kill.po`
- **Purpose:** Korean strings for process-kill runner and its config UI.
- **Important symbols/config:** `killrunner.cpp` actions (SIGTERM/SIGKILL), trigger word, result labels; `killrunner_config.ui` sorting/options.
- **Dependencies:** Process enumeration/signaling, KRunner action execution.
- **Integration role:** Enables command-style process termination from runner.
- **Risks:** Dangerous action context; wording must clearly distinguish graceful vs force kill.
- **Study notes:** Recheck old tooltip translation quality (“It is not sure…” looks awkward).

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_runner_locations.po`
- **Purpose:** Korean localization for locations runner (files, dirs, network/URL/email targets).
- **Important symbols/config:** `locationrunner.cpp` actions “Open/Launch with/Go to/Send email”.
- **Dependencies:** URL detection/dispatch, file launch services.
- **Integration role:** Human-readable action labels for path/location matches.
- **Risks:** Morphological suffix handling uses KDE locale inflection markers; errors can break grammar.
- **Study notes:** Keep `%1$[으 %1]` style forms intact during edits.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_runner_placesrunner.po`
- **Purpose:** Korean strings for Places runner (file manager locations).
- **Important symbols/config:** Trigger keyword `places`; list/find descriptions.
- **Dependencies:** Places model (bookmarked/mounted locations) + KRunner.
- **Integration role:** Quick access to known file manager locations.
- **Risks:** Very old translation (2009); potential terminology mismatch with modern “Places” UI.
- **Study notes:** Review whether “위치” still best matches current Korean KDE UX.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_runner_recentdocuments.po`
- **Purpose:** Korean localization for recent-documents runner.
- **Important symbols/config:** Search description and “Open Containing Folder”.
- **Dependencies:** Recent documents history backend.
- **Integration role:** Makes recent-document retrieval understandable/actionable in KRunner.
- **Risks:** Old revision (2016) may lag contemporary terminology.
- **Study notes:** Verify “recent” wording consistency with app menus and file dialogs.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_runner_services.po`
- **Purpose:** Korean strings for service/application runner.
- **Important symbols/config:** App/description match description; jumplist format `%1 - %2`.
- **Dependencies:** Service metadata (desktop files), jump list actions.
- **Integration role:** Core app launch/search text in KRunner.
- **Risks:** Old revision (2020) relative to newer `POT`; possible untranslated additions.
- **Study notes:** Confirm hyphenated format remains readable in Korean for action-app pairing.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_runner_sessions.po`
- **Purpose:** Korean localization for session-control runner commands.
- **Important symbols/config:** Multiple keyword lists (`logout`, `shutdown`, `restart`, `lock`, `save session`, `switch user`) and command labels.
- **Dependencies:** Session manager and KRunner command matching.
- **Integration role:** Natural-language triggers for power/session operations.
- **Risks:** Keyword localization directly affects command discoverability; must avoid collisions.
- **Study notes:** Strong candidate for functional testing with real KRunner queries.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_runner_shell.po`
- **Purpose:** Korean strings for shell command runner.
- **Important symbols/config:** “Run in Terminal Window”, “Run %1”, syntax help text.
- **Dependencies:** Shell command matcher/executor, terminal launcher integration.
- **Integration role:** Labels command execution actions in KRunner.
- **Risks:** Security-sensitive context; wording should make execution explicit.
- **Study notes:** Ensure translated help reflects actual supported shell syntax scope.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_runner_webshortcuts.po`
- **Purpose:** Korean localization for web shortcuts runner (including DuckDuckGo bang syntax).
- **Important symbols/config:** Search action template `Search %1 for %2`; private/incognito variants.
- **Dependencies:** Web shortcut provider + browser invocation modes.
- **Integration role:** Localizes web search actions from KRunner.
- **Risks:** Two alternative privacy-window strings depend on browser branding; ambiguity if wrong one shown.
- **Study notes:** Validate runtime chooses correct string for Firefox vs Chromium family.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Korean strings for solid-color wallpaper plugin config.
- **Important symbols/config:** Minimal config labels (`Color:`, `Select Background Color`).
- **Dependencies:** Wallpaper plugin config QML.
- **Integration role:** Localizes simple wallpaper color picker.
- **Risks:** Low; very small surface.
- **Study notes:** Keep aligned with same phrases used in image wallpaper plugin.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large Korean catalog for image/slideshow wallpaper plugin, CLI tool, and file item action plugin.
- **Important symbols/config:** QML config/options (positioning, dynamic switch policy, slideshow timing/order), C++ CLI messages (`plasma-apply-wallpaperimage.cpp`), context-menu actions (Desktop/Lockscreen/Both).
- **Dependencies:** Wallpaper backend, KPackage wallpapers, file dialogs, DBus actions, lockscreen config.
- **Integration role:** End-to-end localization of wallpaper selection, automation, and error reporting.
- **Risks:** High placeholder/KUIT sensitivity; includes error paths and fill-mode validation messages.
- **Study notes:** Verify technical terms (“fill mode”, dynamic variants) and placeholder-heavy errors for correctness.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasmashell.po`
- **Purpose:** Core Korean localization for `plasmashell` executable, shell UI, OSD, panel/desktop actions, startup errors.
- **Important symbols/config:** `desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp` strings; many action/button/tooltip texts.
- **Dependencies:** Plasma shell runtime, global shortcuts, OSD event pipeline, panel management.
- **Integration role:** Primary system-shell text layer across desktop interactions.
- **Risks:** Critical user impact; includes startup failure and hardware/driver diagnostics where clarity matters.
- **Study notes:** Revalidate preview-banner/dev-build strings and hardware warnings for current Plasma version semantics.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasmashellprivateplugin.po`
- **Purpose:** Korean strings for plasmashell private plugin components (calendar, widget explorer, timezone selector, session model, battery naming, compatibility warnings).
- **Important symbols/config:** Mix of QML/C++/kcfg (`kscreenlockersettings.kcfg`, `widgetexplorer.cpp`, `TimezoneSelector.qml`, etc.).
- **Dependencies:** Calendar data models, widget package manager, session/lock settings, timezone data.
- **Integration role:** Localizes internal shared components used by shell-side applets/config UIs.
- **Risks:** Broad scope; compatibility warning texts and install-failure errors are user decision points.
- **Study notes:** Check category labels and filter names for consistency with Discover/Widget Explorer UX.

### FILE: `sources/desktop/plasma-workspace/po/ko/plasmawindowed.po`
- **Purpose:** Korean localization for `plasmawindowed` utility (run plasmoids in standalone window).
- **Important symbols/config:** CLI/help strings in `main.cpp`, `plasmawindowedcorona.cpp`, close action text.
- **Dependencies:** Plasma windowed shell plugin loading and applet args parsing.
- **Integration role:** Developer/power-user tool localization.
- **Risks:** Older revision (2023) may miss newer option text.
- **Study notes:** Ensure command-line help remains synchronized with actual accepted flags.

### FILE: `sources/desktop/plasma-workspace/po/ko/session-shortcuts-kded.po`
- **Purpose:** Korean strings for session management global shortcuts daemon module.
- **Important symbols/config:** Shortcut action names (logout/shutdown/reboot with/without confirmation, show logout screen).
- **Dependencies:** KDED module registering session shortcut actions.
- **Integration role:** Labels shown in shortcut settings and action invocation feedback.
- **Risks:** Action wording must clearly distinguish confirmation bypass variants.
- **Study notes:** Confirm consistency with session runner and logout UI terminology.

### FILE: `sources/desktop/plasma-workspace/po/ko/soliduiserver.po`
- **Purpose:** Korean localization for Solid UI server prompts (device/password access).
- **Important symbols/config:** Password prompt template in `soliduiserver.cpp`.
- **Dependencies:** Solid hardware/device layer and auth prompt pipeline.
- **Integration role:** User prompt text when mounting/accessing protected devices.
- **Risks:** Very old translation baseline (2008); likely minimal coverage for modern device flows.
- **Study notes:** Check whether additional modern strings live elsewhere; this file may only cover a narrow legacy path.

