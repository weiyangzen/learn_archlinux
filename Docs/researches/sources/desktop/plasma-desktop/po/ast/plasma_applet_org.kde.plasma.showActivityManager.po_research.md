# Research: sources/desktop/plasma-desktop/po/ast/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-011944-fbbec00390ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ast/kaccess.po`
- **Purpose:** Asturian localization for the `kaccess` accessibility helper (AccessX state notifications, confirmation dialogs, and startup metadata).
- **Important symbols/config:** Modifier/locking key state messages; AccessX feature toggles (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`); shortcut category `Accessibility`; screen-reader toggle action.
- **Dependencies/integration role:** Binds to `kaccess.cpp` and `main.cpp` strings used by runtime notifications/dialogs and global shortcut registration.
- **Risks/study notes:** Many `msgstr` are empty, so Asturian users will likely see English fallback in critical accessibility prompts; review placeholder-heavy multi-option confirmation sentences for translation consistency.

### `sources/desktop/plasma-desktop/po/ast/kcm_access.po`
- **Purpose:** Localization for the Accessibility KCM (keyboard/mouse/screen-reader/zoom/invert/shake-pointer/bell/color-blindness settings).
- **Important symbols/config:** Extensive `.kcfg` option labels (AccessX, bell, screen reader, mouse keys, invert/zoom/shake plugins); QML pages like `ActivationShortcuts.qml`, `Bell.qml`, `ZoomMagnifier.qml`, `ScreenReader.qml`.
- **Dependencies/integration role:** Connects KCM UI text to KWin effects, Orca integration (`gsettings`, `orca --setup`), notifications KCM links, and Wayland-only zoom gestures messaging.
- **Risks/study notes:** Large untranslated surface (including pluralized units like `ms`, `min`, `px`) can degrade UX clarity; verify accessibility context comments (`@option`, `@info`, `@label`) are preserved in translation workflow.

### `sources/desktop/plasma-desktop/po/ast/kcm_activities.po`
- **Purpose:** Localization for Activities configuration (create/edit/delete activity metadata and behavior flags).
- **Important symbols/config:** `Activity Manager` title, editor labels (`Icon`, `Name`, `Description`), per-activity permissions (tracking use, screen power, shutdown/sleep), switching shortcut label.
- **Dependencies/integration role:** Maps to `activityconfig.cpp` and QML dialogs (`ActivityEditor.qml`, `main.qml`) used by activity management UI.
- **Risks/study notes:** Contains `fuzzy` entries and several untranslated new options; activity privacy/behavior toggles may be partially localized.

### `sources/desktop/plasma-desktop/po/ast/kcm_baloofile.po`
- **Purpose:** Localization for Baloo File Search KCM.
- **Important symbols/config:** Indexer controls (`Pause/Resume`, `Delete Index Data`), indexing scope (`Nothing`, `File names only`, `File names and contents`), hidden-file indexing, include/exclude folder dialogs, indexing progress/status text.
- **Dependencies/integration role:** QML strings in `ui/main.qml` for controlling Baloo indexer behavior and exposing KRunner/application metadata consequences.
- **Risks/study notes:** Almost all operational warnings are untranslated; this is risky because destructive action (`Delete Index Data`) and tradeoff messaging may not be understood.

### `sources/desktop/plasma-desktop/po/ast/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user directory path settings.
- **Important symbols/config:** Folder labels for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects; `Choose new location`.
- **Dependencies/integration role:** QML path selectors used to write/update XDG-style default folders.
- **Risks/study notes:** Multiple `fuzzy` labels and many untranslated tooltips; incorrect wording here can mislead users about default save/open destinations.

### `sources/desktop/plasma-desktop/po/ast/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount policy KCM.
- **Important symbols/config:** Per-device toggles (`On Login`, `On Attach`), known/attached/disconnected device filters, “Forget Device”, unknown-device policy.
- **Dependencies/integration role:** Covers Qt UI (`DeviceAutomounterKCM.ui`) and model text (`DeviceModel.cpp`) for Solid-based device automount behavior.
- **Risks/study notes:** Some entries marked `fuzzy`; policy text is long and nuanced, so translation quality directly impacts security/usability expectations for removable media.

### `sources/desktop/plasma-desktop/po/ast/kcm_gamecontroller.po`
- **Purpose:** Localization for Game Controller KCM (device detection and live input visualization).
- **Important symbols/config:** Controller/device type taxonomy (`XBox`, `DualShock`, `Switch`, etc.), button names, connection type, axes/buttons states, “Allow using as pointer and keyboard”.
- **Dependencies/integration role:** Strings from device model classes and `ui/main.qml` for runtime status and mapping descriptions.
- **Risks/study notes:** Many control-name strings remain untranslated; users may see mixed-language hardware diagnostics, reducing clarity during input troubleshooting.

### `sources/desktop/plasma-desktop/po/ast/kcm_kded.po`
- **Purpose:** Localization for KDE background services manager KCM (`kded6` service control).
- **Important symbols/config:** Start/stop failure messages, service state filters (`All`, `Running`, `Not Running`), startup toggle actions.
- **Dependencies/integration role:** `kcmkded.cpp` backend error reporting plus QML service list/action UI.
- **Risks/study notes:** Error strings are untranslated, which is high-impact when service operations fail; one backend message has typo-like source text (“saved changed”) worth upstream review.

### `sources/desktop/plasma-desktop/po/ast/kcm_keyboard.po`
- **Purpose:** Localization for keyboard model/layout/repeat/switching KCM and layout preview tool.
- **Important symbols/config:** Layout switching actions, model labeling (`vendor | model`), repeat delay/rate, NumLock startup modes, spare layouts, switching scope/shortcuts, legacy X11 shortcut notes.
- **Dependencies/integration role:** Bridges C++ bindings/models and multiple QML pages (`main.qml`, `Switching.qml`, dialogs) plus `tastenbrett` preview app messaging.
- **Risks/study notes:** Large untranslated coverage across advanced layout workflows; accessibility labels exist but are untranslated in many places, reducing usability.

### `sources/desktop/plasma-desktop/po/ast/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM (applications/commands/system/common actions).
- **Important symbols/config:** Conflict-resolution dialogs (`Reassign`), import/export scheme workflows (`*.kksrc`), custom command editor, category names, shortcut delegate labels.
- **Dependencies/integration role:** Strings from `globalaccelmodel`, `kcm_keys.cpp`, and QML editing interface for shortcut CRUD and serialization.
- **Risks/study notes:** Many action labels and accessibility strings untranslated; conflict dialogs are critical and should be prioritized for full localization.

### `sources/desktop/plasma-desktop/po/ast/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings.
- **Important symbols/config:** On-screen position (`Top`/`Center`), history behavior (`Disabled`, suggestions, auto-complete), clear-history per activity, plugin configuration button.
- **Dependencies/integration role:** QML-only settings UI connected to KRunner history/plugin subsystem.
- **Risks/study notes:** Some legacy/fuzzy lines and partial translation; history-mode wording should be checked carefully due to subtle behavioral differences.

### `sources/desktop/plasma-desktop/po/ast/kcm_landingpage.po`
- **Purpose:** Localization for System Settings landing page quick preferences (theme/behavior/animation).
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` entries (color scheme, single-click, automatic look-and-feel switching, animation factor), quick links and labels.
- **Dependencies/integration role:** QML widgets like `LookAndFeelBox.qml` plus global KDE settings keys.
- **Risks/study notes:** New theme automation and appearance labels largely untranslated; can produce mixed UI on first-run configuration surface.

### `sources/desktop/plasma-desktop/po/ast/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management and plugin installer subcomponents.
- **Important symbols/config:** Favorite/available plugins, toolbar actions (`Configure KRunner`, `Get New Plugins`), installer confirmation dialogs, script/package risk warnings.
- **Dependencies/integration role:** Integrates KCM UI with `plugininstaller` C++ jobs (PackageKit/script/zypper flows) and trusted-install prompts.
- **Risks/study notes:** Security warning text is mostly untranslated; this is high-priority because users must understand install-script risk before accepting.

### `sources/desktop/plasma-desktop/po/ast/kcm_recentFiles.po`
- **Purpose:** Localization for recent-files/activity-history retention KCM.
- **Important symbols/config:** Retention duration (`Forever`, month pluralization), forget presets (hour/day/all), app inclusion/exclusion behavior.
- **Dependencies/integration role:** Uses `kactivitymanagerd_plugins_settings.kcfg`, `kcm_recentFiles.cpp`, and Qt UI form.
- **Risks/study notes:** Core actions are translated, but some explanatory strings remain untranslated; ensure privacy-impact settings are fully localized.

### `sources/desktop/plasma-desktop/po/ast/kcm_smserver.po`
- **Purpose:** Localization for session management and logout behavior KCM.
- **Important symbols/config:** Confirm logout, session restore modes, ignored apps format guidance, firmware/UEFI next-boot option text.
- **Dependencies/integration role:** `smserversettings.kcfg` plus QML UI for restart-to-firmware and session restoration logic.
- **Risks/study notes:** Several operational status messages untranslated; firmware-entry wording should remain precise to avoid accidental expectation mismatch.

### `sources/desktop/plasma-desktop/po/ast/kcm_solid_actions.po`
- **Purpose:** Localization for custom Solid device actions editor.
- **Important symbols/config:** Predicate/parameter editor vocabulary (`Property Match`, conjunction/disjunction, interface match), command placeholders (`%f`, `%d`, `%i`), action add/edit/remove flows.
- **Dependencies/integration role:** Qt Designer forms (`ActionEditor.ui`, `SolidActions.ui`) and C++ validation/parsing classes.
- **Risks/study notes:** Validation and parsing errors are partly untranslated; because this module is advanced and rule-based, mistranslation can break user-defined device automation.

### `sources/desktop/plasma-desktop/po/ast/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection KCM.
- **Important symbols/config:** `None` option semantics, deletion constraints (active/system themes), preview/get-new actions, config keys (`engine`, `theme`).
- **Dependencies/integration role:** `kcm.cpp`, `splashscreensettings.kcfg`, and QML theme list controls.
- **Risks/study notes:** Mostly translated core flows, but some new tooltips/messages are fuzzy or untranslated.

### `sources/desktop/plasma-desktop/po/ast/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet KCM (display mapping, pen/pad actions, calibration, tester).
- **Important symbols/config:** Input sequence labels, orientation/mapping modes, stylus modes, pressure curve/range, calibration lifecycle messages, pad ring/dial/button actions.
- **Dependencies/integration role:** C++ model text (`kcmtablet.cpp`, `inputsequence.cpp`) plus many QML tabs/dialogs (`Display`, `Stylus`, `Pad`, `Tester`, `Calibration`).
- **Risks/study notes:** Very large untranslated corpus including critical calibration guidance; high user-impact for configuration correctness.

### `sources/desktop/plasma-desktop/po/ast/kcm_touchpad.po`
- **Purpose:** Localization for touchpad configuration KCM across Wayland/X11 backends.
- **Important symbols/config:** Backend error messages, device enable/disable logic, typing suppression, click/scroll/tap behaviors, gesture-style options, middle/right click emulation.
- **Dependencies/integration role:** Backend C++ (`kwin_wayland`, `xlib`) and rich QML settings UI.
- **Risks/study notes:** Many new strings untranslated; warnings about latency and game interference are important and should be localized for informed tuning.

### `sources/desktop/plasma-desktop/po/ast/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen target-display mapping KCM.
- **Important symbols/config:** `Automatic` mapping option, device list, enabled toggle, target display selection.
- **Dependencies/integration role:** `kcmtouchscreen.cpp` model labels and simple QML frontend.
- **Risks/study notes:** Small module but key status strings (no devices, enable label) should be fully translated for hardware setup usability.

### `sources/desktop/plasma-desktop/po/ast/kcm_workspace.po`
- **Purpose:** Localization for workspace behavior options (tooltips/OSD/scroll/click/drag/tablet mode).
- **Important symbols/config:** Inlinemessage requiring restart for middle-click paste; single-click behavior; drag-and-drop defaults; tablet mode policies; associated `.kcfg` keys across KDE/KWin/Plasma groups.
- **Dependencies/integration role:** QML UI plus multiple settings backends (`kdeglobals`, `kwinsettings`, `plasmasettings`).
- **Risks/study notes:** Many user-facing explanatory texts untranslated; these settings are foundational and need consistent language.

### `sources/desktop/plasma-desktop/po/ast/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM (manual time/date, timezone, NTP errors).
- **Important symbols/config:** Tab titles (`Date and Time`, `Time Zone`), auto-sync checkbox, root-permission explanatory help text, failure messages for NTP/timezone/time set operations.
- **Dependencies/integration role:** Qt UI form and `dtime.cpp`/`main.cpp` backend error paths.
- **Risks/study notes:** Most administrative/permission messages untranslated; this can hinder troubleshooting when privileged operations fail.

### `sources/desktop/plasma-desktop/po/ast/kcmmouse.po`
- **Purpose:** Localization for mouse device settings and extra-button bindings.
- **Important symbols/config:** Backend errors, device enable/swap/middle-click emulation, pointer/scroller speed, acceleration, invert scrolling, middle-button drag-scroll, extra-button binding dialog.
- **Dependencies/integration role:** Wayland backend C++, KCM core C++, and QML pages (`main.qml`, `bindings.qml`).
- **Risks/study notes:** Partial translation; advanced behavior tooltips are untranslated and may obscure side effects.

### `sources/desktop/plasma-desktop/po/ast/kcmqtquicksettings.po`
- **Purpose:** Localization for low-level QtQuick rendering settings KCM.
- **Important symbols/config:** Warning message about desktop breakage risk; options for scene graph backend (`Automatic/OpenGL/Software/Vulkan`), render loop, forced GL core profile.
- **Dependencies/integration role:** Qt Widgets UI controlling Plasma QtQuick runtime knobs.
- **Risks/study notes:** Safety warning is untranslated, which is significant given destabilization risk from incorrect backend choices.

### `sources/desktop/plasma-desktop/po/ast/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB mount profile creation).
- **Important symbols/config:** Protocol-specific setup instructions, connection fields (name/user/server/port/protocol/folder/encoding), save/connect actions.
- **Dependencies/integration role:** `knetattach.cpp` logic plus wizard UI (`knetattach.ui`), entry creation and connect test feedback.
- **Risks/study notes:** Many setup instructions untranslated; this can block successful network mount onboarding.

### `sources/desktop/plasma-desktop/po/ast/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector app.
- **Important symbols/config:** Search, recent history clearing, skin tone/variant selection, copy actions (character/description), category names.
- **Dependencies/integration role:** C++ app metadata and QML UI pages (`CategoryPage`, `Emojier`), clipboard feedback notifications.
- **Risks/study notes:** Mixed translation state; category coverage exists, but many action strings are untranslated, causing inconsistent UX.

### `sources/desktop/plasma-desktop/po/ast/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for Desktop Folder View containment (desktop icons/widget behavior/config).
- **Important symbols/config:** Config tabs (`Location`, `Icons`, `Filter`), sorting/arrangement/view mode, previews, rename/typing behavior, folder model context-menu actions, warnings about too many desktop files.
- **Dependencies/integration role:** QML config/runtime plus folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Risks/study notes:** Very broad string set with many untranslated items; desktop interaction core paths (trash, link target warnings, sort controls) should be prioritized.

### `sources/desktop/plasma-desktop/po/ast/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel applet/container edit overlay actions.
- **Important symbols/config:** Widget context actions (`Remove`, `Configure`, `Show Alternatives`), spacer width/flexible size, panel edit entrypoint and add-widgets action.
- **Dependencies/integration role:** QML overlay and main panel shell interaction.
- **Risks/study notes:** Small file; partial translations mainly affect panel customization discoverability.

### `sources/desktop/plasma-desktop/po/ast/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout panel indicator applet config.
- **Important symbols/config:** Display style options (code/flag), no-flag placeholder, shortcut button to open keyboard layouts KCM.
- **Dependencies/integration role:** QML config pages tied to keyboard layout subsystem.
- **Risks/study notes:** Core config labels mostly untranslated; indicator customization becomes less clear.

### `sources/desktop/plasma-desktop/po/ast/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for classic Application Menu (Kicker) applet.
- **Important symbols/config:** Favorites add/remove, activity-scoped app visibility, icon and display style modes, category toggles (recent/often used apps/files/places), search behavior, dark-mode preference, “New!” badges.
- **Dependencies/integration role:** JavaScript action helpers (`tools.js`) plus QML config/menu representations and launcher edit action.
- **Risks/study notes:** Many settings untranslated; sorting/search category semantics should be reviewed because they directly affect launcher behavior expectations.

### `sources/desktop/plasma-desktop/po/ast/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff Application Launcher applet.
- **Important symbols/config:** Icon/text label controls, app display style, sidebar behavior/position, favorites and app layout modes, power/session button configuration, search plugin config link.
- **Dependencies/integration role:** JS helper actions and extensive QML UI (header/footer/places/delegates/leave buttons).
- **Risks/study notes:** Metadata typo: `Language-Team` says Assamese while `Language: ast`; likely catalog maintenance issue. Many new strings remain untranslated.

### `sources/desktop/plasma-desktop/po/ast/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for Input Method Panel applet.
- **Important symbols/config:** Appearance config (IM list orientation, custom font, panel icon size scaling), context menu actions (show/hide, configure IM, reload config, exit IM).
- **Dependencies/integration role:** QML applet UI with IM framework integration.
- **Risks/study notes:** Majority untranslated; practical impact is moderate but affects multilingual input UX polish.

### `sources/desktop/plasma-desktop/po/ast/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Window outline visibility, current-screen filter, wrap-around navigation, layout/orientation, text display modes, behavior on selecting current desktop/activity, context actions to add/remove desktops and configure activities.
- **Dependencies/integration role:** QML pager rendering and context menu integrated with virtual desktop/activity manager.
- **Risks/study notes:** Key navigational labels mostly untranslated; this can reduce usability of desktop switching controls.

### `sources/desktop/plasma-desktop/po/ast/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” applet.
- **Important symbols/config:** Icon/title display mode (current/generic icon, show activity name), tooltip strings, configure activities action.
- **Dependencies/integration role:** Small QML applet tied to activity manager launcher behavior.
- **Risks/study notes:** Limited scope; most strings untranslated beyond a few legacy ones.

### `sources/desktop/plasma-desktop/po/ast/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for “Show Desktop”/“Minimize All” applet.
- **Important symbols/config:** Actions for minimize/restore/peek, tooltip subtitles, accessibility indicator label.
- **Dependencies/integration role:** QML controllers for two behavior modes (minimize-all vs peek).
- **Risks/study notes:** Minimal catalog but mostly untranslated; action semantics should be clear for accidental window state changes.

### `sources/desktop/plasma-desktop/po/ast/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet (tasks, grouping, previews, media controls, window operations).
- **Important symbols/config:** Extensive behavior configuration (grouping/sorting/filtering/click/middle-click/wheel behavior), context-menu actions for windows/desktops/activities, tooltip media volume controls, recent places/files integration.
- **Dependencies/integration role:** C++ backend for recent items + large QML configuration/runtime menus/tooltips.
- **Risks/study notes:** Heavy untranslated/fuzzy surface in a central workflow component; highest priority area for localization completeness.

### `sources/desktop/plasma-desktop/po/ast/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget.
- **Important symbols/config:** Status states (`Emptying`, item counts, `Empty`), actions (`Open`, `Empty`, `Trash Settings`), title `Trash`.
- **Dependencies/integration role:** Simple QML widget state/action text.
- **Risks/study notes:** Mostly untranslated; small but visible applet with frequent user interaction.

### `sources/desktop/plasma-desktop/po/ast/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet and its filtering/sorting settings.
- **Important symbols/config:** Active-app display mode (icon/name), hover-open delay, task filters (desktop/activity/screen/minimized), sorting strategies.
- **Dependencies/integration role:** QML config + runtime list view; integrates with window/task model.
- **Risks/study notes:** Many option labels untranslated; can obscure nuanced behavior differences in list presentation.

### `sources/desktop/plasma-desktop/po/ast/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner action that opens KWin debug console.
- **Important symbols/config:** Single command title + description.
- **Dependencies/integration role:** `kwin-runner.cpp` plugin exposed inside KRunner.
- **Risks/study notes:** Tiny file; untranslated debug action text mainly affects discoverability for developers/power users.

### `sources/desktop/plasma-desktop/po/ast/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for KRunner keywords/actions opening Plasma/KWin interactive consoles (optionally with script path).
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, `... :q:`), action titles, descriptions.
- **Dependencies/integration role:** Runner plugin command parsing and action presentation in KRunner.
- **Risks/study notes:** Keywords should generally remain stable; untranslated descriptions are low risk functionally but reduce clarity.

