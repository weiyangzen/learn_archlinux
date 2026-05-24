# Research: sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.plasma.keyboardlayout.po

Source group: `group-012021-2aaca1ba865f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/es/kaccess.po`
- **Purpose:** Spanish localization for the `kaccess` accessibility daemon UI/notifications (AccessX, modifier/lock key state, gesture confirmations, screen reader toggle).
- **Important symbols/config:** Heavy use of `%1..%4` substitution strings, plural-sensitive confirmations, and `msgctxt` for translator metadata/categories.
- **Dependencies/integration:** Bound to `kaccess.cpp`/`main.cpp` message IDs; integrates with KDE accessibility gestures, notifications, and shortcut category naming.
- **Risks/study notes:** Placeholder/order accuracy is critical in multi-feature activation/deactivation prompts; long accessibility explanations must stay semantically precise.

### `sources/desktop/plasma-desktop/po/es/kcm_access.po`
- **Purpose:** Spanish strings for Accessibility KCM (keyboard filters, sticky keys, bell, zoom/magnifier, screen reader, color correction, shake pointer, invert).
- **Important symbols/config:** Extensive `.kcfg` labels and QML UI text; pluralized time/unit strings (`ms`, `min`), and many tooltip/help strings.
- **Dependencies/integration:** References `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, and `ui/*.qml`; ties into KWin effects and Orca setup flow.
- **Risks/study notes:** Very broad module scope increases regression risk; consistency of feature naming across tabs matters for usability and docs parity.

### `sources/desktop/plasma-desktop/po/es/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (create/edit/delete activity, permissions while active).
- **Important symbols/config:** `%1` activity-name substitutions in dialog titles and delete prompts.
- **Dependencies/integration:** Connected to `activityconfig.cpp` and `ui/ActivityEditor.qml` / `ui/main.qml`.
- **Risks/study notes:** Destructive-action wording (`Delete Activity`) must remain unambiguous; activity permission strings affect privacy/power expectations.

### `sources/desktop/plasma-desktop/po/es/kcm_baloofile.po`
- **Purpose:** Spanish UI for file indexing (Baloo) controls.
- **Important symbols/config:** Indexer state actions (pause/resume), indexing scope radio options, progress/status strings, `%1` freed-space interpolation.
- **Dependencies/integration:** Driven by `ui/main.qml`; integrates with KRunner/launcher search and metadata visibility.
- **Risks/study notes:** “Delete index data” warnings are high impact; translation must clearly distinguish disabling indexing vs deleting stored index.

### `sources/desktop/plasma-desktop/po/es/kcm_desktoppaths.po`
- **Purpose:** Localization for default user-folder path settings (Desktop, Documents, Downloads, etc.).
- **Important symbols/config:** Textbox labels plus accessibility/tooltip descriptions for each XDG-like folder role.
- **Dependencies/integration:** `ui/main.qml` and reusable `ui/UrlRequester.qml`.
- **Risks/study notes:** Terminology consistency for folder purposes is key to prevent user misconfiguration.

### `sources/desktop/plasma-desktop/po/es/kcm_device_automounter.po`
- **Purpose:** Spanish strings for automount policy configuration.
- **Important symbols/config:** Per-device toggles (`On Login`, `On Attach`), remembered/unknown-device policy explanations, UDI display.
- **Dependencies/integration:** Qt UI (`DeviceAutomounterKCM.ui`) + `DeviceModel.cpp`; integrates with Solid/hardware detection.
- **Risks/study notes:** Long policy explanations are behavior-critical; mistranslation can cause unexpected mount/security behavior.

### `sources/desktop/plasma-desktop/po/es/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller KCM diagnostics and mapping visibility.
- **Important symbols/config:** Device/controller taxonomy strings, button/axis labels, connection types (`USB`, `Bluetooth`), “Allow as pointer and keyboard”.
- **Dependencies/integration:** `device.cpp`, model classes, and `ui/main.qml`; likely backed by SDL/libinput stack abstractions.
- **Risks/study notes:** Hardware naming and button semantics must be exact; “not found/unknown” states are important for troubleshooting.

### `sources/desktop/plasma-desktop/po/es/kcm_kded.po`
- **Purpose:** Spanish UI/errors for KDE background service manager (kded6) controls.
- **Important symbols/config:** Start/stop failure messages, service filters (`Running`, `Not Running`), startup auto-load toggles.
- **Dependencies/integration:** `kcmkded.cpp` and `ui/main.qml`; communicates with kded service manager.
- **Risks/study notes:** Error strings include `%1` details; typo exists in source text (“saved changed”), should be tracked upstream.

### `sources/desktop/plasma-desktop/po/es/kcm_keyboard.po`
- **Purpose:** Localization for keyboard model/layout, repeat behavior, switching shortcuts, and preview tool.
- **Important symbols/config:** Layout-switch actions, model/vendor formatting (`%1 | %2`), repeat timing/rate units, spare-layout concept.
- **Dependencies/integration:** C++ backend (`bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`) + multiple QML pages.
- **Risks/study notes:** Terminology consistency between KCM and tray applet is important; many accessibility labels and shortcut contexts.

### `sources/desktop/plasma-desktop/po/es/kcm_keys.po`
- **Purpose:** Spanish strings for global shortcut management KCM.
- **Important symbols/config:** Conflict-resolution dialogs with rich placeholders (`<shortcut>`, `<application>`, `%1..%5`), import/export scheme flow.
- **Dependencies/integration:** `globalaccelmodel`, `kcm_keys.cpp`, `ui/main.qml`, shortcut action delegates.
- **Risks/study notes:** Conflict prompts are decision-critical; placeholder integrity is mandatory to avoid ambiguous reassignment messaging.

### `sources/desktop/plasma-desktop/po/es/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings (position, history mode, plugin config shortcut).
- **Important symbols/config:** Activity-scoped history clearing options and plugin configuration action labels.
- **Dependencies/integration:** `ui/main.qml`; links to KRunner plugin manager/settings.
- **Risks/study notes:** History/privacy wording should remain explicit for user trust.

### `sources/desktop/plasma-desktop/po/es/kcm_landingpage.po`
- **Purpose:** Spanish localization for Settings landing page quick controls (theme, animation speed, click behavior).
- **Important symbols/config:** `.kcfg` keys for look-and-feel switching, single-click behavior, animation factor.
- **Dependencies/integration:** `ui/main.qml`, `ui/LookAndFeelBox.qml`; bridges to broader appearance/behavior KCMs.
- **Risks/study notes:** Day/night automatic theme tooltip depends on `%1/%2` theme names; clarity matters for expectation setting.

### `sources/desktop/plasma-desktop/po/es/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma search plugin management and plugin installer UX.
- **Important symbols/config:** Favorite/available plugin categories, installation risk confirmations, script/package backend errors.
- **Dependencies/integration:** `plasmasearch/ui/main.qml`, plugin installer C++ jobs/dialogs, external PackageKit/zypper/script paths.
- **Risks/study notes:** Security-warning language is high stakes; should remain cautionary and precise.

### `sources/desktop/plasma-desktop/po/es/kcm_recentFiles.po`
- **Purpose:** Spanish UI for activity history retention and clearing controls.
- **Important symbols/config:** Retention duration labels (`Forever`, `%1 months`), forget windows (hour/day/everything), remember/include/exclude app scopes.
- **Dependencies/integration:** `kactivitymanagerd` plugin settings (`.kcfg`) + `kcm_recentFiles.cpp` and `ui/RecentFiles.ui`.
- **Risks/study notes:** Privacy semantics depend on clear distinctions between global/app-specific retention.

### `sources/desktop/plasma-desktop/po/es/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, restore policy, firmware-reboot options).
- **Important symbols/config:** `.kcfg` keys for login mode/shutdown behavior; firmware setup entry actions.
- **Dependencies/integration:** `ui/main.qml`; integrates with session manager and reboot-to-firmware mechanisms.
- **Risks/study notes:** Session-restore mode text is behavior-defining; firmware restart messaging must avoid accidental misuse.

### `sources/desktop/plasma-desktop/po/es/kcm_solid_actions.po`
- **Purpose:** Spanish strings for Solid device action editor (rule predicates, commands, add/edit/remove).
- **Important symbols/config:** Predicate types (`Property Match`, conjunction/disjunction), command placeholders `%f/%d/%i`, validation errors.
- **Dependencies/integration:** Mixed Qt Widgets UI (`*.ui`) and C++ editor/model classes.
- **Risks/study notes:** Command placeholder semantics are technical and error-prone; translation quality directly affects custom automations.

### `sources/desktop/plasma-desktop/po/es/kcm_splashscreen.po`
- **Purpose:** Localization for splash-screen theme selection/manage/preview.
- **Important symbols/config:** “None” option semantics, cannot-delete-active/system theme constraints.
- **Dependencies/integration:** `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`.
- **Risks/study notes:** Delete restrictions should remain explicit to avoid user confusion.

### `sources/desktop/plasma-desktop/po/es/kcm_tablet.po`
- **Purpose:** Spanish UI for drawing-tablet configuration (display mapping, stylus, pad buttons/rings, calibration, tester).
- **Important symbols/config:** Action modes (keyboard/mouse/pen/scroll/defer/disabled), orientation/mapping modes, calibration flow strings with countdown `%1`.
- **Dependencies/integration:** `kcmtablet.cpp`, `inputsequence.cpp`, extensive QML tabs/dialogs.
- **Risks/study notes:** Large technical surface; mapping/calibration wording is high impact for usability and recoverability.

### `sources/desktop/plasma-desktop/po/es/kcm_touchpad.po`
- **Purpose:** Localization for touchpad settings (general, buttons, speed, acceleration, scrolling, tap/drag gestures).
- **Important symbols/config:** Backend error strings (Wayland/X11), many behavior toggles and explanatory tooltips.
- **Dependencies/integration:** `kcm.cpp`, X11/Wayland backend code, `ui/main.qml`.
- **Risks/study notes:** Gesture and button mapping language must be unambiguous; backend failure messages are key for diagnostics.

### `sources/desktop/plasma-desktop/po/es/kcm_touchscreen.po`
- **Purpose:** Spanish UI for touchscreen enablement and display targeting.
- **Important symbols/config:** `Automatic` mode and display mapping descriptors (`%1 - (%2,%3 %4×%5)`).
- **Dependencies/integration:** `kcmtouchscreen.cpp`, `ui/main.qml`.
- **Risks/study notes:** Minimal string set but mapping labels must stay precise for multi-display setups.

### `sources/desktop/plasma-desktop/po/es/kcm_workspace.po`
- **Purpose:** Localization for workspace behavior defaults (tooltips/OSD, scrolling, click mode, drag-drop, tablet mode).
- **Important symbols/config:** Restart-required notice for middle-click paste; multiple `.kcfg` entries across KDE/KWin/Plasma groups.
- **Dependencies/integration:** `ui/main.qml` + `workspaceoptions_*.kcfg`.
- **Risks/study notes:** Cross-component settings can behave differently per app/compositor; help text correctly signals partial compliance.

### `sources/desktop/plasma-desktop/po/es/kcmkclock.po`
- **Purpose:** Spanish localization for Date & Time KCM (time/date editing, NTP, timezone errors).
- **Important symbols/config:** Legacy Qt Widgets UI strings and privilege-related explanatory text.
- **Dependencies/integration:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`; system time/NTP/timezone services.
- **Risks/study notes:** Admin-permission messaging is important; includes obsolete strings (`#~`) useful for historical diff tracking only.

### `sources/desktop/plasma-desktop/po/es/kcmmouse.po`
- **Purpose:** Localization for mouse device settings and extra-button key bindings.
- **Important symbols/config:** Backend/device error messages, speed/acceleration/scroll options, dynamic “Extra Button %1” binding flow.
- **Dependencies/integration:** KCM backend + `ui/main.qml` and `ui/bindings.qml`.
- **Risks/study notes:** Similar semantics to touchpad KCM; consistent phrasing across both modules reduces user confusion.

### `sources/desktop/plasma-desktop/po/es/kcmqtquicksettings.po`
- **Purpose:** Spanish strings for low-level QtQuick rendering settings KCM.
- **Important symbols/config:** Scene graph backend (`Automatic/OpenGL/Software/Vulkan`), render loop (`Basic/Threaded`), force GL core profile.
- **Dependencies/integration:** Qt Widgets UI and `.kcfg` values used by Plasma QtQuick runtime.
- **Risks/study notes:** Warning text is safety-critical; misconfiguration can break desktop rendering.

### `sources/desktop/plasma-desktop/po/es/knetattach.po`
- **Purpose:** Localization for network-folder connection wizard (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** Wizard guidance, server/path/port/protocol fields, save/connect actions.
- **Dependencies/integration:** `knetattach.cpp`, `knetattach.ui`, and KIO remote protocol handling.
- **Risks/study notes:** Protocol-specific instruction strings must match expected credential/port requirements.

### `sources/desktop/plasma-desktop/po/es/org.kde.plasma.emojier.po`
- **Purpose:** Spanish localization for Emoji Selector app.
- **Important symbols/config:** Category names, skin-tone selection menu, copy actions, recent/history states, `%1` feedback notifications.
- **Dependencies/integration:** App C++ entry points + QML pages; clipboard interaction.
- **Risks/study notes:** Minor typo present (“Copiara carácter”) suggests translation QA target.

### `sources/desktop/plasma-desktop/po/es/plasma-desktop-sddm-theme.po`
- **Purpose:** Spanish strings for Plasma SDDM login theme.
- **Important symbols/config:** Login form placeholders, power/session actions, caps-lock/login-failure status, keyboard/session selectors.
- **Dependencies/integration:** Theme QML (`Main.qml`, `Login.qml`, etc.) in display manager context.
- **Risks/study notes:** Authentication/power actions are high-visibility; exact wording affects clarity at lock/login boundary.

### `sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet and its config UI.
- **Important symbols/config:** Sorting/arrangement/view/filter controls, location sources, preview toggles, context-menu actions.
- **Dependencies/integration:** Many QML config pages + folder plugin C++ (`foldermodel`, view menus, directory picker).
- **Risks/study notes:** Large, frequently used surface; consistency in file-management verbs (`Open`, `Move to Trash`, `Refresh`) is essential.

### `sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.panel.po`
- **Purpose:** Spanish UI strings for panel containment edit overlay.
- **Important symbols/config:** Widget actions (`Remove`, `Configure`, `Show Alternatives`) and spacer sizing/flex options.
- **Dependencies/integration:** `ConfigOverlay.qml`, panel `main.qml`.
- **Risks/study notes:** Short action labels must remain distinct to avoid accidental destructive actions while editing panel.

### `sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard-layout indicator applet configuration.
- **Important symbols/config:** Display style choice (code vs flag), fallback “No flag available,” direct link to keyboard KCM.
- **Dependencies/integration:** Applet QML config and `kcm_keyboard` integration.
- **Risks/study notes:** Extremely concise UI; short-text quality matters because indicator space is limited.

### `sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Spanish localization for Kicker application launcher applet and config.
- **Important symbols/config:** Favorites/activity actions, category visibility/sorting, search behavior, dark-mode preference, “New!” badges.
- **Dependencies/integration:** JS helpers (`tools.js`) + QML representations (`Dashboard`, `Menu`, delegates, config pages).
- **Risks/study notes:** Many behavior toggles impacting discoverability; badge and search texts should remain brief and highly scannable.

