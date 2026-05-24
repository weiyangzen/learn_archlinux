# Research: sources/desktop/plasma-desktop/po/be/kcm_device_automounter.po

Source group: `group-011948-ace88d219165`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/be/kaccess.po`
- **Purpose:** Belarusian localization for `kaccess` (keyboard accessibility runtime prompts, AccessX state changes, gesture confirmations).
- **Important symbols/config:** Modifier/toggle key state messages; AccessX feature names (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`); activation/deactivation confirmation templates with `%1..%4`; metadata includes `Plural-Forms` (Belarusian, 4 forms).
- **Dependencies:** `kaccess.cpp`, `main.cpp`; KDE i18n (`kde-format`) and AccessX flow.
- **Integration role:** Provides user-facing text for live accessibility notifications and confirmation dialogs in Plasma desktop session.
- **Risks:** One placeholder/quote anomaly appears in translation for `"%1" and "%2"` deactivation prompt (`%2` quote imbalance), which can cause broken UI text; some obsolete/fuzzy historical entries remain.
- **Study notes:** Validate placeholder parity and quoting against source `msgid`; prioritize runtime-confirmation strings because they are high-frequency and safety-related.

## `sources/desktop/plasma-desktop/po/be/kcm_access.po`
- **Purpose:** Localization for the Accessibility KCM (QML pages + KConfig labels for keyboard, bell, screen reader, zoom, shake pointer, color correction, invert).
- **Important symbols/config:** Many `.kcfg` keys (e.g., `StickyKeys`, `VisibleBell`, `Zoom`, `ShakeCursor`); QML pages like `ActivationShortcuts.qml`, `Bell.qml`, `ZoomMagnifier.qml`.
- **Dependencies:** KWin effects/shortcuts, Orca (`gsettings`, `orca --setup`), Plasma Notifications KCM, Wayland-specific zoom gestures.
- **Integration role:** Binds configuration schema and UI copy for accessibility controls in System Settings.
- **Risks:** Large number of untranslated empty `msgstr` and `fuzzy` entries, especially newer zoom/invert/colorblindness UI strings; likely mixed-language UI in Belarusian locale.
- **Study notes:** Triage by user impact: navigation/category titles, toggles, and value suffix strings first; then advanced hints/tooltips.

## `sources/desktop/plasma-desktop/po/be/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (activity creation, editing, permissions, deletion).
- **Important symbols/config:** `ActivityEditor.qml` fields (icon/name/description), per-activity allowances (tracking, screen-off, sleep), switching shortcut label.
- **Dependencies:** Activities backend/UI (`activityconfig.cpp`, QML views).
- **Integration role:** User copy for lifecycle management of Plasma Activities.
- **Risks:** Presence of `fuzzy` entries indicates potential terminology drift (“activity” wording consistency).
- **Study notes:** Check consistency of “activity” term across this file and related KRunner/history modules.

## `sources/desktop/plasma-desktop/po/be/kcm_baloofile.po`
- **Purpose:** Localization for File Search/Baloo indexing settings.
- **Important symbols/config:** Indexing scope options (`Nothing`, `File names only`, `File names and contents`), hidden files toggle, include/exclude folder controls, index state/progress text.
- **Dependencies:** Baloo indexer, KRunner/application launcher consumers.
- **Integration role:** Controls text for enabling/disabling and scoping system-wide file indexing.
- **Risks:** Some entries still fuzzy; disabling-index warning text is critical and must stay precise (data deletion/rebuild implications).
- **Study notes:** Verify action labels around destructive path (`Delete Index Data`) and include/exclude dialog titles.

## `sources/desktop/plasma-desktop/po/be/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user directories KCM (Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** Folder labels plus explanatory tooltips; includes newer `Projects folder`.
- **Dependencies:** XDG user dirs handling via Plasma settings UI.
- **Integration role:** Guides default save/open path behavior across apps.
- **Risks:** `Projects folder` strings are marked fuzzy; potential inconsistency with existing folder terminology.
- **Study notes:** Confirm naming style parity among all folder labels and ensure tooltip tone is uniform.

## `sources/desktop/plasma-desktop/po/be/kcm_device_automounter.po`
- **Purpose:** Localization for removable-media automount KCM.
- **Important symbols/config:** `Automount on Login`, `On Attach`, remembered/unknown devices policy, “Forget Device”, device filters (`All/Attached/Disconnected`), UDI detail strings.
- **Dependencies:** Solid device model (`DeviceModel.cpp`), UI form `DeviceAutomounterKCM.ui`.
- **Integration role:** Governs automount policy UX for storage devices.
- **Risks:** Wording in policy explanations is long/complex; mistranslation risk can lead to wrong privacy/security behavior.
- **Study notes:** Re-read conditional-policy paragraphs for clarity because they encode nontrivial logic.

## `sources/desktop/plasma-desktop/po/be/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller KCM (device inspection, button/axis status, type classification).
- **Important symbols/config:** Device type enums (`Wheel`, `Flight Stick`, etc.), controller family enums (`XBox`, `DualSense`, `Joy-Con`), button naming map, connection type (`USB/Bluetooth`).
- **Dependencies:** Backend models (`axesmodel`, `buttonmodel`, `devicemodel`, `device.cpp`) and QML UI.
- **Integration role:** Exposes controller capability/state and optional pointer/keyboard emulation setting.
- **Risks:** Many key strings are untranslated (`msgstr ""`), including device/controller labels; this will degrade Belarusian UX heavily.
- **Study notes:** Prioritize enums and visible metadata fields first (device type/controller type/connection type).

## `sources/desktop/plasma-desktop/po/be/kcm_kded.po`
- **Purpose:** Localization for Background Services (`kded6`) manager KCM.
- **Important symbols/config:** Service start/stop failure messages; inlined status notes about manager state and auto restarts; filters (`All Services`, `Running`, `Not Running`).
- **Dependencies:** `kded6` daemon communication, KCM QML list/actions.
- **Integration role:** User-facing control over startup/load-on-demand services.
- **Risks:** Error string typo in source text (“saved changed”) is inherited context; translation must preserve intent despite source issue.
- **Study notes:** Validate accessibility/action strings for toggles and start/stop buttons.

## `sources/desktop/plasma-desktop/po/be/kcm_keyboard.po`
- **Purpose:** Localization for keyboard KCM (layouts, switching behavior, repeat rates, model, preview).
- **Important symbols/config:** Layout switch actions (`bindings.cpp`), switching scope options (all windows/current app/current window), NumLock startup policy, spare layouts concept, legacy shortcuts, alternative symbols.
- **Dependencies:** XKB stack, `tastenbrett` preview app, KGlobalAccel bindings.
- **Integration role:** Central text layer for keyboard hardware/layout behavior in Plasma.
- **Risks:** Some fuzzy/new UI strings (e.g., OSD wording, phone UI labels) may produce inconsistent terminology.
- **Study notes:** Cross-check shortcut-related vocabulary with `kcm_keys.po` to keep “shortcut/binding” naming aligned.

## `sources/desktop/plasma-desktop/po/be/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM (applications, commands/scripts, system services, common actions, import/export schemes).
- **Important symbols/config:** Conflict-resolution dialog templates with `%1..%5`; scheme file type `*.kksrc`; command editor labels; shortcut action delegate states.
- **Dependencies:** Global shortcuts daemon/service, KCM model layers (`globalaccelmodel`, `basemodel`, `standardshortcutsmodel`).
- **Integration role:** Manages global keybinding UX and serialization/import-export flows.
- **Risks:** Translator identity placeholders are empty; several fuzzy entries around accessibility labels; potential conflict-dialog clarity issues if placeholders drift.
- **Study notes:** Verify all conflict dialogs and deletion/undo texts because they are high-impact interaction points.

## `sources/desktop/plasma-desktop/po/be/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings.
- **Important symbols/config:** Position (`Top`/`Center`), history mode (`Disabled`, suggestions, auto-complete), clear-history scope by activity, plugin config entrypoint.
- **Dependencies:** KRunner core, Activities integration, search plugins.
- **Integration role:** Provides concise settings copy for launcher/search behavior.
- **Risks:** Mostly fuzzy-tagged polishing updates; semantic differences between “suggestions” and “auto-complete” must remain clear.
- **Study notes:** Ensure activity-scoped clear-history labels match activity terminology used elsewhere.

## `sources/desktop/plasma-desktop/po/be/kcm_landingpage.po`
- **Purpose:** Localization for System Settings landing page quick controls (theme, animation speed, click behavior).
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` keys (`colorScheme`, `singleClick`, `automaticLookAndFeel`, animation factor); quick-switch labels (`Automatic`, day/night theme hint).
- **Dependencies:** Global theme/look-and-feel packages, KDE globals settings.
- **Integration role:** Entry-point UX copy connecting high-level appearance/behavior settings.
- **Risks:** Several new strings remain untranslated (global theme/automatic/day-night hints), causing mixed UI.
- **Study notes:** Prioritize top-of-page controls; these are first-touch onboarding strings.

## `sources/desktop/plasma-desktop/po/be/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management + KRunner plugin installation helper.
- **Important symbols/config:** Favorite/available plugin sections; actions (`Configure KRunner`, `Get New Plugins`); installer confirmation/security dialogs; install/uninstall command-line help.
- **Dependencies:** KRunner plugin ecosystem, PackageKit backend, script-based installer flows, optional zypper RPM path.
- **Integration role:** Bridges search plugin toggling and plugin lifecycle management UX.
- **Risks:** Security-critical confirmation texts must remain explicit; mistranslation could mislead users about script/package risk.
- **Study notes:** Audit all “Accept Risk”/manual-install/uninstall warnings for precision and consistency.

## `sources/desktop/plasma-desktop/po/be/kcm_recentFiles.po`
- **Purpose:** Localization for recent-files/activity history retention KCM.
- **Important symbols/config:** Retention duration (`Forever`, month pluralization), forget presets (last hour/day/everything), remember-all/specific/none app policies.
- **Dependencies:** `kactivitymanagerd` scoring plugin settings (`kcfg`), UI form `RecentFiles.ui`.
- **Integration role:** Controls privacy/history retention text and clearing behavior.
- **Risks:** Policy labels (“Do not remember”, exclusion mode) can be misread; pluralized month strings must stay grammatically correct.
- **Study notes:** Re-verify Belarusian plural forms in retention display formatting (`For X months`).

## `sources/desktop/plasma-desktop/po/be/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, session restore, firmware reboot-to-setup).
- **Important symbols/config:** `smserversettings.kcfg` (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`); QML radio options for restore modes; firmware entry toggles/messages.
- **Dependencies:** Session manager, app launcher integration (manual “Save Session”), firmware setup request path.
- **Integration role:** User-facing policy for login restore behavior and shutdown/firmware interactions.
- **Risks:** Terminology around UEFI vs generic firmware appears in parallel strings; needs consistency to avoid confusion.
- **Study notes:** Validate ignored-apps guidance (desktop file IDs vs executable names on X11) for technical correctness in translation.

## `sources/desktop/plasma-desktop/po/be/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (rules/predicates + command execution templates).
- **Important symbols/config:** Predicate types (`Property Match`, conjunction/disjunction, interface match), value match operators (`Equals`, `Contains`), command token expansions (`%f`, `%d`, `%i`).
- **Dependencies:** Solid DeviceInterface, action editor UI (`ActionEditor.ui`, `SolidActions.ui`), predicate parser.
- **Integration role:** Enables defining custom actions triggered by matching device properties.
- **Risks:** Technical strings encode logic; inaccurate translation can break user understanding of predicate semantics.
- **Study notes:** Keep parameter and predicate terms rigid/consistent; this module is effectively rule-authoring UX.

## `sources/desktop/plasma-desktop/po/be/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection KCM.
- **Important symbols/config:** Special `None` theme and explanation; preview/remove/get-new actions; active/system-installed deletion constraints.
- **Dependencies:** Splash theme manager, store integration for downloadable themes.
- **Integration role:** Controls startup visual theme selection UX.
- **Risks:** Mostly low functional risk; fuzzy action labels could still affect discoverability.
- **Study notes:** Ensure tooltip/action wording differentiates preview vs remove and clarifies why removal can be blocked.

## `sources/desktop/plasma-desktop/po/be/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet KCM (display mapping, stylus/pad actions, calibration, testing).
- **Important symbols/config:** Orientation/mapping modes (`Stretch and Fill`, `Keep Aspect Ratio`, `Map to Portion`), action types (keyboard/mouse/pen/scroll/disabled), calibration flow/status, tester event legend.
- **Dependencies:** Tablet backend models (`kcmtablet.cpp`, `inputsequence.cpp`), multiple QML tabs (`Display`, `Pen`, `Pad`, calibration/tester), screen mapping logic.
- **Integration role:** Exposes full tablet configuration and diagnostics in Plasma settings.
- **Risks:** Many newer strings are untranslated/fuzzy (dial/ring, scroll wheel, sync cursor, calibration reset guidance), likely causing partial English UI in a complex module.
- **Study notes:** Prioritize calibration and input-action labels first; they directly impact usability during device setup.

