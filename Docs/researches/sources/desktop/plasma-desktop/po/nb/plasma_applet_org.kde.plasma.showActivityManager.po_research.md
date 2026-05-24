# Research: sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012155-22d94467b08d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/nb/kaccess.po`
- **Purpose:** Norwegian Bokmål strings for `kaccess` (AccessX runtime notifications, confirmations, and accessibility shortcuts).
- **Important symbols/config:** Modifier-key state messages; activation/deactivation prompts with `%1..%4`; shortcut category `"Accessibility"`; `"Toggle Screen Reader On and Off"`.
- **Dependencies:** `kaccess.cpp`, `main.cpp`, KDE i18n (`kde-format`), plural/context support.
- **Integration role:** User-facing runtime text for keyboard accessibility behavior in Plasma session.
- **Risks/study notes:** Check consistency of key names (`Win/Meta/Super/Hyper`); verify long explanatory paragraphs for clarity and line breaks.

## `sources/desktop/plasma-desktop/po/nb/kcm_access.po`
- **Purpose:** Localization for Accessibility KCM (`kcm_access`) across many QML pages and `.kcfg` options.
- **Important symbols/config:** KWin invert toggles, Orca setup errors, many `kcmaccessibility*.kcfg` entries (bell, keyboard filters, mouse keys, zoom, colorblindness correction, shake pointer).
- **Dependencies:** `kcmaccess.cpp`, QML UI files, KConfigXT keys.
- **Integration role:** Labels/tooltips/help for accessibility settings UI.
- **Risks/study notes:** One untranslated string present (`"Sharpen screen content while zoomed in"` empty); possible numeric mismatch in translation of “Hold Shift for 8 seconds” (nb text says 5 seconds).

## `sources/desktop/plasma-desktop/po/nb/kcm_activities.po`
- **Purpose:** Strings for Activities KCM create/edit/delete flows.
- **Important symbols/config:** Activity editor fields (icon/name/description), permissions while activity active, delete confirmation.
- **Dependencies:** `activityconfig.cpp`, `ui/ActivityEditor.qml`, `ui/main.qml`.
- **Integration role:** Core UX text for managing Plasma Activities.
- **Risks/study notes:** Straightforward file; ensure `%1` placeholders remain intact in window titles and delete prompts.

## `sources/desktop/plasma-desktop/po/nb/kcm_baloofile.po`
- **Purpose:** Localization for file indexing (Baloo) settings UI.
- **Important symbols/config:** Pause/resume indexer, delete index data warning with `%1`, indexing scope modes, include/exclude folders, progress states.
- **Dependencies:** `ui/main.qml` for File Search KCM.
- **Integration role:** Governs user understanding of indexing tradeoffs and storage impact.
- **Risks/study notes:** High-impact warnings should be reviewed for precision (disable search implications and rebuild cost).

## `sources/desktop/plasma-desktop/po/nb/kcm_desktoppaths.po`
- **Purpose:** Strings for standard user folders/path configuration.
- **Important symbols/config:** Desktop/Documents/Downloads/etc paths; chooser action.
- **Dependencies:** `ui/main.qml`, `ui/UrlRequester.qml`.
- **Integration role:** Controls labels/tooltips for XDG-like directory settings.
- **Risks/study notes:** `Projects folder` entries are marked `fuzzy` and currently mapped to unrelated translations (looks incorrect).

## `sources/desktop/plasma-desktop/po/nb/kcm_device_automounter.po`
- **Purpose:** Localization for automount policy and per-device rules.
- **Important symbols/config:** Remembered vs unknown devices, automount on login/attach, “Forget Device”, UDI tooltips.
- **Dependencies:** `DeviceAutomounterKCM.ui`, `DeviceModel.cpp`.
- **Integration role:** UI text for removable-media automount behavior.
- **Risks/study notes:** One translation appears semantically wrong (`Automatically mount...` rendered as “Avmonter ...”); translator-name typo (`Hansenm`) in header.

## `sources/desktop/plasma-desktop/po/nb/kcm_gamecontroller.po`
- **Purpose:** Strings for game controller settings/test UI.
- **Important symbols/config:** Device/controller/connection enums, button labels, axes/hat models, “allow as pointer and keyboard”.
- **Dependencies:** `device.cpp`, `buttonmodel.cpp`, `axesmodel.cpp`, `ui/main.qml`.
- **Integration role:** Human-readable mapping of low-level controller metadata and actions.
- **Risks/study notes:** Terminology consistency is important (controller types, button names); verify long usage-tip grammar.

## `sources/desktop/plasma-desktop/po/nb/kcm_kded.po`
- **Purpose:** Localization for KDE background services manager (kded6) KCM.
- **Important symbols/config:** Start/stop failures, startup/load-on-demand groups, running filters.
- **Dependencies:** `kcmkded.cpp`, `ui/main.qml`.
- **Integration role:** Service lifecycle management UX.
- **Risks/study notes:** Error message text is operationally important; keep `%1` diagnostics untouched.

## `sources/desktop/plasma-desktop/po/nb/kcm_keyboard.po`
- **Purpose:** Strings for keyboard model/layout/repeat/switching KCM and preview tool.
- **Important symbols/config:** Global layout switching actions, layout dialogs, repeat delay/rate, legacy shortcuts, spare layouts.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `tastenbrett/main.cpp`, QML pages.
- **Integration role:** Main localization surface for keyboard behavior and layouts.
- **Risks/study notes:** Minor quality issue seen (`"Key repeat delay %1v"`); verify technical warning texts (geometry/XKB constraints) for clarity.

## `sources/desktop/plasma-desktop/po/nb/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM (apps, commands, services, common actions).
- **Important symbols/config:** Conflict resolution dialogs, import/export `.kksrc`, add/edit command, default vs custom shortcuts.
- **Dependencies:** `kcm_keys.cpp`, `globalaccelmodel.cpp`, `ui/main.qml`, `ShortcutActionDelegate.qml`.
- **Integration role:** Critical UX for shortcut management and conflict handling.
- **Risks/study notes:** Placeholder-heavy conflict dialogs must preserve `%1..%5` and XML-like tags (`<shortcut>`, `<application>`).

## `sources/desktop/plasma-desktop/po/nb/kcm_krunnersettings.po`
- **Purpose:** Strings for KRunner placement/history/plugin entry settings.
- **Important symbols/config:** Position top/center, history modes, clear-history per activity, plugin config entrypoint.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Minimal but visible runtime settings text.
- **Risks/study notes:** Activity-specific clear-history labels rely on `%1`; confirm consistency with Activities names.

## `sources/desktop/plasma-desktop/po/nb/kcm_landingpage.po`
- **Purpose:** Localization for settings landing page (theme, behavior quick toggles).
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` keys (color scheme, single-click, look-and-feel, animation speed).
- **Dependencies:** QML (`LookAndFeelBox.qml`, `main.qml`) + KConfigXT.
- **Integration role:** First-touch UX for appearance/behavior personalization.
- **Risks/study notes:** Day/night auto-theme explanatory string with `%1/%2` should remain concise and accurate.

## `sources/desktop/plasma-desktop/po/nb/kcm_plasmasearch.po`
- **Purpose:** Strings for Plasma/KRunner plugin enablement and plugin installation flows.
- **Important symbols/config:** Favorite/available plugin groups; install/uninstall confirmations; script/packagekit risk warnings.
- **Dependencies:** `plasmasearch` UI + `plugininstaller/*` C++.
- **Integration role:** Combines simple plugin toggles with security-sensitive installer UX.
- **Risks/study notes:** Security warnings are high-stakes; preserve cautionary tone and technical terms.

## `sources/desktop/plasma-desktop/po/nb/kcm_recentFiles.po`
- **Purpose:** Localization for activity/recent-files retention and clearing controls.
- **Important symbols/config:** retention duration (`Forever`, month plural), forget windows, per-application remember/exclude options.
- **Dependencies:** `kcm_recentFiles.cpp`, `ui/RecentFiles.ui`, `kactivitymanagerd_plugins_settings.kcfg`.
- **Integration role:** Privacy/history-retention UX text.
- **Risks/study notes:** Time-unit grammar and plural forms matter for user trust in retention settings.

## `sources/desktop/plasma-desktop/po/nb/kcm_smserver.po`
- **Purpose:** Strings for session management (logout confirm, session restore, firmware restart).
- **Important symbols/config:** `smserversettings.kcfg` entries; “ignored applications” syntax guidance; firmware restart actions.
- **Dependencies:** QML `ui/main.qml`, KConfig keys.
- **Integration role:** Defines semantics of login restore modes and power/session prompts.
- **Risks/study notes:** Exclusion-format help text (comma/colon examples) should be verified to avoid user misconfiguration.

## `sources/desktop/plasma-desktop/po/nb/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor/generator (legacy Qt Widgets UI).
- **Important symbols/config:** Predicate types (match/conjunction/disjunction), command expansions `%f/%d/%i`, add/edit/remove actions.
- **Dependencies:** `ActionEditor.*`, `SolidActions.*`, `PredicateItem.cpp`, UI `.ui` files.
- **Integration role:** Power-user customization of device-triggered actions.
- **Risks/study notes:** Technical predicate/parameter terms are easy to mistranslate; command placeholder docs must stay exact.

## `sources/desktop/plasma-desktop/po/nb/kcm_splashscreen.po`
- **Purpose:** Strings for splash theme selection, preview, and removal.
- **Important symbols/config:** “None”, active theme protection, `splashscreensettings.kcfg`.
- **Dependencies:** `kcm.cpp`, `ui/main.qml`.
- **Integration role:** Simple theme-management text for startup visuals.
- **Risks/study notes:** Distinguish “cannot delete active” vs “cannot delete system-installed” clearly.

## `sources/desktop/plasma-desktop/po/nb/kcm_tablet.po`
- **Purpose:** Large localization set for drawing-tablet configuration (display mapping, pen/pad actions, calibration, tester).
- **Important symbols/config:** action types (keyboard/mouse/pen/wheel/disabled), orientation/mapping modes, pressure curve/range, calibration states.
- **Dependencies:** `kcmtablet.cpp`, `inputsequence.cpp`, many QML tabs/dialogs.
- **Integration role:** Covers full tablet workflow from setup to event diagnostics.
- **Risks/study notes:** Many technical labels with `%`/`px`/coordinates; ensure consistency and avoid ambiguity in calibration warnings.

## `sources/desktop/plasma-desktop/po/nb/kcm_touchpad.po`
- **Purpose:** Touchpad KCM localization (backend errors + gesture/click/scroll settings).
- **Important symbols/config:** enable/disable behaviors, acceleration/scrolling/right-click/tap actions, pointer device hotplug messages.
- **Dependencies:** Wayland/X11 backends + `kcm.cpp` + QML UI.
- **Integration role:** Device-specific pointer settings and failure states.
- **Risks/study notes:** Contains `fuzzy` updates (“pointer device” replacing “touchpad”); verify all updated terms are coherent.

## `sources/desktop/plasma-desktop/po/nb/kcm_touchscreen.po`
- **Purpose:** Strings for touchscreen device mapping/enabling.
- **Important symbols/config:** device selection, enabled state, target display, “Automatic”.
- **Dependencies:** `kcmtouchscreen.cpp`, `ui/main.qml`.
- **Integration role:** Minimal config surface for touchscreen routing.
- **Risks/study notes:** Keep “target display” wording clear (display mapping semantics).

## `sources/desktop/plasma-desktop/po/nb/kcm_workspace.po`
- **Purpose:** Workspace behavior settings localization (tooltips, OSD, scrolling, clicking, DnD, tablet mode).
- **Important symbols/config:** several `workspaceoptions_*.kcfg` keys; restart-required warning for middle-click paste.
- **Dependencies:** `ui/main.qml`, KConfigXT files.
- **Integration role:** Cross-cutting behavior UX for Plasma/KWin.
- **Risks/study notes:** Multiple `fuzzy` entries around “Tablet Mode” renaming; one empty translation appears for tablet-mode usage tip.

## `sources/desktop/plasma-desktop/po/nb/kcmkclock.po`
- **Purpose:** Date/time and timezone KCM localization (legacy widget UI + backend errors).
- **Important symbols/config:** auto date/time, date picker help, timezone tab, NTP/time/timezone failure messages.
- **Dependencies:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`.
- **Integration role:** Core system-time configuration text.
- **Risks/study notes:** Privilege/root explanatory help is sensitive; ensure wording remains explicit.

## `sources/desktop/plasma-desktop/po/nb/kcmmouse.po`
- **Purpose:** Mouse KCM localization, including extra-button key bindings.
- **Important symbols/config:** pointer speed/acceleration/scrolling, invert direction, middle-button emulation and drag scrolling, extra bindings dialog.
- **Dependencies:** backend + `kcm.cpp` + `ui/main.qml` + `ui/bindings.qml`.
- **Integration role:** Mouse-specific counterpart to touchpad settings.
- **Risks/study notes:** Performance/click-latency tooltips should remain precise; hotplug error states mirror touchpad module.

## `sources/desktop/plasma-desktop/po/nb/kcmqtquicksettings.po`
- **Purpose:** Localization for low-level QtQuick rendering settings KCM.
- **Important symbols/config:** scene graph backend (Auto/OpenGL/Software/Vulkan), render loop, force GL core profile warning.
- **Dependencies:** `kcmqtquicksettingswidget.ui`.
- **Integration role:** Advanced troubleshooting/performance tuning interface.
- **Risks/study notes:** High-risk module by design; warning text is critical and should stay strong.

## `sources/desktop/plasma-desktop/po/nb/knetattach.po`
- **Purpose:** Network folder wizard localization (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** folder type selection, server/user/port/protocol/path/encoding, save+connect flows.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`.
- **Integration role:** Guided creation of remote-folder shortcuts/connections.
- **Risks/study notes:** Protocol-specific instructions differ; ensure transport names and examples stay accurate.

## `sources/desktop/plasma-desktop/po/nb/org.kde.plasma.emojier.po`
- **Purpose:** Emoji Selector app localization (search, categories, skin tones, copy actions, recents).
- **Important symbols/config:** category names, skin-tone variants, context menu actions, copy feedback notification.
- **Dependencies:** `app/emojier.cpp`, multiple QML pages, `emojicategory.cpp`.
- **Integration role:** End-user emoji picker UI text.
- **Risks/study notes:** At least one empty translation (`Search`); some `fuzzy` updates around skin-tone button text with `%1`.

## `sources/desktop/plasma-desktop/po/nb/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for SDDM login theme shipped with Plasma.
- **Important symbols/config:** username/password placeholders, session/layout buttons, power actions, Caps Lock, login failure.
- **Dependencies:** SDDM theme QML (`Main.qml`, `Login.qml`, etc.).
- **Integration role:** Pre-session authentication UI text.
- **Risks/study notes:** Login/power labels must be unambiguous and short for constrained UI.

## `sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Very large localization set for desktop containment/folder view applet configuration and context menus.
- **Important symbols/config:** location/icon/filter pages; sorting/arrangement/view modes; previews; folder model actions (refresh/open/trash/properties); notifications.
- **Dependencies:** many QML files + folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Integration role:** Core desktop icon/folder behavior in Plasma.
- **Risks/study notes:** Contains untranslated/fuzzy entries (e.g., “Typing on the desktop:” block); verify trash/link-target notifications and menu taxonomy consistency.

## `sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.panel.po`
- **Purpose:** Strings for panel configuration overlay and widget actions.
- **Important symbols/config:** remove/configure/alternatives, spacer width/flexible size, “Add Widgets…”.
- **Dependencies:** `ConfigOverlay.qml`, `main.qml`.
- **Integration role:** Editing affordances for Plasma panel layout.
- **Risks/study notes:** Small file but high-visibility actions; accessibility descriptions should stay clear.

## `sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard-layout applet config UI.
- **Important symbols/config:** display style choice (flag/code), “No flag available”, open `kcm_keyboard`.
- **Dependencies:** applet QML config pages.
- **Integration role:** Panel indicator customization and handoff to full keyboard KCM.
- **Risks/study notes:** “No flag available” must remain short due compact UI constraints.

## `sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Strings for Kicker app launcher widget (favorites, categories, search behavior).
- **Important symbols/config:** add/remove favorites, activity scoping, display mode options, search scope, dark-mode preference, “new app” badge.
- **Dependencies:** `code/tools.js`, `ConfigGeneral.qml`, representation delegates.
- **Integration role:** One of primary launcher UIs in Plasma panel.
- **Risks/study notes:** Some new strings appear untranslated/fuzzy (e.g., reset-to-default-icon/new badge related labels).

## `sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Strings for Kickoff launcher widget (icon/label, sidebar behavior, favorites/layout, session/power buttons).
- **Important symbols/config:** launcher icon menu, search plugin config, sidebar position, favorites/apps view mode, newly-installed badges.
- **Dependencies:** `code/tools.js`, `ConfigGeneral.qml`, many QML components.
- **Integration role:** Default-style application launcher UX.
- **Risks/study notes:** New “newly-installed” phrasing touched by fuzzy updates; keep accessibility text synced with badges.

## `sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet and its config/context menu.
- **Important symbols/config:** list orientation, custom font selection, panel icon scaling, IM actions (reload/exit/configure).
- **Dependencies:** QML config + context menu files.
- **Integration role:** Input-method control surface in panel.
- **Risks/study notes:** Keep “empty menu” and action verbs concise for IME workflows.

## `sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Strings for virtual desktop/activity pager applet.
- **Important symbols/config:** outlines/icons/current-screen options, layout, text display modes, navigation wrap, add/remove desktop actions.
- **Dependencies:** pager QML config + runtime view.
- **Integration role:** Workspace navigation and quick switching.
- **Risks/study notes:** Activity vs desktop wording branches must remain consistent across options/tooltips.

## `sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” applet.
- **Important symbols/config:** icon choice (current/generic), optional title, tooltip with current activity `%1`.
- **Dependencies:** applet QML.
- **Integration role:** Lightweight activity switch/entrypoint widget.
- **Risks/study notes:** Minimal file; ensure action text aligns with pager/activity KCM terminology.

## `sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Strings for “Show Desktop” applet (minimize all vs peek).
- **Important symbols/config:** toggle labels/subtitles for minimize/restore and peek/stop peek; accessibility indicator label.
- **Dependencies:** `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`.
- **Integration role:** Quick desktop visibility control in panel.
- **Risks/study notes:** Distinguishing “restore minimized” vs “stop peeking” semantics is important to avoid user confusion.

