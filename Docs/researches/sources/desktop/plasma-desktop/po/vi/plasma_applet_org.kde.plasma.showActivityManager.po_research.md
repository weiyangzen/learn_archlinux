# Research: sources/desktop/plasma-desktop/po/vi/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012383-a5f4ff39c5bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/vi/kcm_workspace.po`
- **Purpose:** Vietnamese localization for the Workspace Behavior KCM (Plasma/scrolling/clicking/drag-drop/tablet mode).
- **Important symbols/config:** Strings map to `ui/main.qml` and `workspaceoptions_*.kcfg` keys (`singleClick`, `dndBehavior`, `smoothScroll`, `doubleClickInterval`, `tabletMode`, `primarySelection`, OSD/tooltip toggles).
- **Dependencies:** KCM UI (QML), KDE KConfigXT schemas, Wayland/KWin settings, Plasma tooltip/OSD subsystems.
- **Integration role:** User-facing labels/tooltips for behavior toggles used in System Settings.
- **Risks:** Many entries are empty or `#, fuzzy`; `PO-Revision-Date` (2023) is older than POT (2026), so untranslated/new semantics (e.g., “Tablet Mode” renames) can leak English or stale wording.
- **Study notes:** Compare fuzzy items around middle-click paste, OSD wording, and tablet-mode terminology for consistency with current upstream UX.

## `sources/desktop/plasma-desktop/po/vi/kcmkclock.po`
- **Purpose:** Vietnamese localization for Date & Time KCM.
- **Important symbols/config:** `dateandtime.ui`, `dtime.cpp`, `main.cpp` error/status strings (`Unable to change NTP settings`, timezone/time set failures).
- **Dependencies:** System time/NTP/timezone backend and privileged operations.
- **Integration role:** Localized explanatory/help/error messages in clock/time settings UI.
- **Risks:** Revision is 2021 vs POT 2026; likely missing newer strings and policy text updates.
- **Study notes:** Audit admin-privilege wording and failure paths for current backend behavior.

## `sources/desktop/plasma-desktop/po/vi/kcmmouse.po`
- **Purpose:** Vietnamese localization for pointer-device (mouse/trackball) KCM.
- **Important symbols/config:** `kcm.cpp` backend/load/save/device-disconnect errors; QML controls for button mapping, acceleration, scroll behavior, extra-button bindings.
- **Dependencies:** Input backend (`kwin_wl_backend`), KCM device discovery, QML settings dialogs.
- **Integration role:** Localized controls for per-device tuning and extra mouse button key bindings.
- **Risks:** Several fuzzy/empty new strings; failure/error text is present but some new labels are untranslated.
- **Study notes:** Validate terminology consistency for “pointer acceleration”, “middle-click emulation”, and “touchscreen-like scrolling”.

## `sources/desktop/plasma-desktop/po/vi/kcmqtquicksettings.po`
- **Purpose:** Localization for Plasma QtQuick rendering settings KCM.
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; backend options include Automatic/OpenGL/Software/Vulkan.
- **Dependencies:** QtQuick scenegraph/render-loop configuration.
- **Integration role:** Warns users about risky low-level rendering overrides.
- **Risks:** Revision 2021 vs POT 2025; warning text evolved (stronger caution), potential mismatch if untranslated.
- **Study notes:** Ensure terminology aligns with current Qt graphics stack naming.

## `sources/desktop/plasma-desktop/po/vi/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** Wizard pages/labels (`Name`, `Server`, `Port`, `Protocol`, `Folder`, encryption toggle), connect/save actions, connection error.
- **Dependencies:** KIO network protocols and wizard UI.
- **Integration role:** Drives localized UX for creating remote folder entries.
- **Risks:** Older revision (2021) vs POT (2025); protocol guidance may lag UI/behavior changes.
- **Study notes:** Check consistency for protocol names and action labels (“Save & Connect”).

## `sources/desktop/plasma-desktop/po/vi/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Plasma Emoji Selector applet/app.
- **Important symbols/config:** Search/history actions, skin-tone variants, copy actions, category names from `emojicategory.cpp`.
- **Dependencies:** QML category pages, clipboard integration, emoji metadata/categories.
- **Integration role:** User-visible strings for emoji browsing, filtering, and variant selection.
- **Risks:** Many newly added strings are untranslated/fuzzy; can create mixed-language UI in menus/tooltips.
- **Study notes:** Prioritize translating skin-tone and variant-selection accessibility strings.

## `sources/desktop/plasma-desktop/po/vi/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop folder view containment applet configuration and context menus.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), sort/arrangement options, preview toggles, folder-model actions (`Refresh`, `Move to Trash`, `Restore`, `Show Target`).
- **Dependencies:** Folder View QML, folder model/plugin C++ actions, desktop containment config UI.
- **Integration role:** Localizes desktop icon/folder behavior and action menus.
- **Risks:** Large file with many fuzzy/new strings; untranslated warnings/actions reduce clarity (including performance warning text).
- **Study notes:** Review consistency between config labels and runtime context-menu labels (same concepts appear in two places).

## `sources/desktop/plasma-desktop/po/vi/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel applet overlay/editor actions.
- **Important symbols/config:** Widget overlay actions (`Remove`, `Configure…`, `Show Alternatives…`), spacer sizing/flexibility, panel edit mode entry and add-widgets action.
- **Dependencies:** Panel `main.qml`, overlay QML, widget explorer hooks.
- **Integration role:** Minimal but high-visibility strings used while editing panels.
- **Risks:** Sparse file but includes fuzzy entries; untranslated core edit actions are very noticeable.
- **Study notes:** Keep terminology aligned with shell-level panel settings strings.

## `sources/desktop/plasma-desktop/po/vi/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout indicator applet settings.
- **Important symbols/config:** Display style selection (label/flag), fallback “No flag available”, link to `kcm_keyboard`.
- **Dependencies:** Keyboard layout applet QML and keyboard KCM.
- **Integration role:** Localized configuration for layout indicator appearance.
- **Risks:** Fuzzy entries in short labels can affect compact UI clarity.
- **Study notes:** Verify shortness/fit of translated labels in panel constraints.

## `sources/desktop/plasma-desktop/po/vi/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker application menu applet.
- **Important symbols/config:** Favorites/activity actions from `tools.js`; config toggles for sorting, flattening menus, categories, search expansion, dark-mode preference.
- **Dependencies:** QML menu representations, favorites/history models, KRunner/search integration.
- **Integration role:** Strings shape behavior settings and menu affordances.
- **Risks:** Revision 2021 vs POT 2026; many newer accessibility/new-app badge strings likely untranslated.
- **Study notes:** Cross-check overlap with Kickoff terminology for consistency.

## `sources/desktop/plasma-desktop/po/vi/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher applet.
- **Important symbols/config:** Icon/label customization, app display modes, sorting/highlight options, sidebar position, favorites/apps layout, power/session buttons.
- **Dependencies:** Kickoff QML views/delegates, search plugins KCM, kmenuedit.
- **Integration role:** Localized strings for both launcher runtime and settings dialog.
- **Risks:** Many fuzzy/new strings (especially accessibility/badge text); mixed language likely.
- **Study notes:** Compare wording with Kicker file to keep shared concepts (“newly-installed”, favorites, app display) aligned.

## `sources/desktop/plasma-desktop/po/vi/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for Input Method panel applet.
- **Important symbols/config:** IM list orientation, custom font chooser, icon scaling modes, context menu actions (`Configure Input Method`, `Reload Config`, `Exit`).
- **Dependencies:** IM framework integration and panel applet QML.
- **Integration role:** Localized controls for IM panel appearance and actions.
- **Risks:** Fuzzy entries and old revision can leave key menu text untranslated.
- **Study notes:** Ensure font/size phrasing remains compact in panel settings.

## `sources/desktop/plasma-desktop/po/vi/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Layout/text-display options, wrap navigation, select-current behavior, context menu actions (add/remove desktop, configure activities/desktops).
- **Dependencies:** Pager QML, activity/desktop models, KWin desktop management.
- **Integration role:** Labels and tooltips for desktop switching and pager configuration.
- **Risks:** Fuzzy strings in behavior/config text can mislead interaction semantics.
- **Study notes:** Verify “activity” vs “virtual desktop” phrasing is always disambiguated.

## `sources/desktop/plasma-desktop/po/vi/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” applet.
- **Important symbols/config:** Appearance config (icon mode, title visibility), tooltip and action strings to open Activity Manager.
- **Dependencies:** Activity manager QML and activity service.
- **Integration role:** Small applet; strings affect discoverability and clarity.
- **Risks:** Some fuzzy entries; limited file size means each untranslated string is high impact.
- **Study notes:** Align naming with pager and shell activity strings.

## `sources/desktop/plasma-desktop/po/vi/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for Show Desktop / Minimize All applet.
- **Important symbols/config:** Modes and actions (`Restore Windows`, `Minimize All Windows`, `Peek at Desktop`) and subtitles.
- **Dependencies:** Minimize/peek controllers in QML and window-management actions.
- **Integration role:** User interaction labels for desktop reveal behavior.
- **Risks:** Fuzzy accessibility label (`Active Indicator`) may remain unclear if untranslated.
- **Study notes:** Keep distinction between persistent minimize vs temporary peek explicit.

## `sources/desktop/plasma-desktop/po/vi/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet (very broad surface).
- **Important symbols/config:** Backend recents sections/actions; config for grouping/sorting/filtering/multi-row layout; context menus for window/media actions; tooltip volume/media controls.
- **Dependencies:** KWin/window model, activities/desktops, media session controls, audio stream controls, panel behavior.
- **Integration role:** Core day-to-day UI text for task buttons, menus, and settings.
- **Risks:** Extensive fuzzy/partially translated additions (new scrolling behavior, audio indicators, accessibility text); high regression risk in UX consistency.
- **Study notes:** Prioritize translating behavior-setting sentences where fragments compose full sentences.

## `sources/desktop/plasma-desktop/po/vi/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget.
- **Important symbols/config:** State labels (`Emptying…`, item counts, empty), context-menu actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** Trash model/state updates and applet main QML.
- **Integration role:** Simple status/action text for a common widget.
- **Risks:** Fuzzy markers on core state labels can produce inconsistent status output.
- **Study notes:** Validate plural handling (Vietnamese single plural form is configured).

## `sources/desktop/plasma-desktop/po/vi/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet configuration/runtime.
- **Important symbols/config:** Active-app display mode, open-on-hover with ms delay, window filtering (desktop/activity/screen/minimized), sort modes.
- **Dependencies:** Window model, panel/desktop context, QML config UI.
- **Integration role:** Localizes how window list behavior is configured and empty-state/window title text.
- **Risks:** Many empty translations for new options; settings UI can remain partly English.
- **Study notes:** Confirm consistent terminology with Task Manager for shared filters/sort semantics.

## `sources/desktop/plasma-desktop/po/vi/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner entry that opens KWin debug console.
- **Important symbols/config:** Command label and explanatory text from `kwin-runner.cpp`.
- **Dependencies:** KRunner plugin system + KWin debug console availability.
- **Integration role:** Search/runner discoverability for developer/debug action.
- **Risks:** Minimal file, low complexity; stale revision still possible with new keywords not present here.
- **Study notes:** Ensure wording distinguishes debug console from interactive script console.

## `sources/desktop/plasma-desktop/po/vi/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for KRunner plugin opening Plasma/KWin interactive consoles.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, `:q:` forms), action descriptions.
- **Dependencies:** KRunner parsing/keyword matching and console launchers.
- **Integration role:** Enables command-style runner workflows with localized descriptions (keywords appear intentionally English-like).
- **Risks:** Keyword strings may need to stay stable; translation changes can break discoverability expectations.
- **Study notes:** Treat keyword msgctxt lines as command tokens, not normal prose.

## `sources/desktop/plasma-desktop/po/vi/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Large shell-level localization for Plasma desktop shell (activity manager, widget explorer, panel config, lock screen, applet config dialogs).
- **Important symbols/config:** Extensive QML surfaces: `PanelConfiguration`, `WidgetExplorer`, `AppletConfiguration`, `LockScreenUi`, containment appearance/actions, shortcuts, edit mode.
- **Dependencies:** Core Plasma shell subsystems (panels, containments, lock screen, widgets, activities, plugin metadata).
- **Integration role:** Foundational translation layer across desktop shell UX.
- **Risks:** Very high due to file breadth + many fuzzy/empty newer strings (2026 POT vs 2023 revision); accessibility and security-adjacent lock screen text gaps are especially visible.
- **Study notes:** Triage by critical paths: lock screen/auth strings, panel editing actions, widget explorer install/uninstall states.

## `sources/desktop/plasma-desktop/po/vi/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry point.
- **Important symbols/config:** Accessible name/description for “Configure Panel…” and opening panel configuration UI.
- **Dependencies:** Panel toolbox QML and accessibility metadata.
- **Integration role:** Small but key gateway string for panel editing.
- **Risks:** Fuzzy markers on accessibility text reduce assistive-tech quality.
- **Study notes:** Keep exact phrasing synchronized with panel/shell config action labels.

## `sources/desktop/plasma-desktop/po/vi/plasmaactivitymanager.po`
- **Purpose:** Localization for activity manager backend relative-time labels and activity switch actions.
- **Important symbols/config:** `sortedactivitiesmodel.cpp` time-ago buckets; `switcherbackend.cpp` actions for forward/reverse activity traversal.
- **Dependencies:** Activity usage history model and global shortcut/action system.
- **Integration role:** Provides human-readable recency and switcher command text across activity UI.
- **Risks:** Time pluralization is sensitive; Vietnamese single-plural form is configured but should be verified against formatting.
- **Study notes:** Validate temporal phrasing consistency with other KDE “time ago” components if shared.

