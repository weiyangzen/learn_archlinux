# Research: sources/desktop/plasma-desktop/po/lv/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012147-f87d0cda4046`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/lv/kcmkclock.po`
- **Purpose:** Latvian localization for Plasma Date & Time KCM (`kcmkclock`), covering date/time UI, timezone UI, and error/help strings.
- **Important symbols/config:** `Plural-Forms` for Latvian, `msgctxt` translator metadata, source refs (`dateandtime.ui`, `dtime.cpp`, `main.cpp`), and many historical obsolete (`#~`) entries showing feature churn (older NTP flows).
- **Dependencies/integration:** Consumed by KDE i18n (`ki18n`) in the Date/Time settings module and its Qt widgets/QML tabs.
- **Risks/study notes:** Active semantic mismatch: `msgid "Unable to set current time"` is translated as inability to connect to time server, which changes meaning. Review active strings against current behavior, not old NTP-only logic.

### `sources/desktop/plasma-desktop/po/lv/kcmmouse.po`
- **Purpose:** Latvian localization for Mouse KCM (`kcminput`/`kcmmouse`) including backend errors and full QML settings UI.
- **Important symbols/config:** Rich `msgctxt` usage for accessibility/UI roles; references to backend (`kcm.cpp`, `kwin_wl_backend.cpp`) and QML pages (`ui/main.qml`, `ui/bindings.qml`); large obsolete block documents removed legacy X11-era options.
- **Dependencies/integration:** Integrates with KWin/libinput backend selection and Plasma System Settings UI.
- **Risks/study notes:** Mostly complete in active set; main risk is terminology consistency across pointer/mouse wording and legacy drift from very large obsolete history.

### `sources/desktop/plasma-desktop/po/lv/kcmqtquicksettings.po`
- **Purpose:** Latvian localization for QtQuick rendering settings KCM.
- **Important symbols/config:** Critical warning text, backend choices (`Automatic`, `Open GL`, `Software`, `Vulkan`), render loop options, force core profile toggle.
- **Dependencies/integration:** Directly tied to Plasma QtQuick rendering/runtime configuration keys (`kcfg_*` widgets).
- **Risks/study notes:** High impact strings (warning and backend names) must stay precise; mistranslation can cause unsafe user choices in a fragile settings area.

### `sources/desktop/plasma-desktop/po/lv/knetattach.po`
- **Purpose:** Latvian localization for KNetAttach “Network Folder Wizard”.
- **Important symbols/config:** Protocol-specific setup guidance (WebDAV/SSH/FTP/SMB), wizard field labels, connection action buttons.
- **Dependencies/integration:** Used by KDE network-folder attachment wizard (`knetattach.cpp/.ui`) and KIO protocols.
- **Risks/study notes:** Ensure protocol terminology remains unambiguous; connection instructions include per-protocol port/path requirements and should match actual validation logic.

### `sources/desktop/plasma-desktop/po/lv/org.kde.plasma.emojier.po`
- **Purpose:** Latvian localization for Emoji Selector applet/app.
- **Important symbols/config:** Category labels, search/history controls, skin-tone and variant selection flows, clipboard feedback, emoji category enum names.
- **Dependencies/integration:** QML UI (`CategoryPage.qml`, `Emojier.qml`) + C++ category model (`emojicategory.cpp`).
- **Risks/study notes:** Active `fuzzy` entries exist (e.g., search action, skin tone button text). Revalidate these and accessibility phrasing for variant/skin-tone actions.

### `sources/desktop/plasma-desktop/po/lv/plasma-desktop-sddm-theme.po`
- **Purpose:** Latvian strings for Plasma SDDM login theme.
- **Important symbols/config:** Login placeholders/actions, power/session actions, Caps Lock warning, virtual keyboard/session/layout buttons.
- **Dependencies/integration:** Loaded by SDDM QML theme components (`Main.qml`, `Login.qml`, etc.).
- **Risks/study notes:** Login/power actions are safety-critical UI; keep imperative forms consistent and verify “Other…” meaning is clear in auth flow.

### `sources/desktop/plasma-desktop/po/lv/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Latvian localization for desktop containment/folder view configuration and context actions.
- **Important symbols/config:** Extensive config UI coverage (location, icons, filter, sorting, previews, rename, typing behavior), folder model actions, view properties menu.
- **Dependencies/integration:** QML config pages + C++ folder plugins (`foldermodel.cpp`, `viewpropertiesmenu.cpp`, `directorypicker.cpp`) for desktop containment.
- **Risks/study notes:** Active gaps: untranslated empty `msgstr` entries (`Typing on the desktop:`, `Activates KRunner`) and a `fuzzy` mapping for “Selects items”. This file needs targeted completion/QA first.

### `sources/desktop/plasma-desktop/po/lv/plasma_applet_org.kde.panel.po`
- **Purpose:** Latvian localization for panel containment widget actions in edit/config overlays.
- **Important symbols/config:** Remove/configure/show-alternatives actions, spacer width, flexible size option, panel edit accessibility text.
- **Dependencies/integration:** QML panel applet config overlay and panel main UI.
- **Risks/study notes:** Small file, low volume risk; verify terminology consistency with broader panel configuration strings in shell PO.

### `sources/desktop/plasma-desktop/po/lv/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Latvian localization for keyboard layout applet config.
- **Important symbols/config:** Display style options, fallback text (“No flag available”), layouts section and Configure button.
- **Dependencies/integration:** QML applet config and keyboard KCM launcher action.
- **Risks/study notes:** Minimal scope; ensure very short labels remain compact in panel-constrained UI.

### `sources/desktop/plasma-desktop/po/lv/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Latvian localization for Kicker app launcher applet and config.
- **Important symbols/config:** Favorites/activity actions, app list display modes, category toggles, search behavior, new-app highlighting badges.
- **Dependencies/integration:** JS action helpers + QML config and representations (`ConfigGeneral.qml`, delegates, dashboard/menu views).
- **Risks/study notes:** Active incompletes/quality issues: empty translation for “Reset to default icon”; several `fuzzy` entries around “newly-installed” and “recent/often used places”. Prioritize cleanup for accessibility/badge strings.

### `sources/desktop/plasma-desktop/po/lv/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Latvian localization for Kickoff launcher applet.
- **Important symbols/config:** Launcher icon/label config, layout choices (grid/list/sidebar side), power/session button grouping, “New!” badges, places categories.
- **Dependencies/integration:** JS tools + QML representation/config pages and power/session controls.
- **Risks/study notes:** Contains active `fuzzy` markers on newly-installed app strings; verify consistency with Kicker and ensure hyphenated terminology remains uniform.

### `sources/desktop/plasma-desktop/po/lv/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Latvian localization for input method panel applet.
- **Important symbols/config:** Appearance config (list orientation, custom font, panel icon scaling), context menu IM actions (configure/reload/exit).
- **Dependencies/integration:** QML applet integrated with IM framework frontends (e.g., Fcitx/IBus via panel bridge).
- **Risks/study notes:** Check technical action wording (“Reload Config”, “Exit Input Method”) for user clarity; otherwise stable.

### `sources/desktop/plasma-desktop/po/lv/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Latvian localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Window outline/icon display toggles, layout/text modes, current-desktop selection behavior, overflow/plural tooltip texts.
- **Dependencies/integration:** QML pager UI interacting with virtual desktop/activity managers.
- **Risks/study notes:** Pluralized tooltip paths are important; verify plural forms remain correct under high counts and minimized-window variants.

### `sources/desktop/plasma-desktop/po/lv/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Latvian localization for “Show Activity Manager” applet.
- **Important symbols/config:** Icon mode choices, title visibility, current activity tooltip, open manager action.
- **Dependencies/integration:** QML applet linked to activity manager UI and activities KCM.
- **Risks/study notes:** Low complexity; ensure activity terminology matches pager/activitymanager files.

### `sources/desktop/plasma-desktop/po/lv/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Latvian localization for show-desktop/minimize-all applet behaviors.
- **Important symbols/config:** Two control modes: minimize/restore and peek/unpeek, with tooltip subtitles and accessibility label.
- **Dependencies/integration:** QML controllers tied to window manager actions.
- **Risks/study notes:** Distinction between “peek” (temporary reveal) vs full minimize must remain semantically clear.

### `sources/desktop/plasma-desktop/po/lv/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Latvian localization for Task Manager applet, including configuration, context menus, tooltips, media/audio controls, and task filtering/grouping.
- **Important symbols/config:** Very large surface: grouping/sorting policies, behavior on click/middle-click/scroll, multi-row/column logic, activity/desktop pinning, window actions, plural/message badges.
- **Dependencies/integration:** C++ backend (`backend.cpp`) + many QML components (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `ToolTipInstance`), plus integration with KWin, activities, desktops, MPRIS/audio.
- **Risks/study notes:** High regression sensitivity due to dense interaction text and contextual phrases. Keep terminology consistent with Window List/Pager/Kickoff and verify action verbs for window-management commands.

### `sources/desktop/plasma-desktop/po/lv/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Latvian localization for Trash applet state/menu.
- **Important symbols/config:** Status states (emptying/count/empty), menu actions (open/empty/settings), singular/plural item count.
- **Dependencies/integration:** QML trash widget with file-management/trash backend.
- **Risks/study notes:** Potential active wording issue: action “Empty” translated as adjective (“Tukša”). Confirm imperative form is used for action entries.

### `sources/desktop/plasma-desktop/po/lv/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Latvian localization for Window List applet and config.
- **Important symbols/config:** Active app display modes, hover-open with delay (ms), window filtering by desktop/activity/screen/minimized, sorting strategies.
- **Dependencies/integration:** QML config/main list model with KWin window data.
- **Risks/study notes:** Accessibility/time-delay labels are good focal points for QA; verify concise phrasing for panel vs desktop placement constraints.

### `sources/desktop/plasma-desktop/po/lv/plasma_runner_keys.po`
- **Purpose:** Latvian localization for KRunner “keys” runner (shortcut lookup).
- **Important symbols/config:** Usage tip for query matching and formatted result label `%1 - %2`.
- **Dependencies/integration:** `keysrunner.cpp` in KRunner plugin system.
- **Risks/study notes:** Very small file; validate punctuation style consistency in formatted action labels.

### `sources/desktop/plasma-desktop/po/lv/plasma_runner_kwin.po`
- **Purpose:** Latvian localization for KRunner KWin debug-console runner.
- **Important symbols/config:** One action title and one explanatory description.
- **Dependencies/integration:** `kwin-runner.cpp`, KRunner + KWin debug tooling.
- **Risks/study notes:** Low risk; ensure “debug console” translation aligns with wording used in other KWin-related modules.

### `sources/desktop/plasma-desktop/po/lv/plasma_runner_plasma-desktop.po`
- **Purpose:** Latvian localization for Plasma desktop/KWin interactive console runner keywords and actions.
- **Important symbols/config:** Keyword triggers (`desktop console`, `wm console`, and `:q:` variants) plus descriptive action text.
- **Dependencies/integration:** KRunner plugin invoking Plasma/KWin interactive consoles with optional script path.
- **Risks/study notes:** Keyword translations are behavior-critical; `wm console` translated as `lp komandrinda` looks suspicious and should be verified against intended abbreviation/terminology.

### `sources/desktop/plasma-desktop/po/lv/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Core Latvian localization for Plasma shell desktop experience: activity manager, widget explorer, applet configuration, panel settings, lock screen, edit mode.
- **Important symbols/config:** Massive UI/config scope including panel geometry/visibility/opacity/floating, widget lifecycle, shortcuts, lockscreen controls, accessibility strings.
- **Dependencies/integration:** Deeply integrated across shell QML components and backend actions; central PO for desktop shell UX.
- **Risks/study notes:** Active untranslated gaps exist (e.g., “Margins Separator”, opacity-support tooltip). Due to breadth, prioritize completion and cross-file consistency (panel/taskmanager/kickoff terminology).

### `sources/desktop/plasma-desktop/po/lv/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Latvian localization for panel toolbox entry that opens panel configuration.
- **Important symbols/config:** Accessible name/description for “Configure Panel…”.
- **Dependencies/integration:** QML panel toolbox button in Plasma shell.
- **Risks/study notes:** Small but accessibility-facing; wording should match panel configuration labels elsewhere.

### `sources/desktop/plasma-desktop/po/lv/plasmaactivitymanager.po`
- **Purpose:** Latvian localization for activity manager recency labels and activity switch actions.
- **Important symbols/config:** Time-ago pluralized labels (months/days/hours/minutes), generic “some time ago”, and forward/reverse activity walking actions.
- **Dependencies/integration:** `sortedactivitiesmodel.cpp` and `switcherbackend.cpp` in activity management subsystem.
- **Risks/study notes:** PO revision is older than POT; likely stale risk. Time-relative phrases should be checked for grammatical consistency and current UI usage.

